"""
Wildlife Detection & Anti-Poaching System for Bhopal Forest Rangers
====================================================================
Offline-first desktop application using Microsoft's MegaDetectorV6 and SpeciesNet
for real-time detection and classification of Indian wildlife across images, videos, and live feeds.
"""

import streamlit as st
import cv2
import numpy as np
from PIL import Image
import sqlite3
import pandas as pd
from datetime import datetime
import tempfile
import os
from pathlib import Path
import io

# Set custom model directory for sparrow-engine (use local models)
WORKSPACE_ROOT = Path(__file__).parent.absolute()
LOCAL_MODEL_DIR = WORKSPACE_ROOT / "models"
os.environ['SPARROW_ENGINE_MODEL_DIR'] = str(LOCAL_MODEL_DIR)

# Import wildlife detection models (using sparrow-engine)
import sparrow_engine as se
from sparrow_engine import zoo

# Screen capture for overlay
from mss import mss

# TensorFlow for SpeciesNet (suppress warnings)
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
import tensorflow as tf

# Import professional UI components
from ui_components import (
    inject_custom_css, 
    create_header, 
    create_stat_card,
    create_alert_banner,
    create_divider,
    create_feature_card,
    COLORS
)

# =============================================================================
# CONFIGURATION & CONSTANTS
# =============================================================================

# High-priority species and categories for red alert
PRIORITY_CATEGORIES = ["Tiger", "Leopard", "Sloth Bear", "Person", "Vehicle"]

# Indian wildlife species mapping (from terai-nepal model)
# Note: Model groups similar species - gaur classified as buffalo, 
# specific deer species as deer, etc.
INDIA_SPECIES = [
    "Tiger", "Leopard", "Black Bear", "Deer", "Wild Boar", 
    "Buffalo", "Rhino", "Elephant", "Bird", "Other Carnivores"
]

# Detection confidence thresholds
CONFIDENCE_THRESHOLD = 0.25  # Standard image detection
VIDEO_CONFIDENCE_THRESHOLD = 0.30  # Video/screen detection (higher to reduce false positives)
MIN_DETECTION_SIZE = 0.003  # 0.3% of image area

# Database path
DB_PATH = "sightings.db"

# =============================================================================
# DATABASE FUNCTIONS
# =============================================================================

def init_database():
    """Initialize SQLite database for logging detections."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            source_name TEXT NOT NULL,
            category TEXT NOT NULL,
            species TEXT,
            confidence_score REAL NOT NULL,
            priority INTEGER DEFAULT 0
        )
    ''')
    
    conn.commit()
    conn.close()

def log_detection(source_name, category, species, confidence, priority=0):
    """Log a detection to the database."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute('''
            INSERT INTO detections 
            (timestamp, source_name, category, species, confidence_score, priority)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (timestamp, source_name, category, species, confidence, priority))
        
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        st.error(f"Database logging error: {e}")
        return False

def export_detections_csv():
    """Export all detections to CSV format."""
    try:
        conn = sqlite3.connect(DB_PATH)
        df = pd.read_sql_query("SELECT * FROM detections ORDER BY timestamp DESC", conn)
        conn.close()
        return df
    except Exception as e:
        st.error(f"Export error: {e}")
        return pd.DataFrame()

# =============================================================================
# MODEL LOADING & CACHING
# =============================================================================

@st.cache_resource(show_spinner=False)
def load_megadetector():
    """
    Silent, cached loading without cluttering the UI.
    Uses local models from ./models directory.
    """
    models = {}
    try:
        # Models are already in ./models, no download needed
        # Just verify they exist
        if (LOCAL_MODEL_DIR / 'MDV6-yolov10-c').exists():
            models['compact'] = 'MDV6-yolov10-c'
        if (LOCAL_MODEL_DIR / 'MDV6-yolov10-e').exists():
            models['enhanced'] = 'MDV6-yolov10-e'
    except Exception as e:
        st.warning(f"Model loading issue: {e}")
    
    return models if models else None

@st.cache_resource(show_spinner=False)
def load_speciesnet():
    """
    Silent classifier loading.
    Uses local models from ./models directory.
    """
    try:
        # Model is already in ./models, no download needed
        if (LOCAL_MODEL_DIR / 'terai-nepal').exists():
            return 'terai-nepal'
    except Exception:
        pass
    return None

# =============================================================================
# DETECTION FUNCTIONS
# =============================================================================

