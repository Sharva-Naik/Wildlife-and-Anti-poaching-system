"""
Professional UI Components for Wildlife Detection System
Clean, modern styling without tacky gradients
"""

import streamlit as st
import base64
from pathlib import Path

COLORS = {
    "primary": "#10B981",    # Emerald Green
    "secondary": "#F59E0B",  # Amber
    "danger": "#EF4444",     # Alert Red
    "bg_card": "#1E293B",    # Slate 800
    "border": "#334155",     # Slate 700
    "text_muted": "#94A3B8"  # Slate 400
}

def get_base64_image(image_path):
    """Convert image to base64 for CSS background"""
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except:
        return None

def inject_custom_css():
    # Load background image as base64
    bg_path = Path(__file__).parent / "background.jpg"
    bg_base64 = get_base64_image(bg_path)
    
    if bg_base64:
        bg_style = f"""
        .stApp {{
            background: 
                linear-gradient(rgba(10, 15, 26, 0.75), rgba(10, 15, 26, 0.75)),
                url('data:image/jpeg;base64,{bg_base64}') !important;
            background-size: cover !important;
            background-attachment: fixed !important;
            background-position: center !important;
            background-repeat: no-repeat !important;
        }}
        """
    else:
        # Fallback to gradient
        bg_style = f"""
        .stApp {{
            background-color: #0a0f1a !important;
        }}
        """
    
    st.markdown(f"""
    <style>
        /* v2.2 - Tabs centered with 150px left padding to account for sidebar */
        
        /* Clean, modern typography & tighter layout */
        .block-container {{
            padding-top: 1.5rem !important;
            padding-bottom: 2rem !important;
            max-width: 1200px;
        }}
        
        /* Nature-themed background with dark tropical leaves */
        {bg_style}
        
        /* Sleek Tabs - CENTERED WITH BORDERS (accounting for sidebar) */
        [data-testid="stHorizontalBlock"]:has(.stTabs) {{
            display: flex !important;
            justify-content: center !important;
            width: 100% !important;
            padding-left: 150px !important;
        }}
        
        .stTabs {{
            display: flex !important;
            justify-content: center !important;
            margin: 2rem auto !important;
            max-width: 900px !important;
            width: 100% !important;
        }}
        
        .stTabs [data-baseweb="tab-list"] {{
            gap: 8px !important;
            background-color: rgba(30, 41, 59, 0.9) !important;
            padding: 8px !important;
            border-radius: 12px !important;
            border: 2px solid {COLORS['border']} !important;
            backdrop-filter: blur(10px) !important;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3) !important;
            display: flex !important;
            justify-content: center !important;
            margin: 0 auto !important;
        }}
        
        .stTabs [data-baseweb="tab"] {{
            border-radius: 8px !important;
            padding: 10px 24px !important;
            font-weight: 500 !important;
            color: {COLORS['text_muted']} !important;
            border: 1px solid transparent !important;
            transition: all 0.2s ease !important;
        }}
        
        .stTabs [data-baseweb="tab"]:hover {{
            border-color: {COLORS['border']} !important;
            background-color: rgba(51, 65, 85, 0.5) !important;
        }}
        
        .stTabs [aria-selected="true"] {{
            background-color: {COLORS['primary']} !important;
            color: #0F172A !important;
            font-weight: 700 !important;
            border: 2px solid {COLORS['primary']} !important;
            box-shadow: 0 2px 8px rgba(16, 185, 129, 0.4) !important;
        }}

        /* Sleek File Uploader matching dark theme */
        [data-testid="stFileUploader"] {{
            background-color: rgba(30, 41, 59, 0.9);
            border: 1px dashed {COLORS['border']};
            border-radius: 10px;
            padding: 1.5rem;
            backdrop-filter: blur(10px);
        }}
        [data-testid="stFileUploader"]:hover {{
            border-color: {COLORS['primary']};
        }}

        /* Compact Metric Cards */
        [data-testid="stMetric"] {{
            background-color: rgba(30, 41, 59, 0.9);
            border: 1px solid {COLORS['border']};
            border-radius: 8px;
            padding: 12px 16px;
            backdrop-filter: blur(10px);
        }}

        /* Buttons */
        .stButton > button {{
            background-color: {COLORS['primary']};
            color: #0F172A;
            border: none;
            border-radius: 8px;
            padding: 0.5rem 1.5rem;
            font-weight: 600;
            transition: all 0.2s ease;
        }}
        
        .stButton > button:hover {{
            background-color: #059669;
            transform: translateY(-1px);
        }}

        /* Download Button */
        .stDownloadButton > button {{
            background-color: {COLORS['secondary']};
            color: #0F172A;
            border-radius: 8px;
            padding: 0.5rem 1.5rem;
            font-weight: 600;
        }}
        
        .stDownloadButton > button:hover {{
            background-color: #D97706;
        }}

        /* Sidebar Styling */
        [data-testid="stSidebar"] {{
            background-color: rgba(15, 23, 42, 0.95);
            border-right: 1px solid {COLORS['border']};
            backdrop-filter: blur(10px);
        }}

        /* Progress Bar */
        .stProgress > div > div > div > div {{
            background-color: {COLORS['primary']};
        }}

        /* Info/Success/Warning/Error boxes */
        .stAlert {{
            border-radius: 8px;
            border: 1px solid {COLORS['border']};
            background-color: rgba(30, 41, 59, 0.9);
            backdrop-filter: blur(10px);
        }}

        /* Hide default Streamlit chrome */
        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}
        header {{background: transparent !important;}}
        
        /* Clean headings */
        h1, h2, h3 {{
            font-weight: 700;
        }}
        
        /* Dataframe styling */
        [data-testid="stDataFrame"] {{
            border-radius: 8px;
            overflow: hidden;
            background-color: rgba(30, 41, 59, 0.9);
            backdrop-filter: blur(10px);
        }}
        
        /* Content cards with semi-transparent background */
        .custom-card {{
            background-color: rgba(30, 41, 59, 0.9);
            backdrop-filter: blur(10px);
            border-radius: 10px;
            padding: 1.5rem;
            border: 1px solid {COLORS['border']};
        }}
        
        /* Images */
        [data-testid="stImage"] {{
            border-radius: 8px;
            overflow: hidden;
        }}
    </style>
    """, unsafe_allow_html=True)

