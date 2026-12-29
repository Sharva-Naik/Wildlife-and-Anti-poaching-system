# Quick Start Guide

## 🚀 Fastest Way to Start

### Windows Users (Recommended)

**Just double-click this file:**
```
Run_Wildlife_Monitor.bat
```

That's it! The script will:
1. ✅ Check Python installation
2. ✅ Create virtual environment (first time only)
3. ✅ Install dependencies (first time only, ~2-4 minutes)
4. ✅ Create desktop shortcut (first time only)
5. ✅ Launch the application in your browser

**First Launch**: 2-4 minutes (one-time setup)  
**Subsequent Launches**: 5-10 seconds

---

## 📋 Prerequisites

### Required
- **Python 3.11 or 3.12** installed
  - Download from: https://www.python.org/downloads/
  - ⚠️ **IMPORTANT**: Check "Add Python to PATH" during installation

### Optional (for first setup only)
- **Internet connection** (to download Python packages)
- After first setup, works 100% offline

---

## 🖥️ Step-by-Step (New Laptop)

### 1. Install Python

**Download Python:**
- Go to https://www.python.org/downloads/
- Download Python 3.11 or 3.12 (Windows installer)

**During Installation:**
- ✅ **Check "Add Python to PATH"** (very important!)
- Click "Install Now"
- Wait for installation to complete

### 2. Get the Application

**Option A: Download ZIP**
1. Download repository as ZIP
2. Extract to any folder (e.g., `C:\WildlifeMonitor\`)

**Option B: Git Clone**
```bash
git clone https://github.com/USERNAME/wildlife-detection-system.git
```

### 3. Run the Application

1. Navigate to the extracted/cloned folder
2. Double-click **`Run_Wildlife_Monitor.bat`**
3. Wait for first-time setup (2-4 minutes)
4. Browser opens automatically at http://localhost:8501

**Desktop Shortcut**: Created automatically on first run!

---

## 🎯 Daily Use

After first-time setup:

1. Double-click **Desktop shortcut** ("Wildlife Monitor")
   
   OR
   
   Double-click **`Run_Wildlife_Monitor.bat`** in the application folder

2. Wait 5-10 seconds

3. Browser opens to http://localhost:8501

4. Start detecting wildlife!

---

## 🛑 Stopping the Application

### Method 1: Close the terminal window
- Click the **X** on the black terminal window
- Confirm "Terminate batch job? (Y/N)" with **Y**

### Method 2: Press Ctrl+C
- In the terminal window, press **Ctrl+C**
- Confirm with **Y** if prompted

### Method 3: Close browser
- Just close the browser tab
- Terminal window remains open (stops accepting requests)

---

## 🔧 Troubleshooting

### "Python is not installed or not added to PATH"

**Problem**: Python not found

**Solution**:
1. Reinstall Python from python.org
2. During installation, **check "Add Python to PATH"**
3. Restart computer
4. Run `Run_Wildlife_Monitor.bat` again

### "Failed to install dependencies"

**Problem**: Internet connection issue or pip failure

**Solution**:
1. Check internet connection
2. Open Command Prompt and run:
   ```batch
   cd C:\path\to\wildlife-detection
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. If still fails, delete `venv` folder and run script again

### "AI models not found"

**Problem**: Models directory missing or incomplete

**Solution**:
1. Verify `models\` folder exists
2. Check these files exist:
   - `models\MDV6-yolov10-c\1\model.onnx`
   - `models\MDV6-yolov10-e\1\model.onnx`
   - `models\terai-nepal\1\model.onnx`
3. If missing, re-download repository

### Browser doesn't open automatically

**Problem**: Browser not launching

**Solution**:
1. Terminal shows "You can now view your Streamlit app"
2. Manually open browser
3. Go to: http://localhost:8501

### Port 8501 already in use

**Problem**: Another application using port 8501

**Solution**:
1. Close other Streamlit apps
2. OR kill process:
   ```batch
   netstat -ano | findstr :8501
   taskkill /PID <PID_NUMBER> /F
   ```
3. Run script again

---

## 📱 Usage Tips

### For Best Performance

**Video Analysis**:
- Use "Fast (Compact)" model for real-time video
- Use "Accurate (Enhanced)" for frame-by-frame analysis
- Reduce video resolution if slow

**Screen Overlay**:
- Use "Full Screen (Primary Monitor)" for browser videos
- For best results, play video in fullscreen first (F11)
- Then Alt+Tab to this app and start detection

### Detection Settings

**Sensitivity**:
- **Low (0.15)**: Catches everything, more false positives
- **Medium (0.25)**: Balanced (default)
- **High (0.40)**: Only very confident detections

**Image Enhancement**:
- ✅ Enable for distant/small animals
- ❌ Disable for close-up/clear images (faster)

---

## 📂 File Locations

After running the script:

```
wildlife-detection-system/
├── Run_Wildlife_Monitor.bat    ← Double-click this!
├── venv/                        ← Created on first run
├── exports/                     ← Created on first run
├── sightings.db                 ← Created when you detect animals
├── models/                      ← AI models (included)
└── app.py                       ← Main application
```

**Desktop Shortcut**: `C:\Users\YourName\Desktop\Wildlife Monitor.lnk`

---

## 🌐 Offline Operation

After first-time setup (which requires internet for pip install):

✅ **100% Offline** - No internet needed
✅ **All models included** - No downloads
✅ **Local database** - SQLite (sightings.db)
✅ **No cloud services** - Everything runs locally

**Perfect for remote forest stations!**

---

## 📞 Need Help?

1. Check **TROUBLESHOOTING.md** for detailed solutions
2. Check **SYSTEM_REQUIREMENTS.md** for hardware requirements
3. Check **DEPLOYMENT.md** for advanced setup options

---

## 🎓 First-Time Walkthrough

### Complete New Laptop Setup (5 minutes)

**Minute 0-2**: Install Python
1. Download Python 3.11 installer
2. Run installer, check "Add Python to PATH"
3. Wait for installation

**Minute 2-3**: Get Application
1. Download ZIP from GitHub
2. Extract to `C:\WildlifeMonitor\`

**Minute 3-7**: First Run
1. Double-click `Run_Wildlife_Monitor.bat`
2. Wait for setup (downloads ~150 MB of packages)
3. Desktop shortcut created automatically

**Minute 7**: Start Using!
1. Browser opens to http://localhost:8501
2. Upload an image or video
3. Click "Detect Wildlife"
4. View results!

**Future Use**: Just click desktop shortcut (10 seconds to launch)

---

## ✅ Success Indicators

You'll know it's working when you see:

1. ✅ Terminal shows green "[4/4] All systems ready!"
2. ✅ Browser opens automatically
3. ✅ App shows "SYSTEM ACTIVE" badge (green)
4. ✅ All three tabs visible: Image Analysis, Video Analysis, Screen Overlay
5. ✅ You can upload an image and see detection results

**Enjoy detecting wildlife! 🐯🌲**