def detect_objects_video_optimized(image, detection_model, threshold=0.30):
    """
    Fast real-time detection for video/live feeds:
    - Uses Compact YOLOv10 model for speed
    - Resizes input to 640px width for 4x-6x FPS boost
    - Higher threshold to reduce false positives (especially person detections)
    """
    try:
        # Always use compact model for video (faster)
        if isinstance(detection_model, dict):
            model_to_use = detection_model.get('compact') or detection_model.get('enhanced')
        else:
            model_to_use = detection_model
        
        # Convert to numpy if needed
        if isinstance(image, Image.Image):
            image_np = np.array(image)
        else:
            image_np = image.copy()
        
        # Ensure RGB
        if len(image_np.shape) == 2:
            image_rgb = cv2.cvtColor(image_np, cv2.COLOR_GRAY2RGB)
        elif image_np.shape[2] == 4:
            image_rgb = cv2.cvtColor(image_np, cv2.COLOR_RGBA2RGB)
        else:
            image_rgb = image_np
        
        # Resize frame to max width 640px while maintaining aspect ratio
        h, w = image_rgb.shape[:2]
        if w > 640:
            scale = 640 / w
            resized = cv2.resize(image_rgb, (640, int(h * scale)), interpolation=cv2.INTER_LINEAR)
        else:
            resized = image_rgb
        
        # Run detection with optimized settings
        results = se.detect(
            resized,
            model=model_to_use,
            threshold=threshold,
            max_detections=20,  # Reduced for speed
            channel_order="rgb"
        )
        
        # Parse results
        detections = []
        if results and len(results) > 0:
            result = results[0]
            if result.detections:
                category_map = {0: "Animal", 1: "Person", 2: "Vehicle"}
                for det in result.detections:
                    bbox = det.bbox
                    bbox_width = bbox.x_max - bbox.x_min
                    bbox_height = bbox.y_max - bbox.y_min
                    bbox_area = bbox_width * bbox_height
                    
                    # Stricter filtering for video to reduce false positives
                    if bbox_area < MIN_DETECTION_SIZE:
                        continue
                    
                    # Extra filtering for "Person" detections (reduce false positives)
                    if det.label_id == 1:  # Person
                        # Require much higher confidence for person detections in video
                        # (tigers often misclassified as persons)
                        if det.confidence < 0.65:
                            continue
                    
                    detections.append({
                        "category": category_map.get(det.label_id, "Unknown"),
                        "confidence": det.confidence,
                        "bbox": [bbox.x_min, bbox.y_min, bbox.x_max, bbox.y_max],
                        "size": bbox_area
                    })
        
        return detections
        
    except Exception as e:
        # Fallback to standard detection
        return detect_objects(image, detection_model, use_enhancement=False)


def detect_objects(image, detection_model, use_enhancement=True):
    """
    Run MegaDetector on an image using sparrow-engine.
    Enhanced to better detect small/distant animals.
    Returns list of detections with category, confidence, and bbox.
    """
    try:
        # Get selected model from session state
        if isinstance(detection_model, dict):
            model_to_use = st.session_state.get('selected_model', 
                detection_model.get('enhanced') or detection_model.get('compact'))
        else:
            model_to_use = detection_model
        
        # Get threshold from session state
        threshold = st.session_state.get('detection_threshold', CONFIDENCE_THRESHOLD)
        
        # Convert PIL Image to numpy array if needed
        if isinstance(image, Image.Image):
            image_np = np.array(image)
        else:
            image_np = image.copy()
        
        # Ensure RGB format
        if len(image_np.shape) == 2:  # Grayscale
            image_rgb = cv2.cvtColor(image_np, cv2.COLOR_GRAY2RGB)
        elif image_np.shape[2] == 4:  # RGBA
            image_rgb = cv2.cvtColor(image_np, cv2.COLOR_RGBA2RGB)
        elif image_np.shape[2] == 3:
            image_rgb = image_np
        else:
            image_rgb = image_np
        
        # Optional: Enhance image for better small object detection
        if use_enhancement:
            # Increase sharpness for distant animals
            image_enhanced = cv2.detailEnhance(image_rgb, sigma_s=10, sigma_r=0.15)
            # Slight contrast enhancement
            lab = cv2.cvtColor(image_enhanced, cv2.COLOR_RGB2LAB)
            l, a, b = cv2.split(lab)
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
            l = clahe.apply(l)
            image_enhanced = cv2.merge([l, a, b])
            image_enhanced = cv2.cvtColor(image_enhanced, cv2.COLOR_LAB2RGB)
        else:
            image_enhanced = image_rgb
        
        # Run detection using sparrow-engine
        results = se.detect(
            image_enhanced,
            model=model_to_use,
            threshold=threshold,
            max_detections=50,
            channel_order="rgb"
        )
        
        # Parse results
        detections = []
        if results and len(results) > 0:
            result = results[0]
            if result.detections:
                image_height, image_width = image_rgb.shape[:2]
                image_area = image_width * image_height
                
                for det in result.detections:
                    # Category mapping for MegaDetector V6
                    # 0=Animal, 1=Person, 2=Vehicle
                    category_map = {0: "Animal", 1: "Person", 2: "Vehicle"}
                    category = category_map.get(det.label_id, f"Unknown({det.label_id})")
                    
                    # Get bbox coordinates (normalized 0-1)
                    bbox = det.bbox
                    
                    # Calculate detection size
                    bbox_width = bbox.x_max - bbox.x_min
                    bbox_height = bbox.y_max - bbox.y_min
                    bbox_area = bbox_width * bbox_height
                    
                    # Filter out very tiny detections
                    if bbox_area < MIN_DETECTION_SIZE and det.confidence < 0.5:
                        continue
                    
                    detections.append({
                        "category": category,
                        "confidence": det.confidence,
                        "bbox": [bbox.x_min, bbox.y_min, bbox.x_max, bbox.y_max],
                        "size": bbox_area
                    })
        
        return detections
    except Exception as e:
        st.error(f"Detection error: {e}")
        import traceback
        st.error(traceback.format_exc())
        return []

