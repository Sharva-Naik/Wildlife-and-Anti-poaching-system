# Wildlife Detection & Anti-Poaching Surveillance System

**100% Offline Wildlife Detection for Forest Rangers**

Offline-first desktop application using Microsoft's MegaDetectorV6 and SpeciesNet for real-time detection and classification of Indian wildlife. Designed for forest rangers in Bhopal and remote conservation areas.

![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-blue)
![License](https://img.shields.io/badge/License-Apache%202.0-green)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey)
![Status](https://img.shields.io/badge/Status-Production%20Ready-success)

---

## 🚀 Quick Start (60 Seconds)

### Windows - Just Double-Click!

**Step 1**: Install [Python 3.11 or 3.12](https://www.python.org/downloads/) (check "Add Python to PATH")

**Step 2**: Double-click this file:
```
Run_Wildlife_Monitor.bat
```

**That's it!** First run takes 2-4 minutes to set up everything automatically.

📖 **Detailed guide**: [QUICK_START.md](QUICK_START.md)

---

## ✨ Features

### 🎯 Core Capabilities
- **100% Offline** - Works without internet after setup
- **Multi-Source Detection** - Images, videos, live feeds, screen overlay
- **Indian Wildlife** - Optimized for Bhopal region (Tiger, Leopard, Bear, Deer, etc.)
- **Real-Time Analysis** - Fast detection with compact YOLO model
- **Priority Alerts** - Red alerts for persons and vehicles (anti-poaching)

### 🧠 Models (Included)
- **MegaDetectorV6 Compact** (9 MB) - Fast real-time detection
- **MegaDetectorV6 Enhanced** (113 MB) - High-accuracy detection
- **SpeciesNet** (202 MB) - Species classification

### 📊 Data Management
- **SQLite Database** - Automatic detection logging
- **CSV Export** - Easy data sharing
- **Detection Summary** - Per-session statistics
- **Priority Filtering** - Focus on high-risk detections

---

## 📸 Screenshots

### Image Analysis
Detect wildlife in uploaded images with bounding boxes and confidence scores.

### Video Analysis
Frame-by-frame analysis of video files with detection summaries.

### Screen Overlay
Capture and analyze video playing on screen (YouTube, VLC, security cameras).

---

## 🖥️ System Requirements

### Minimum
- **OS**: Windows 10/11, Ubuntu 20.04+, or macOS 11+
- **CPU**: Dual-core processor
- **RAM**: 4 GB
- **Storage**: 500 MB (models included)

### Recommended
- **CPU**: Quad-core processor (i5/i7)
- **RAM**: 8 GB
- **Display**: 1920x1080

**No GPU required** - Runs efficiently on CPU

📖 **Full requirements**: [SYSTEM_REQUIREMENTS.md](SYSTEM_REQUIREMENTS.md)

---

## 📦 What's Included

```
wildlife-detection-system/
├── Run_Wildlife_Monitor.bat    ← Double-click to start!
├── models/                      ← AI models (324 MB, included)
│   ├── MDV6-yolov10-c/         ← Fast detector
│   ├── MDV6-yolov10-e/         ← Accurate detector
│   └── terai-nepal/            ← Species classifier
├── app.py                       ← Main application
├── requirements.txt             ← Python dependencies
└── [documentation files]
```

**Everything included** - No external downloads needed after setup!

---

## 🎓 Usage

### Starting the Application

**Method 1**: Double-click desktop shortcut ("Wildlife Monitor")

**Method 2**: Double-click `Run_Wildlife_Monitor.bat`

**Method 3**: Manual start
```bash
.\venv\Scripts\activate    # Windows
streamlit run app.py
```

### Analyzing Wildlife

**Image Analysis Tab**:
1. Upload image (JPG, PNG)
2. Select model (Fast or Accurate)
3. Adjust sensitivity if needed
4. Click "Detect Wildlife"
5. View results with bounding boxes

**Video Analysis Tab**:
1. Upload video (MP4, AVI, MOV)
2. Select frame skip for speed
3. Click "Process Video"
4. Wait for analysis
5. Download annotated video

**Screen Overlay Tab**:
1. Play video fullscreen (YouTube, VLC, etc.)
2. Alt+Tab back to app
3. Select "Full Screen (Primary Monitor)"
4. Click "Start Detection"
5. Real-time analysis begins

---

## 🌲 Species Detected

### Wildlife (10 species from terai-nepal model)
- 🐯 **Tiger**
- 🐆 **Leopard**
<<<<<<< HEAD
- 🐻 **Black Bear**
- 🦌 **Deer** (Sambar, Chital, etc.)
=======
- 🐻 **Sloth Bear**
- 🦌 **Deer**
>>>>>>> 3451439f7280dae21fc18ceed77a0c1ac4b7e10a
- 🐗 **Wild Boar**
- 🐃 **Buffalo** (Water Buffalo)
- 🦏 **Rhino** (Indian Rhinoceros)
- 🐘 **Elephant**
<<<<<<< HEAD
- 🦅 **Bird**
- 🦊 **Other Carnivores** (Fox, Jackal, etc.)
=======
- 🐃 **Gaur (Indian Bison)**
>>>>>>> 3451439f7280dae21fc18ceed77a0c1ac4b7e10a

### Priority Detections (Anti-Poaching)
- 🚨 **Person** - Potential poacher
- 🚨 **Vehicle** - Unauthorized entry

**Red bounding boxes** automatically flag priority detections.

---

## 📖 Documentation

### User Guides
- [**QUICK_START.md**](QUICK_START.md) - Start using in 60 seconds
- [**TROUBLESHOOTING.md**](TROUBLESHOOTING.md) - Common issues & solutions

### Technical Documentation
- [**SYSTEM_REQUIREMENTS.md**](SYSTEM_REQUIREMENTS.md) - Hardware & software requirements
- [**DEPLOYMENT.md**](DEPLOYMENT.md) - GitHub upload & offline deployment
- [**OFFLINE_DEPLOYMENT.md**](OFFLINE_DEPLOYMENT.md) - Remote station setup
- [**MODELS_README.md**](MODELS_README.md) - AI model specifications

---

## 🔧 Advanced Setup

### Manual Installation (Linux/macOS)

```bash
# Clone repository
git clone https://github.com/USERNAME/wildlife-detection-system.git
cd wildlife-detection-system

# Create virtual environment
python3 -m venv venv
source venv/bin/activate    # Linux/macOS

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

### Configuration

Edit `.streamlit/config.toml` to customize:
- Theme colors
- Port number
- Browser behavior

---

## 🌍 Offline Deployment

Perfect for remote forest stations with no internet:

### USB Drive Distribution
1. Copy entire folder to USB
2. Run `Run_Wildlife_Monitor.bat` on target machine
3. First run requires internet for `pip install` only
4. After that, 100% offline

### Pre-configured Package
1. Run setup on internet-connected machine
2. Copy folder with `venv/` included
3. Deploy to offline machines
4. Ready to run immediately

📖 **Full guide**: [OFFLINE_DEPLOYMENT.md](OFFLINE_DEPLOYMENT.md)

---

## 🛠️ Troubleshooting

### "Python is not installed"
Install Python 3.11/3.12 from python.org and check "Add Python to PATH"

### "AI models not found"
Verify `models/` folder contains all three model directories with `.onnx` files

### Browser doesn't open
Manually navigate to http://localhost:8501

### Port 8501 in use
```bash
netstat -ano | findstr :8501
taskkill /PID <PID> /F
```

📖 **Full troubleshooting**: [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

---

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Test thoroughly
4. Submit pull request

---

## 📄 License

This project uses open-source AI models:

- **MegaDetectorV6**: Microsoft AI for Earth (Apache 2.0 compatible)
- **SpeciesNet**: Conservation AI (Open source)
- **Application Code**: Apache 2.0

See `models/*/LICENSE.md` for individual model licenses.

---

## 🙏 Acknowledgments

- **Microsoft AI for Earth** - MegaDetectorV6 models
- **Conservation AI** - SpeciesNet classifier
- **Sparrow Model Zoo** - Model hosting and distribution
- **Bhopal Forest Department** - Field testing and feedback

---

## 📞 Support

- **Issues**: Open a GitHub issue
- **Email**: sharvanaik20@gmail.com
- **Documentation**: Check the docs folder

---

## ⭐ Star This Project

If this helps your conservation efforts, please star the repository!

**Made for forest rangers 🌲 Protecting wildlife 🐯**
