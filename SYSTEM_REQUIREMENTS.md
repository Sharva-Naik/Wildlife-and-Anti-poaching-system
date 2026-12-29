# System Requirements

## Hardware Requirements

### Minimum
- **CPU**: Dual-core processor (Intel i3 or equivalent)
- **RAM**: 4 GB
- **Storage**: 500 MB free space (models included in repository)
- **Display**: 1280x720 resolution

### Recommended
- **CPU**: Quad-core processor (Intel i5/i7 or equivalent)
- **RAM**: 8 GB or more
- **Storage**: 1 GB free space
- **Display**: 1920x1080 resolution
- **GPU**: Optional (not required, runs on CPU)

## Operating System

### Windows
- **Windows 10** or **Windows 11** (64-bit)
- **PowerShell 5.1+** (included with Windows)

### Linux (Tested on Ubuntu 20.04+)
- Python 3.11 or 3.12
- Bash shell
- X11 or Wayland display server

### macOS
- macOS 11 Big Sur or later
- Python 3.11 or 3.12

## Software Dependencies

### Python Version
- **Python 3.11** or **Python 3.12** (required)
- Python 3.10 may work but is not tested
- Python 3.13+ not yet supported by all dependencies

### System Packages

#### Windows
No additional system packages required. All dependencies are Python packages installed via pip.

#### Linux (Debian/Ubuntu)
```bash
sudo apt-get update
sudo apt-get install -y \
    python3-pip \
    python3-venv \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgomp1 \
    libglib2.0-dev
```

#### macOS
```bash
brew install python@3.11
```

## Internet Connectivity

### Initial Setup
- **Required**: Internet connection needed only during initial setup to install Python dependencies
- **Download size**: ~500 MB for all Python packages

### Runtime Operation
- **NOT Required**: Application runs 100% offline after setup
- **Models**: All AI models (324 MB) are included in the repository
- **No external API calls**: All processing happens locally

## Browser Requirements

The application runs in a web browser but is served locally (localhost).

### Supported Browsers
- **Google Chrome** (recommended) - version 90+
- **Microsoft Edge** - version 90+
- **Mozilla Firefox** - version 88+
- **Safari** - version 14+ (macOS)

### Browser Permissions
No special permissions required (runs on localhost:8501)

## Screen Capture Requirements

For the Screen Overlay Detection feature:

### Windows
- Requires **pywin32** (included in requirements.txt)
- Uses Windows Graphics API (GDI32)
- Works with all desktop applications

### Linux
- Requires **mss** (included in requirements.txt)
- Requires X11 or Wayland
- May need `xhost +local:` for some configurations

### macOS
- Requires **mss** (included in requirements.txt)
- May require Screen Recording permissions (macOS will prompt)

## File System Requirements

### Permissions
- **Read/Write access** to application directory
- **Read access** to video files and images you want to analyze
- **Write access** for SQLite database (`sightings.db`)

### Storage Breakdown
```
Total: ~500 MB
├── Models: 324 MB (included)
│   ├── MDV6-yolov10-c: 9 MB (compact detector)
│   ├── MDV6-yolov10-e: 113 MB (enhanced detector)
│   └── terai-nepal: 202 MB (species classifier)
├── Python venv: ~150 MB (created during setup)
└── Application code: <5 MB
```

## Network Ports

- **Port 8501**: Used by Streamlit for local web interface
- Ensure this port is not blocked by firewall
- No ports need to be opened externally

## Known Limitations

### Hardware Acceleration
- **GPU not required**: Application runs efficiently on CPU
- ONNX Runtime automatically uses available optimizations
- GPU support via CUDA/TensorRT not currently enabled

### Video Formats
Supported formats depend on OpenCV installation:
- ✅ MP4 (H.264, H.265)
- ✅ AVI
- ✅ MOV
- ✅ MKV
- ✅ WebM
- ⚠️ Proprietary codecs may require additional system codecs

### Screen Capture Limitations
- **Browser videos**: Hardware-accelerated video (YouTube, Netflix) may show static frames when captured via window selection. Use Full Screen capture mode for best results.
- **DRM-protected content**: Cannot capture protected streaming content
- **Multi-monitor**: Full screen capture targets primary monitor only

## Troubleshooting

### Python Version Check
```bash
python --version
# Should show Python 3.11.x or 3.12.x
```

### Port Already in Use
If port 8501 is occupied:
```bash
# Windows PowerShell
netstat -ano | findstr :8501

# Linux/macOS
lsof -i :8501
```

### Missing System Libraries (Linux)
If you get errors about missing `.so` files:
```bash
sudo apt-get install -y libglib2.0-0 libsm6 libxext6 libxrender-dev libgomp1
```

### Display Issues (Linux)
For headless servers or screen capture issues:
```bash
export DISPLAY=:0
xhost +local:
```