def classify_species(image_crop, speciesnet_model):
    """
    Classify an animal crop using SpeciesNet.
    Returns species name and confidence.
    """
    try:
        # If SpeciesNet model is loaded, use it
        if speciesnet_model and speciesnet_model != "speciesnet_placeholder":
            # Save crop to temporary file for classification
            import tempfile
            with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as tmp:
                # Convert numpy array to PIL Image
                crop_img = Image.fromarray(image_crop)
                crop_img.save(tmp.name)
                tmp_path = tmp.name
            
            try:
                # Run SpeciesNet classification
                results = se.classify(tmp_path, model=speciesnet_model, top_k=5)
                
                # Clean up temp file
                os.unlink(tmp_path)
                
                if results and len(results) > 0 and results[0].classifications:
                    # Get top prediction
                    top_class = results[0].classifications[0]
                    species_name = top_class.label
                    confidence = top_class.confidence
                    
                    # Filter for India-relevant species
                    india_keywords = ['tiger', 'leopard', 'bear', 'elephant', 'sambar', 
                                     'chital', 'nilgai', 'boar', 'deer', 'monkey', 'gaur', 
                                     'rhino', 'buffalo', 'bird']
                    
                    species_lower = species_name.lower()
                    is_india_species = any(keyword in species_lower for keyword in india_keywords)
                    
                    # Tiger/Leopard confusion fix: If top prediction is tiger or leopard with low confidence,
                    # check if the model is confused between the two
                    if ('tiger' in species_lower or 'leopard' in species_lower) and confidence < 0.75:
                        if len(results[0].classifications) > 1:
                            second_class = results[0].classifications[1]
                            second_name_lower = second_class.label.lower()
                            
                            # If second prediction is also tiger/leopard, be more cautious
                            if ('tiger' in second_name_lower or 'leopard' in second_name_lower):
                                # Only trust if confidence gap is significant (>15%)
                                if confidence - second_class.confidence < 0.15:
                                    # Too close to call, return as uncertain
                                    return "Big Cat (uncertain)", confidence
                    
                    # For non-tiger/leopard or high confidence predictions, proceed normally
                    if is_india_species and confidence > 0.55:  # Require minimum 55% confidence
                        return species_name.title(), confidence
                    else:
                        # Try second prediction
                        if len(results[0].classifications) > 1:
                            second_class = results[0].classifications[1]
                            second_name_lower = second_class.label.lower()
                            is_second_india = any(keyword in second_name_lower for keyword in india_keywords)
                            if is_second_india and second_class.confidence > 0.50:
                                return second_class.label.title(), second_class.confidence
                        
                        # If confidence too low, return Unknown instead of guessing
                        if confidence < 0.55:
                            return "Animal (low confidence)", confidence
                        else:
                            return species_name.title(), confidence
                else:
                    return "Unknown", 0.5
                    
            except Exception as e:
                # Clean up temp file on error
                if os.path.exists(tmp_path):
                    os.unlink(tmp_path)
                st.warning(f"Classification error: {e}")
        
        # Fallback: Return unknown instead of guessing based on colors
        # (Color-based heuristics are unreliable and cause false classifications)
        if image_crop.size == 0:
            return "Unknown", 0.5
        
        return "Animal (unidentified)", 0.5
        
    except Exception as e:
        st.warning(f"Species classification error: {e}")
        return "Unknown", 0.5

