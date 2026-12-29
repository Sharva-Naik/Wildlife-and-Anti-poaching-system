# Troubleshooting Guide
## Wildlife Detection & Anti-Poaching System

---

## 🔧 Installation Issues

### Error: "python is not recognized as an internal or external command"

**Problem**: Python is not installed or not in PATH

**Solution**:
1. Download Python from https://www.python.org/downloads/
2. During installation, CHECK "Add Python to PATH"
3. Restart PowerShell
4. Verify: `python --version`

---

### Error: "cannot be loaded because running scripts is disabled"

**Problem**: PowerShell execution policy blocks scripts

**Solution**:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then run setup again.

---

### Error: "No module named 'torch'"

**Problem**: PyTorch not installed correctly

**Solution**:
```powershell
.\venv\Scripts\Activate
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

---

### Error: "No module named 'PytorchWildlife'"

**Problem**: PytorchWildlife package not installed

**Solution**:
```powershell
.\venv\Scripts\Activate
pip install PytorchWildlife
```

---

## 🎥 Camera Issues

### USB Webcam Not Detected

**Symptoms**: Black screen or error "Failed to open camera"

**Solutions**:
1. **Check physical connection**
   - Unplug and replug USB cable
   - Try different USB port (preferably USB 3.0)
   - Ensure camera LED is on

2. **Check if camera is in use**
   - Close Skype, Teams, Zoom, or other video apps
   - Only one app can use camera at a time

3. **Test camera in another app**
   - Open Windows Camera app
   - If it works there, try app again

4. **Update camera drivers**
   - Open Device Manager
   - Find camera under "Cameras" or "Imaging devices"
   - Right-click → Update driver

5. **Try different camera index**
   - Some systems have multiple cameras (0, 1, 2)
   - Modify code or try external camera

---

### IP Camera (RTSP) Connection Failed

**Symptoms**: "Failed to open camera" with RTSP URL

**Solutions**:
1. **Verify camera is reachable**
   ```powershell
   ping 192.168.1.100
   ```
   Should get replies. If not, check network.

2. **Test RTSP URL in VLC Media Player**
   - Open VLC → Media → Open Network Stream
   - Paste RTSP URL
   - If VLC can't play it, URL is wrong

3. **Common RTSP URL formats**
   
   **Hikvision**:
   ```
   rtsp://admin:password@192.168.1.64:554/Streaming/Channels/101
   ```
   
   **Dahua**:
   ```
   rtsp://admin:password@192.168.1.108:554/cam/realmonitor?channel=1&subtype=0
   ```
   
   **Generic**:
   ```
   rtsp://username:password@IP:PORT/stream
   ```

4. **Check camera settings**
   - Log into camera web interface
   - Enable RTSP streaming
   - Note correct port (usually 554)
   - Verify username/password

5. **Firewall issues**
   - Temporarily disable Windows Firewall to test
   - If that works, add exception for port 554

---

## 🐌 Performance Issues

### Application is Very Slow

**Solutions**:

1. **Increase frame skip for videos**
   - Set frame skip to 10 or higher
   - Processes fewer frames = faster

2. **Reduce image resolution**
   - Resize images before uploading
   - Recommended: 1920x1080 or lower

3. **Close other applications**
   - Free up RAM and CPU
   - Close browser tabs, heavy apps

4. **Check CPU usage**
   - Open Task Manager
   - If CPU at 100%, wait for processing to finish
   - MegaDetector is CPU-intensive

5. **Use GPU if available** (Advanced)
   - If you have NVIDIA GPU:
   ```powershell
   pip uninstall torch torchvision
   pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
   ```

---

### Video Processing Takes Forever

**Problem**: Large videos (>500MB) processing slowly

**Solutions**:
1. **Increase frame skip to 15-30**
2. **Split long videos into shorter clips**
3. **Compress video before uploading**
   - Use HandBrake or similar tool
   - Lower resolution to 720p
4. **Process overnight for very large videos**

---

## 📊 Database Issues

### Error: "database is locked"

**Problem**: Multiple instances trying to write to database

**Solutions**:
1. Close all browser tabs with the app
2. Stop all Streamlit processes:
   ```powershell
   taskkill /F /IM streamlit.exe
   ```
3. Restart the app
4. Use only ONE browser tab

---

### Cannot Export CSV

**Problem**: Export button doesn't work or file is empty

**Solutions**:
1. **Verify detections were logged**
   - Check sidebar statistics
   - Should show total detections > 0

2. **Check database file**
   ```powershell
   Get-Item sightings.db
   ```
   Should exist in app folder

3. **Clear browser cache**
   - Press Ctrl+Shift+Delete
   - Clear cached files

4. **Restart application**

---

## 🤖 Model Issues

### Error: "Failed to load MegaDetector"

**Problem**: Model download failed or corrupted

**Solutions**:
1. **Check internet connection** (first run only)
2. **Clear model cache**:
   ```powershell
   Remove-Item -Recurse -Force $env:USERPROFILE\.cache\torch
   ```
3. **Reinstall PytorchWildlife**:
   ```powershell
   pip uninstall PytorchWildlife
   pip install PytorchWildlife
   ```
4. **Restart application**

---

### Models Download Every Time

**Problem**: Models not being cached

**Solutions**:
1. **Don't interrupt first download**
   - Let it complete fully
   - May take 5-10 minutes

2. **Check disk space**
   - Need at least 2GB free
   - Models cache in `C:\Users\<username>\.cache`

3. **Verify cache directory exists**:
   ```powershell
   Test-Path $env:USERPROFILE\.cache\torch
   ```

---

## 🖼️ Image/Video Issues

### Images Don't Display

**Problem**: Uploaded images show as blank or error

**Solutions**:
1. **Verify file format**
   - Only JPG, JPEG, PNG supported
   - Convert other formats first

2. **Check file size**
   - Very large images (>20MB) may fail
   - Resize to reasonable size

3. **Check file corruption**
   - Try opening in Windows Photo Viewer
   - If it won't open there, file is corrupted

---

### Video Format Not Supported

**Problem**: "Cannot open video file" error

**Solutions**:
1. **Convert to MP4**
   - Use VLC or HandBrake
   - Choose H.264 codec

2. **Supported formats**:
   - MP4 (best)
   - AVI
   - MOV (may have issues)

3. **Check video codecs**:
   - Install K-Lite Codec Pack if needed

---

## 🌐 Streamlit-Specific Issues

### "Streamlit is not recognized"

**Problem**: Streamlit not in PATH or venv not activated

**Solution**:
```powershell
.\venv\Scripts\Activate
streamlit run app.py
```

---

### Browser Doesn't Open Automatically

**Problem**: App starts but no browser window

**Solution**:
- Manually open browser
- Go to: `http://localhost:8501`

