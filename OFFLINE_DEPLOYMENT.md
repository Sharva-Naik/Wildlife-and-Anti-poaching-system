# Offline Deployment Guide

This guide explains how to deploy the Wildlife Detection System in environments with no internet connectivity, such as remote forest ranger stations.

## Overview

The application is designed to work **100% offline** after initial setup. All AI models (324 MB) are included in the repository, so no external downloads are needed during runtime.

## Deployment Strategies

### Strategy 1: Pre-configured USB Drive (Recommended for Field)

Best for distributing to multiple ranger stations with minimal technical setup.

#### Steps:

1. **Prepare on a machine with internet:**
   ```powershell
   # Clone or download the repository
   git clone <repository-url>
   cd animal-detection
   
   # Run setup (downloads Python dependencies)
   .\setup.ps1
   
   # Test that it works
   .\run.ps1
   ```

2. **Package for offline transfer:**
   ```powershell
   # Create a portable package
   # Copy entire directory to USB drive
   # Size: ~500 MB total
   ```

3. **Deploy to offline machine:**
   - Copy folder from USB to target machine
   - Ensure Python 3.11/3.12 is installed on target machine
   - Run `.\run.ps1` (Windows) or `./run.sh` (Linux)
   - Application will start without any downloads

### Strategy 2: Git Clone with Models

For machines that will have one-time internet access for setup.

```bash
# On machine with internet
git clone <repository-url>
cd animal-detection

# Models are already included in repo (./models/)
# Just install Python dependencies
pip install -r requirements.txt

# App is now ready to run offline
```

### Strategy 3: Archive Distribution

For air-gapped or highly secure environments.

1. **Create archive on internet-connected machine:**
   ```powershell
   # After running setup.ps1
   Compress-Archive -Path "animal-detection" -DestinationPath "wildlife-detection-offline.zip"
   ```

2. **Transfer archive:**
   - Copy `wildlife-detection-offline.zip` to USB drive
   - Transfer to target machine
   - Extract archive

3. **Run on target machine:**
   - Requires Python 3.11/3.12 pre-installed
   - No internet needed
   - Run `.\run.ps1`

## What's Included Offline

### ✅ Included in Repository
- **All AI Models** (324 MB):
  - MegaDetectorV6 Compact (9 MB)
  - MegaDetectorV6 Enhanced (113 MB)
  - SpeciesNet Terai-Nepal Classifier (202 MB)
- **Python Application Code** (<5 MB)
- **Background images and assets**
- **Configuration files**
- **Documentation**

### ❌ NOT Included (Must install separately)
- **Python 3.11 or 3.12** runtime
  - Download installer from python.org on internet-connected machine
  - Transfer installer to offline machines
  - Or use portable Python distribution
- **Python packages** (if using portable approach)
  - Can be pre-installed in virtual environment
  - Or use pip download + offline install

## Pre-installing Python Dependencies Offline

If the target machine has Python but no internet:

### Method 1: Include venv in package

```powershell
# On internet-connected machine (Windows)
cd animal-detection
.\setup.ps1  # Creates venv with all packages

# Package entire directory including venv/
Compress-Archive -Path . -DestinationPath wildlife-detection-complete.zip

# On offline machine
# Extract and run directly - venv is included
.\run.ps1
```

### Method 2: Offline pip packages

```bash
# On internet-connected machine
mkdir offline-packages
pip download -r requirements.txt -d offline-packages

# Copy offline-packages/ to target machine
# On offline machine
pip install --no-index --find-links=offline-packages -r requirements.txt
```

## Directory Structure (Self-Contained)

```
animal-detection/
├── models/                          # 324 MB - All AI models (INCLUDED)
│   ├── MDV6-yolov10-c/             # Compact detector
│   ├── MDV6-yolov10-e/             # Enhanced detector
│   └── terai-nepal/                # Species classifier
├── venv/                           # Python packages (after setup.ps1)
├── .streamlit/                     # Streamlit configuration
├── app.py                          # Main application
├── ui_components.py                # UI styling
├── requirements.txt                # Python dependencies list
├── setup.ps1                       # Windows setup script
├── run.ps1                         # Windows run script
├── setup.sh                        # Linux setup script
├── run.sh                          # Linux run script
├── background.jpg                  # UI background image
├── sightings.db                    # SQLite database (created on first run)
└── README.md                       # Main documentation
```

## Verification Checklist

Before deploying to offline environment, verify:

- [ ] All models present in `./models/` directory
- [ ] `requirements.txt` lists all dependencies
- [ ] Python 3.11 or 3.12 is installed on target machine
- [ ] Application starts and loads models successfully
- [ ] Can detect animals in test images/videos
- [ ] Database writes successfully (creates `sightings.db`)
- [ ] Screen overlay captures work (if needed)

## Testing Offline Deployment

To test offline capability before deploying:

```powershell
# Windows: Disable network
Get-NetAdapter | Disable-NetAdapter

# Run application
.\run.ps1

# Should start without errors or network calls

# Re-enable network when done
Get-NetAdapter | Enable-NetAdapter
```

## Portable Python Option

For complete portability without system Python installation:

1. **Download Portable Python:**
   - WinPython (Windows): https://winpython.github.io/
   - Or Python embeddable package: https://www.python.org/downloads/

2. **Extract to `python-portable/` in application directory**

3. **Update run scripts to use portable Python:**
   ```powershell
   # run.ps1
   .\python-portable\python.exe -m streamlit run app.py
   ```

## Common Offline Deployment Scenarios

### Scenario 1: Forest Ranger Station (Windows PC)
- **Hardware**: Basic Windows PC/laptop
- **Solution**: USB drive with pre-configured application + Python installer
- **Setup time**: 10 minutes
- **Internet**: Not needed after setup

### Scenario 2: Multiple Patrol Vehicles (Tablets)
- **Hardware**: Windows tablets with GPS
- **Solution**: Clone pre-configured installation to all devices
- **Setup time**: 5 minutes per device
- **Internet**: Not needed

### Scenario 3: Remote Camera Station (Headless Linux)
- **Hardware**: Raspberry Pi or similar
- **Solution**: SD card image with app pre-installed
- **Setup time**: Flash image, plug and play
- **Internet**: Not needed

## Updating Models Offline

If new models become available:

1. Download new models on internet-connected machine
2. Copy to `./models/` directory
3. Update model references in `app.py` if needed
4. Transfer updated directory to offline machines

## Security Considerations

### For sensitive/protected areas:
- Application makes **zero network calls** after setup
- All data stored locally in SQLite database
- No telemetry or analytics
- No cloud storage
- Review code before deployment if security audit required

## Troubleshooting Offline Deployment

### "Module not found" errors
- Ensure venv is included or dependencies installed offline
- Check Python version matches (3.11 or 3.12)

### "Model not found" errors
- Verify `./models/` directory contains all three model folders
- Check `SPARROW_ENGINE_MODEL_DIR` environment variable is set

### Database permission errors
- Ensure write permissions in application directory
- Check disk space for SQLite database growth

### Port 8501 already in use
- Change port in `.streamlit/config.toml`
- Or kill existing Streamlit process

## Support and Contact

For deployment assistance in remote areas, refer to:
- `README.md` - Main documentation
- `TROUBLESHOOTING.md` - Common issues and solutions
- `SYSTEM_REQUIREMENTS.md` - Hardware and software requirements
