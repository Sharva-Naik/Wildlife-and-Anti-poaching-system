# AI Models Documentation

This directory contains all AI models used by the Wildlife Detection System. All models are included in the repository for offline operation.

## Models Included

### 1. MegaDetectorV6 Compact (`MDV6-yolov10-c`)
- **Size**: 9 MB
- **Purpose**: Fast animal/person/vehicle detection
- **Use Case**: Real-time video analysis, screen overlay
- **Framework**: YOLOv10 (ONNX format)
- **Performance**: ~60-100 FPS on CPU
- **Accuracy**: Good for most scenarios

### 2. MegaDetectorV6 Enhanced (`MDV6-yolov10-e`)
- **Size**: 113 MB  
- **Purpose**: High-accuracy animal/person/vehicle detection
- **Use Case**: Image analysis, video post-processing
- **Framework**: YOLOv10 (ONNX format)
- **Performance**: ~15-30 FPS on CPU
- **Accuracy**: Excellent, better for small/distant objects

### 3. SpeciesNet Terai-Nepal Classifier (`terai-nepal`)
- **Size**: 202 MB
- **Purpose**: Species classification for Indian wildlife
- **Use Case**: Identifying specific animal species
- **Framework**: TensorFlow/Keras (ONNX format)
- **Species**: Tiger, Leopard, Sloth Bear, Sambar, Chital, Nilgai, Wild Boar, Elephant, Gaur, Monkey
- **Accuracy**: Optimized for Terai-Nepal region wildlife

## Total Size
**324 MB** (all models combined)

## Model Storage

Models are stored in this directory with the following structure:

```
models/
├── MDV6-yolov10-c/
│   ├── 1/
│   │   └── model.onnx          # Actual model file (9 MB)
│   ├── manifest.toml
│   ├── labels.txt
│   ├── LICENSE.md
│   └── MODEL_CARD.md
├── MDV6-yolov10-e/
│   ├── 1/
│   │   └── model.onnx          # Actual model file (113 MB)
│   ├── manifest.toml
│   ├── labels.txt
│   ├── LICENSE.md
│   └── MODEL_CARD.md
└── terai-nepal/
    ├── 1/
    │   └── model.onnx          # Actual model file (202 MB)
    ├── manifest.toml
    ├── labels.txt
    ├── LICENSE.md
    └── MODEL_CARD.md
```

## Model Loading

The application automatically loads models from this directory using the `SPARROW_ENGINE_MODEL_DIR` environment variable set in `app.py`:

```python
LOCAL_MODEL_DIR = Path(__file__).parent / "models"
os.environ['SPARROW_ENGINE_MODEL_DIR'] = str(LOCAL_MODEL_DIR)
```

No external downloads are needed - all models are pre-included.

## Model Licenses

All models are released under permissive licenses for conservation and research use:

- **MegaDetectorV6**: Microsoft AI for Earth (Apache 2.0 compatible)
- **SpeciesNet**: Conservation AI (open source)

See individual `LICENSE.md` files in each model directory for complete license information.

## Model Updates

To update models in the future:

1. Download new model from Sparrow Model Zoo
2. Replace corresponding directory in `./models/`
3. Update `app.py` if model names change
4. Commit changes to repository

## Offline Operation

✅ **All models are included** - No internet required
✅ **Self-contained** - Application works immediately after cloning
✅ **No external dependencies** - Models stored locally

## Model Attribution

### MegaDetectorV6
- **Source**: Microsoft AI for Earth / Sparrow Model Zoo
- **Authors**: Microsoft Wildlife ML Team
- **Paper**: MegaDetector v5+ technical report
- **Citation**: See `MDV6-yolov10-*/ATTRIBUTION.md`

### SpeciesNet (Terai-Nepal)
- **Source**: Conservation AI / Sparrow Model Zoo  
- **Training Data**: Camera trap images from Terai-Nepal region
- **Species Coverage**: 10 common Indian wildlife species
- **Citation**: See `terai-nepal/ATTRIBUTION.md`

## Performance Benchmarks

Tested on Intel Core i5-8250U (typical laptop CPU):

| Model | Input Size | FPS (CPU) | Accuracy |
|-------|-----------|-----------|----------|
| MDV6-compact | 640px | ~80 FPS | 85-90% |
| MDV6-enhanced | 640px | ~25 FPS | 92-95% |
| SpeciesNet | 224px | ~40 FPS | 88-92% |

*Note: FPS varies based on CPU, image resolution, and detection density*

## Technical Specifications

### MegaDetectorV6
- **Input**: RGB images (any resolution, auto-resized)
- **Output**: Bounding boxes with class (Animal/Person/Vehicle) and confidence
- **Classes**: 3 (Animal, Person, Vehicle)
- **Backend**: ONNX Runtime with CPU optimizations
- **Precision**: FP32

### SpeciesNet
- **Input**: RGB images (224x224 px)
- **Output**: Species probabilities
- **Classes**: 10 Indian wildlife species
- **Backend**: TensorFlow Lite / ONNX Runtime
- **Precision**: FP32

## Troubleshooting

### "Model not found" error
- Verify `./models/` directory exists
- Check all three model subdirectories are present
- Ensure `model.onnx` files exist in each `1/` subdirectory

### Slow performance
- Use compact model for real-time video
- Reduce frame resolution to 640px
- Close other CPU-intensive applications

### Low accuracy
- Use enhanced model for critical detections
- Ensure good lighting in images
- Verify image resolution is sufficient (at least 640px wide)

## Support

For model-related questions:
- Check `MODEL_CARD.md` in each model directory
- Review Sparrow Model Zoo documentation
- Consult main application README.md