---

### "Address already in use" Error

**Problem**: Port 8501 is busy

**Solutions**:
1. **Kill existing Streamlit**:
   ```powershell
   taskkill /F /IM streamlit.exe
   ```

2. **Use different port**:
   ```powershell
   streamlit run app.py --server.port 8502
   ```
   Then go to `http://localhost:8502`

---

## 🔴 Application Crashes

### App Freezes or Hangs

**Solutions**:
1. **Force close**:
   ```powershell
   taskkill /F /IM streamlit.exe
   taskkill /F /IM python.exe
   ```

2. **Clear Streamlit cache**:
   - In app, press `C` key
   - Select "Clear cache"

3. **Restart from scratch**:
   ```powershell
   .\run.ps1
   ```

---

### Out of Memory Errors

**Problem**: "MemoryError" or system becomes unresponsive

**Solutions**:
1. **Process smaller batches**
   - Upload fewer images at once
   - Use shorter videos

2. **Close other applications**
   - Free up RAM

3. **Increase virtual memory** (Windows):
   - System Properties → Advanced → Performance Settings
   - Virtual Memory → Increase size

4. **Upgrade RAM** (hardware solution)
   - Recommended: 16GB for smooth operation

---

## 📱 Display Issues

### Bounding Boxes Not Showing

**Problem**: Images display but no detection boxes

**Solutions**:
1. **Check confidence threshold**
   - Default is 0.5 (50%)
   - Lower confidence detections are filtered out

2. **Verify detection ran**
   - Look for "Processing..." message
   - Check detection table below image

3. **Animal in image?**
   - MegaDetector trained on wildlife
   - Won't detect insects, plants, etc.

---

### UI Looks Broken

**Problem**: Buttons, text overlapping or misaligned

**Solutions**:
1. **Clear browser cache**
   - Ctrl+Shift+Delete

2. **Try different browser**
   - Chrome (recommended)
   - Edge
   - Firefox

3. **Zoom level**
   - Reset browser zoom to 100%
   - Ctrl+0

4. **Update browser**
   - Ensure latest version

---

## 🆘 Still Having Issues?

### Collect Debug Information

1. **Check Python version**:
   ```powershell
   python --version
   ```

2. **Check installed packages**:
   ```powershell
   pip list
   ```

3. **Check Streamlit version**:
   ```powershell
   streamlit --version
   ```

4. **Run with verbose logging**:
   ```powershell
   streamlit run app.py --logger.level=debug
   ```

5. **Check error logs**:
   - Look at PowerShell console
   - Copy full error message

---

### Reset Everything (Nuclear Option)

If nothing works, start fresh:

```powershell
# Delete virtual environment
Remove-Item -Recurse -Force venv

# Delete database
Remove-Item sightings.db

# Delete model cache
Remove-Item -Recurse -Force $env:USERPROFILE\.cache\torch

# Run setup again
.\setup.ps1

# Launch app
.\run.ps1
```

---

## 📞 Contact Support

If issues persist:
1. Document the exact error message
2. Note what you were trying to do
3. Provide system information (Windows version, Python version)
4. Contact IT support with details

---

## ✅ Common Fixes Checklist

Before asking for help, try these:

- [ ] Virtual environment activated?
- [ ] All packages installed? (`pip list`)
- [ ] Internet connected? (first run only)
- [ ] Enough disk space? (2GB+ free)
- [ ] Enough RAM? (8GB minimum)
- [ ] Other apps using camera closed?
- [ ] Firewall blocking? (for IP cameras)
- [ ] File formats correct? (JPG, PNG, MP4)
- [ ] Browser cache cleared?
- [ ] Application restarted?
- [ ] Computer restarted?

---

**Last Updated**: December 2026