def process_image(image, detection_model, speciesnet_model, source_name="Image", is_video=False):
    """
    Process a single image: detect objects, classify animals, draw boxes, log results.
    Returns annotated image and detection list.
    is_video: If True, uses video-optimized detection and skips species classification every 10th frame
    """
    # Convert to numpy array
    if isinstance(image, Image.Image):
        img_array = np.array(image)
    else:
        img_array = image.copy()
    
    # Ensure RGB format
    if len(img_array.shape) == 2:  # Grayscale
        img_array = cv2.cvtColor(img_array, cv2.COLOR_GRAY2RGB)
    elif img_array.shape[2] == 4:  # RGBA
        img_array = cv2.cvtColor(img_array, cv2.COLOR_RGBA2RGB)
    
    height, width = img_array.shape[:2]
    
    # Choose detection method based on source
    if is_video:
        detections = detect_objects_video_optimized(img_array, detection_model)
    else:
        use_enhancement = st.session_state.get('use_enhancement', True)
        detections = detect_objects(img_array, detection_model, use_enhancement=use_enhancement)
    
    results = []
    
    # Initialize video frame counter for species classification caching
    if 'video_frame_count' not in st.session_state:
        st.session_state.video_frame_count = 0
    if 'last_species_cache' not in st.session_state:
        st.session_state.last_species_cache = {}
    
    # Process each detection
    for det_idx, det in enumerate(detections):
        category = det["category"]
        confidence = det["confidence"]
        bbox = det["bbox"]
        
        # Convert normalized bbox to pixel coordinates
        x1 = int(bbox[0] * width)
        y1 = int(bbox[1] * height)
        x2 = int(bbox[2] * width)
        y2 = int(bbox[3] * height)
        
        # Reclassify low-confidence "Person" as "Animal" for species identification
        # (MegaDetector sometimes mistakes tigers/animals for persons)
        if category == "Person" and confidence < 0.65 and is_video:
            # Treat as potential animal and try species classification
            category = "Animal"
        
        # Classify if animal
        species = None
        if category == "Animal" and confidence > CONFIDENCE_THRESHOLD:
            # For video: only classify every 10th frame, use cache for others
            should_classify = True
            if is_video:
                st.session_state.video_frame_count += 1
                if st.session_state.video_frame_count % 10 != 0:
                    # Use cached species from last classification
                    species = st.session_state.last_species_cache.get(det_idx, None)
                    should_classify = False
            
            if should_classify:
                # Crop animal region
                crop = img_array[y1:y2, x1:x2]
                if crop.size > 0:
                    species, species_conf = classify_species(crop, speciesnet_model)
                    confidence = species_conf
                    # Cache for video frames
                    if is_video:
                        st.session_state.last_species_cache[det_idx] = species
        
        # Determine priority
        is_priority = (species in PRIORITY_CATEGORIES) or (category in PRIORITY_CATEGORIES)
        color = (255, 0, 0) if is_priority else (0, 255, 0)  # Red or Green
        
        # Draw bounding box
        cv2.rectangle(img_array, (x1, y1), (x2, y2), color, 3)
        
        # Create label
        label = f"{species if species else category}: {confidence:.2f}"
        
        # Draw label background
        (label_w, label_h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
        cv2.rectangle(img_array, (x1, y1 - label_h - 10), (x1 + label_w, y1), color, -1)
        
        # Draw label text
        cv2.putText(img_array, label, (x1, y1 - 5), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Log detection (skip for most video frames to reduce DB writes)
        if not is_video or st.session_state.video_frame_count % 10 == 0:
            log_detection(
                source_name=source_name,
                category=category,
                species=species,
                confidence=confidence,
                priority=1 if is_priority else 0
            )
        
        # Store result
        results.append({
            "category": category,
            "species": species,
            "confidence": confidence,
            "priority": is_priority
        })
    
    return img_array, results

# =============================================================================
# STREAMLIT UI
# =============================================================================

# =============================================================================
# WINDOW CAPTURE FUNCTION (Windows-specific)
# =============================================================================

def capture_window_background(hwnd):
    """
    Captures a specific window's content directly from Windows DWM,
    even when covered by the Streamlit browser window.
    
    Uses PrintWindow API to grab pixels directly from the GPU/DWM buffer.
    """
    import win32gui
    import win32ui
    from ctypes import windll
    
    left, top, right, bottom = win32gui.GetWindowRect(hwnd)
    width = right - left
    height = bottom - top
    if width <= 0 or height <= 0:
        return None

    hwndDC = win32gui.GetWindowDC(hwnd)
    mfcDC = win32ui.CreateDCFromHandle(hwndDC)
    saveDC = mfcDC.CreateCompatibleDC()

    saveBitMap = win32ui.CreateBitmap()
    saveBitMap.CreateCompatibleBitmap(mfcDC, width, height)
    saveDC.SelectObject(saveBitMap)

    # Try PW_RENDERFULLCONTENT first (best for hardware-accelerated content)
    result = windll.user32.PrintWindow(hwnd, saveDC.GetSafeHdc(), 2)
    
    # If that fails, try standard PrintWindow
    if result != 1:
        result = windll.user32.PrintWindow(hwnd, saveDC.GetSafeHdc(), 0)

    bmpinfo = saveBitMap.GetInfo()
    bmpstr = saveBitMap.GetBitmapBits(True)
    img = np.frombuffer(bmpstr, dtype=np.uint8)
    img.shape = (bmpinfo['bmHeight'], bmpinfo['bmWidth'], 4)

    # Clean up GDI objects to prevent memory leaks
    win32gui.DeleteObject(saveBitMap.GetHandle())
    saveDC.DeleteDC()
    mfcDC.DeleteDC()
    win32gui.ReleaseDC(hwnd, hwndDC)

    if result == 1:
        return cv2.cvtColor(img, cv2.COLOR_BGRA2RGB)
    return None

# =============================================================================

def main():
    """Main Streamlit application."""
    
    # Page configuration
    st.set_page_config(
        page_title="Wildlife Detection System - Bhopal",
        page_icon="🐯",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Inject custom CSS for professional styling
    inject_custom_css()
    
    # Initialize database
    init_database()
    
    # Check if models are loaded in session state
    if 'models_loaded' not in st.session_state:
        st.session_state.models_loaded = False
    
    # ALWAYS show header first
    create_header(models_loaded=st.session_state.models_loaded)
    
    # Load models if not already loaded
    if not st.session_state.models_loaded:
        detection_model = load_megadetector()
        speciesnet_model = load_speciesnet()
        
        if detection_model is None:
            st.error("ERROR: Failed to load detection models. Please check installation.")
            return
        
        # Store models in session state
        st.session_state.detection_model = detection_model
        st.session_state.speciesnet_model = speciesnet_model
        st.session_state.models_loaded = True
        
        # Force immediate rerun to update status badge
        st.rerun()
    
    # Get models from session state
    detection_model = st.session_state.detection_model
    speciesnet_model = st.session_state.speciesnet_model
    
    # Sidebar
    with st.sidebar:
        # Sidebar header
        st.markdown(f"""
            <div style='text-align: center; padding: 1rem 0 1.5rem 0; border-bottom: 2px solid {COLORS["border"]};'>
                <h2 style='margin: 0; color: #F8FAFC !important; border: none !important; padding: 0 !important;'>
                    Control Panel
                </h2>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Model Selection
        st.markdown(f"""
            <div style='background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;'>
                <h3 style='margin: 0 0 0.5rem 0; color: #F8FAFC !important;'>AI Model</h3>
            </div>
        """, unsafe_allow_html=True)
        
        # Check available models
        available_models = []
        if detection_model:
            if isinstance(detection_model, dict):
                if 'compact' in detection_model:
                    available_models.append("Fast (Compact)")
                if 'enhanced' in detection_model:
                    available_models.append("Accurate (Enhanced)")
            else:
                available_models.append("Accurate (Enhanced)")
        
        if len(available_models) > 1:
            model_choice = st.radio(
                "Select Detection Model",
                available_models,
                index=1,  # Default to Accurate
                help="Fast: 2x faster, good for clear images | Accurate: Better for partial/small animals"
            )
            
            # Store choice in session state
            if "Fast" in model_choice:
                st.session_state.selected_model = detection_model['compact']
                st.caption("0.5-1 sec per image | Good for clear wildlife photos")
            else:
                st.session_state.selected_model = detection_model['enhanced']
                st.caption("1-2 sec per image | Best for partial/distant animals")
        else:
            # Only one model available
            st.session_state.selected_model = detection_model.get('enhanced') or detection_model.get('compact') or detection_model
            st.info("Using available model")
        
        st.markdown(f"<div style='height: 1px; background: {COLORS['border']}; margin: 1.5rem 0;'></div>", unsafe_allow_html=True)
        
        # Detection Settings
        st.markdown(f"""
            <div style='background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;'>
                <h3 style='margin: 0 0 0.5rem 0; color: #F8FAFC !important;'>Detection Settings</h3>
            </div>
        """, unsafe_allow_html=True)
        
        # Sensitivity slider
        sensitivity = st.select_slider(
            "Detection Sensitivity",
            options=["Low", "Medium", "High", "Very High"],
            value="High",
            help="Higher sensitivity detects smaller/distant animals but may have more false positives"
        )
        
        # Map sensitivity to threshold
        sensitivity_map = {
            "Low": 0.5,
            "Medium": 0.35,
            "High": 0.25,
            "Very High": 0.15
        }
        
        st.session_state.detection_threshold = sensitivity_map[sensitivity]
        st.caption(f"Current threshold: {st.session_state.detection_threshold}")
        
        # Enhancement toggle
        st.session_state.use_enhancement = st.checkbox(
            "Image Enhancement",
            value=True,
            help="Enhance image quality for better small animal detection"
        )
        
        st.info("Video/Screen Mode: Uses optimized detection with higher threshold (0.30) to reduce false positives, especially for person detections.")
        
        st.markdown(f"<div style='height: 1px; background: {COLORS['border']}; margin: 1.5rem 0;'></div>", unsafe_allow_html=True)
        
        # Export CSV button
        st.markdown(f"""
            <div style='background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;'>
                <h3 style='margin: 0 0 0.5rem 0; color: #F8FAFC !important;'>Export Data</h3>
            </div>
        """, unsafe_allow_html=True)
        
        if st.button("Export Detection Report (CSV)", use_container_width=True):
            df = export_detections_csv()
            if not df.empty:
                csv = df.to_csv(index=False)
                st.download_button(
                    label="Download CSV",
                    data=csv,
                    file_name=f"detections_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
                st.success(f"{len(df)} detections ready for export")
            else:
                st.info("No detections logged yet")
        
        st.markdown(f"<div style='height: 1px; background: {COLORS['border']}; margin: 1.5rem 0;'></div>", unsafe_allow_html=True)
    
    # Main tabs
    tab1, tab2, tab3 = st.tabs([
        "Image & Camera Trap Upload",
        "Video File Analysis",
        "Screen Overlay Detection"
    ])
    
    # =============================================================================
    # TAB 1: IMAGE & CAMERA TRAP BATCH UPLOAD
    # =============================================================================
    with tab1:
        st.markdown(f"""
            <div class='custom-card'>
                <h2 style='color: {COLORS["primary"]}; margin: 0 0 0.5rem 0 !important; border: none !important; padding: 0 !important;'>
                    Image & Camera Trap Analysis
                </h2>
                <p style='color: #666; margin: 0; font-size: 1rem;'>
                    Upload single or multiple images (.jpg, .png) for wildlife detection and species classification
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        uploaded_files = st.file_uploader(
            "Choose image files",
            type=["jpg", "jpeg", "png"],
            accept_multiple_files=True,
            key="image_uploader"
        )
        
        if uploaded_files:
            st.success(f"{len(uploaded_files)} image(s) uploaded")
            
            # Process button
            if st.button("Analyze Images", type="primary", use_container_width=True):
                progress_bar = st.progress(0)
                
                for idx, uploaded_file in enumerate(uploaded_files):
                    st.markdown(f"### {uploaded_file.name}")
                    
                    # Load image
                    image = Image.open(uploaded_file)
                    
                    # Create columns for before/after
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("**Original**")
                        st.image(image, use_container_width=True)
                    
                    # Process image
                    with st.spinner(f"Processing {uploaded_file.name}..."):
                        annotated_img, results = process_image(
                            image, 
                            detection_model, 
                            speciesnet_model,
                            source_name=uploaded_file.name
                        )
                    
                    with col2:
                        st.markdown("**Detected**")
                        st.image(annotated_img, use_container_width=True)
                    
                    # Show results
                    if results:
                        # Check for priority alerts
                        priority_items = [r for r in results if r["priority"]]
                        if priority_items:
                            st.error("PRIORITY ALERT DETECTED!")
                            for item in priority_items:
                                st.warning(f"{item['species'] or item['category']} detected with {item['confidence']:.1%} confidence")
                        
                        # Results table
                        df_results = pd.DataFrame(results)
                        st.dataframe(df_results, use_container_width=True)
                    else:
                        st.info("No detections above confidence threshold")
                    
                    st.markdown("---")
                    
                    # Update progress
                    progress_bar.progress((idx + 1) / len(uploaded_files))
                
                st.success("All images processed successfully!")
    
    # =============================================================================
    # TAB 2: VIDEO FILE ANALYSIS
    # =============================================================================
    with tab2:
        st.markdown(f"""
            <div class='custom-card'>
                <h2 style='color: {COLORS["primary"]}; margin: 0 0 0.5rem 0 !important; border: none !important; padding: 0 !important;'>
                    Video File Analysis
                </h2>
                <p style='color: #666; margin: 0; font-size: 1rem;'>
                    Upload video files (.mp4, .avi, .mov) for frame-by-frame wildlife detection
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # Frame skip slider
        frame_skip = st.slider(
            "Frame Skip (for faster processing)",
            min_value=1,
            max_value=30,
            value=5,
            help="Process every Nth frame. Higher values = faster but may miss detections"
        )
        
        uploaded_video = st.file_uploader(
            "Choose a video file",
            type=["mp4", "avi", "mov"],
            key="video_uploader"
        )
        
        if uploaded_video:
            st.success(f"Video uploaded: {uploaded_video.name}")
            
            if st.button("Analyze Video", type="primary", use_container_width=True):
                # Save uploaded video to temp file
                tfile = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
                tfile.write(uploaded_video.read())
                video_path = tfile.name
                tfile.close()
                
                # Open video
                cap = cv2.VideoCapture(video_path)
                total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
                fps = int(cap.get(cv2.CAP_PROP_FPS))
                
                st.info(f"Video: {total_frames} frames @ {fps} FPS")
                
                # Progress tracking
                progress_bar = st.progress(0)
                status_text = st.empty()
                video_placeholder = st.empty()
                
                frame_count = 0
                processed_count = 0
                all_detections = []
                
                while cap.isOpened():
                    ret, frame = cap.read()
                    if not ret:
                        break
                    
                    # Process every Nth frame
                    if frame_count % frame_skip == 0:
                        # Process frame with video optimization
                        annotated_frame, results = process_image(
                            frame,
                            detection_model,
                            speciesnet_model,
                            source_name=f"{uploaded_video.name}_frame{frame_count}",
                            is_video=True
                        )
                        
                        # Display frame
                        video_placeholder.image(
                            cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB),
                            channels="RGB",
                            use_container_width=True
                        )
                        
                        all_detections.extend(results)
                        processed_count += 1
                    
                    frame_count += 1
                    
                    # Update progress
                    progress = frame_count / total_frames
                    progress_bar.progress(progress)
                    status_text.text(f"Processing: Frame {frame_count}/{total_frames}")
                
                cap.release()
                os.unlink(video_path)
                
                st.success(f"Video analysis complete! Processed {processed_count} frames")
                
                # Summary
                if all_detections:
                    st.subheader("Detection Summary")
                    df_summary = pd.DataFrame(all_detections)
                    
                    # Count by category/species
                    if 'species' in df_summary.columns:
                        species_counts = df_summary['species'].value_counts()
                        st.bar_chart(species_counts)
                    
                    st.dataframe(df_summary, use_container_width=True)
    
    # =============================================================================
    # TAB 3: SCREEN OVERLAY DETECTION
    # =============================================================================
    with tab3:
        st.markdown(f"""
            <div class='custom-card'>
                <h2 style='color: {COLORS["primary"]}; margin: 0 0 0.5rem 0 !important; border: none !important; padding: 0 !important;'>
                    Screen Overlay Detection
                </h2>
                <p style='color: #666; margin: 0; font-size: 1rem;'>
                    Detect wildlife in ANY video playing on your screen - Works with YouTube, VLC, security camera software, etc.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.info("How it works: Select a window or capture full screen, and the system will analyze it in real-time")
        
        st.warning("""
        ⚠️ **Important for Video Capture:**
        
        **PrintWindow API Limitation:** Browser video players (YouTube, Netflix, etc.) use GPU rendering that PrintWindow cannot capture live. 
        You'll see a static frame only.
        
        **Solutions:**
        1. ✅ **Full Screen Mode** - Play your video in fullscreen and select "Full Screen (Primary Monitor)"
        2. ✅ **External Video Players** - Use VLC, Windows Media Player, or downloaded videos
        3. ✅ **Screen Region Capture** - Arrange windows side-by-side: Video on LEFT, App on RIGHT, then select Full Screen
        
        For browser videos, Full Screen mode works best!
        """)
        
        # Window selection
        import pygetwindow as gw
        
        # Get list of all open windows
        try:
            all_windows = gw.getAllTitles()
            
            # Filter out empty and system windows more carefully
            visible_windows = []
            excluded_keywords = ['', 'default ime', 'msctfimeui', 'program manager', 'windows input experience']
            
            for w in all_windows:
                w_lower = w.lower().strip()
                # Only exclude if completely empty or matches system keywords exactly
                if w_lower and not any(keyword == w_lower for keyword in excluded_keywords):
                    visible_windows.append(w)
            
            # Remove duplicates while preserving order
            seen = set()
            visible_windows = [x for x in visible_windows if not (x in seen or seen.add(x))]
            
            # Add full screen option at the beginning
            visible_windows = ["Full Screen (Primary Monitor)"] + visible_windows
            
            # Show window count
            st.caption(f"Found {len(visible_windows)-1} open windows")
            
        except Exception as e:
            st.error(f"Window detection error: {e}")
            import traceback
            st.code(traceback.format_exc())
            visible_windows = ["Full Screen (Primary Monitor)"]
        
        selected_window = st.selectbox(
            "Select Window to Capture",
            visible_windows,
            help="Choose which window/application to monitor. Full screen captures entire primary monitor."
        )
        
        # Store selected window in session state
        st.session_state.selected_window = selected_window
        
        # Settings
        col1, col2 = st.columns(2)
        with col1:
            capture_interval = st.slider(
                "Capture Interval (seconds)",
                min_value=0.5,
                max_value=5.0,
                value=1.0,
                step=0.5,
                help="How often to capture and analyze the screen"
            )
        
        with col2:
            show_overlay_preview = st.checkbox(
                "Show Captured Frames",
                value=True,
                help="Display captured screenshots in the app"
            )
        
        st.markdown("---")
        
        # Instructions
        with st.expander("Instructions - How to Use Screen Overlay", expanded=False):
            st.markdown("""
            ### How to Use Screen Overlay Detection:
            
            1. **Open your video source** in another window:
               - YouTube wildlife live stream
               - VLC player with security camera feed
               - IP camera software (Hikvision, Dahua, etc.)
               - Any video player or streaming app
            
            2. **Position the video** to be visible on screen
            
            3. **Click "Start Screen Detection"** below
            
            4. **The system will**:
               - Capture your screen at regular intervals
               - Detect animals, persons, vehicles
               - Show bounding boxes in preview
               - Log all detections to database
               - Alert on priority detections
            
            5. **Click "Stop Detection"** when done
            
            ### Pro Tips:
            - Run video in **full screen** for best results
            - Use **higher capture intervals** (2-3 sec) for better performance
            - Works great with **live security camera feeds**
            - **Multi-monitor?** It captures the primary monitor only
            """)
        
        st.markdown("---")
        
        # Control buttons
        col1, col2, col3 = st.columns([2, 2, 1])
        with col1:
            start_overlay_button = st.button(
                "Start Screen Detection", 
                type="primary", 
                use_container_width=True,
                help="Start capturing and detecting from screen"
            )
        with col2:
            stop_overlay_button = st.button(
                "Stop Detection", 
                use_container_width=True,
                help="Stop screen capture"
            )
        
        # Overlay feed placeholder
        overlay_placeholder = st.empty()
        status_placeholder = st.empty()
        detection_info = st.empty()
        
        # Session state for overlay control
        if 'overlay_running' not in st.session_state:
            st.session_state.overlay_running = False
        if 'screen_all_detections' not in st.session_state:
            st.session_state.screen_all_detections = []
        
        if start_overlay_button:
            st.session_state.overlay_running = True
            st.session_state.screen_all_detections = []  # Reset detections
            status_placeholder.success("Screen detection started - Minimize this window to see your video!")
        
        if stop_overlay_button:
            st.session_state.overlay_running = False
            status_placeholder.info("Screen detection stopped")
        
        # Screen overlay processing
        if st.session_state.overlay_running:
            import time
            import pygetwindow as gw
            
            # Initialize screen capture
            sct = mss()
            
            # Get the window selection from session state
            selected_window = st.session_state.get('selected_window', 'Full Screen (Primary Monitor)')
            
            # Determine capture method and get window handle if needed
            target_hwnd = None
            capture_region = None
            
            if selected_window == "Full Screen (Primary Monitor)":
                # Get primary monitor for full screen capture
                monitor = sct.monitors[1]  # Monitor 1 is primary
                capture_region = monitor
                status_placeholder.success(f"LIVE - Capturing full screen ({monitor['width']}x{monitor['height']})")
            else:
                # Capture specific window using PrintWindow API
                try:
                    # Find the window
                    matching_windows = gw.getWindowsWithTitle(selected_window)
                    
                    if len(matching_windows) == 0:
                        st.error(f"No window found with title: '{selected_window}'")
                        st.session_state.overlay_running = False
                    else:
                        win = matching_windows[0]
                        target_hwnd = win._hWnd  # Get Windows handle
                        status_placeholder.success(f"LIVE - Capturing '{selected_window}' ({win.width}x{win.height})")
                except Exception as e:
                    st.error(f"Could not capture window '{selected_window}'. Error: {e}")
                    st.info("Window may have been closed or minimized. Try selecting it again.")
                    st.session_state.overlay_running = False
            
            if not capture_region and not target_hwnd:
                st.session_state.overlay_running = False
            
            frame_count = 0
            detection_count = 0
            
            # Main capture loop
            while st.session_state.overlay_running and frame_count < 1000:
                try:
                    # Capture based on method
                    if selected_window == "Full Screen (Primary Monitor)":
                        # Use mss for full screen
                        screenshot = sct.grab(capture_region)
                        screen_img = np.array(screenshot)
                        # Convert BGRA to RGB
                        if screen_img.shape[2] == 4:
                            screen_img = cv2.cvtColor(screen_img, cv2.COLOR_BGRA2RGB)
                    else:
                        # Use PrintWindow API for specific window (captures even when hidden)
                        screen_img = capture_window_background(target_hwnd)
                        if screen_img is None:
                            st.warning("Target window was minimized or closed. Keep it open (not minimized to taskbar).")
                            break
                    
                    # Process the screenshot with video optimization
                    annotated_img, results = process_image(
                        screen_img,
                        detection_model,
                        speciesnet_model,
                        source_name=f"ScreenCapture_{frame_count}",
                        is_video=True
                    )
                    
                    # Store all detections for summary
                    st.session_state.screen_all_detections.extend(results)
                    
                    # Show preview if enabled
                    if show_overlay_preview:
                        # Resize for display
                        display_width = 800
                        aspect_ratio = screen_img.shape[0] / screen_img.shape[1]
                        display_height = int(display_width * aspect_ratio)
                        
                        display_img = cv2.resize(annotated_img, (display_width, display_height))
                        
                        overlay_placeholder.image(
                            display_img,
                            caption=f"Frame {frame_count} - {len(results)} detection(s)",
                            use_container_width=True
                        )
                    
                    # Update detection info
                    if results:
                        detection_count += len(results)
                        
                        # Show priority alerts
                        priority_items = [r for r in results if r["priority"]]
                        if priority_items:
                            detection_info.error(
                                f"PRIORITY ALERT! {priority_items[0]['species'] or priority_items[0]['category']} detected! ({len(results)} total detections)"
                            )
                        else:
                            detection_info.success(
                                f"Detected: {', '.join(set([r['species'] or r['category'] for r in results]))} ({detection_count} total so far)"
                            )
                    
                    frame_count += 1
                    
                    # Wait for next capture
                    time.sleep(capture_interval)
                    
                except Exception as e:
                    st.error(f"Screen capture error: {e}")
                    st.session_state.overlay_running = False
                    break
            
            # Cleanup
            st.session_state.overlay_running = False
            status_placeholder.info(f"Screen detection session ended - Captured {frame_count} frames, {detection_count} detections")
        
        # Show detection summary after session ends
        if len(st.session_state.screen_all_detections) > 0 and not st.session_state.overlay_running:
            st.markdown("---")
            st.subheader("Detection Summary")
            df_summary = pd.DataFrame(st.session_state.screen_all_detections)
            
            # Count by category/species
            if 'species' in df_summary.columns:
                species_counts = df_summary['species'].value_counts()
                st.bar_chart(species_counts)
            
            st.dataframe(df_summary, use_container_width=True)
        
        # Additional info
        st.markdown("---")
        st.markdown("### Use Cases for Screen Overlay:")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            **Security & Monitoring:**
            - Monitor live CCTV feeds
            - Analyze IP camera software
            - Track wildlife in security systems
            """)
        with col2:
            st.markdown("""
            **Research & Education:**
            - Analyze YouTube wildlife videos
            - Study streaming camera trap footage
            - Educational wildlife content
            """)

# =============================================================================
# APPLICATION ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    main()