def create_header(models_loaded=False):
    """Create header with dynamic status based on model loading"""
    if models_loaded:
        status_text = "SYSTEM ACTIVE"
        status_color = COLORS['primary']
        status_bg = "rgba(16, 185, 129, 0.15)"
        pulse_animation = ""
    else:
        status_text = "LOADING..."
        status_color = COLORS['secondary']
        status_bg = "rgba(245, 158, 11, 0.15)"
        pulse_animation = "animation: pulse 1.5s infinite;"
    
    st.markdown(f"""
        <style>
            @keyframes pulse {{
                0%, 100% {{ opacity: 1; }}
                50% {{ opacity: 0.5; }}
            }}
        </style>
        <div style="text-align: center; padding-bottom: 1rem; margin-bottom: 1.5rem; 
                    border-bottom: 1px solid {COLORS['border']};">
            <h1 style="margin: 0 0 1rem 0; font-size: 2rem; font-weight: 700; color: #F8FAFC;">
                Animal Tracking and Anti-poaching Surveillance
            </h1>
            <div style="display: inline-block; background: {status_bg}; 
                        color: {status_color}; border: 1px solid {status_color}; 
                        padding: 6px 16px; border-radius: 20px; font-size: 0.85rem; font-weight: 600;
                        {pulse_animation}">
                ● {status_text}
            </div>
        </div>
    """, unsafe_allow_html=True)

def create_stat_card(icon, title, value, description="", color="primary"):
    """Create a styled statistics card"""
    # Keep for backward compatibility but simplified
    pass

def create_alert_banner(message, alert_type="info"):
    """Create styled alert banner"""
    # Keep for backward compatibility but simplified
    pass

def create_divider(text=""):
    """Create styled divider with optional text"""
    if text:
        st.markdown(f"""
            <div style='display: flex; align-items: center; margin: 1.5rem 0;'>
                <div style='flex: 1; height: 1px; background: {COLORS["border"]};'></div>
                <div style='padding: 0 1rem; color: {COLORS["text_muted"]}; font-weight: 600; font-size: 0.85rem;'>{text}</div>
                <div style='flex: 1; height: 1px; background: {COLORS["border"]};'></div>
            </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
            <div style='height: 1px; background: {COLORS["border"]}; margin: 1.5rem 0;'></div>
        """, unsafe_allow_html=True)

def create_feature_card(icon, title, description):
    """Create feature highlight card"""
    # Keep for backward compatibility but simplified
    pass
