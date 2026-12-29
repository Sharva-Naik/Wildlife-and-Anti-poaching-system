# Deployment Guide

This guide covers how to deploy the Wildlife Detection System to GitHub and to offline environments.

## 🚀 Deploying to GitHub

### Prerequisites

1. **Git LFS Installed**
   - Download from: https://git-lfs.github.com/
   - Required for large model files (113 MB, 201 MB)

2. **GitHub Account**
   - Free account supports Git LFS
   - LFS bandwidth: 1 GB/month (free tier)
   - LFS storage: 1 GB (free tier)

### Step 1: Verify Git LFS Setup

```powershell
# Check Git LFS is initialized
git lfs version
# Should show: git-lfs/X.X.X

# Verify .gitattributes exists
cat .gitattributes
# Should show: *.onnx filter=lfs diff=lfs merge=lfs -text
```

### Step 2: Initial Commit

```powershell
# Add all files (Git LFS will handle *.onnx automatically)
git add .

# Verify LFS is tracking the large files
git lfs ls-files
# Should show 3 model.onnx files

# Commit
git commit -m "Initial commit: Wildlife detection system with AI models"
```

### Step 3: Create GitHub Repository

**Option A: GitHub Web UI**
1. Go to https://github.com/new
2. Repository name: `wildlife-detection-system`
3. Description: "Offline wildlife detection for forest rangers using MegaDetectorV6"
4. **Keep it Public** (or Private if preferred)
5. **Do NOT initialize** with README (we have one)
6. Click "Create repository"

**Option B: GitHub CLI**
```powershell
gh repo create wildlife-detection-system --public --source=. --remote=origin
```

### Step 4: Push to GitHub

```powershell
# Add remote (replace USERNAME with your GitHub username)
git remote add origin https://github.com/USERNAME/wildlife-detection-system.git

# Push (this will take a few minutes due to LFS uploads)
git push -u origin main
```

**Expected Output:**
```
Uploading LFS objects: 100% (3/3), 323 MB | 5 MB/s
Enumerating objects: 45, done.
Counting objects: 100% (45/45), done.
Writing objects: 100% (45/45), 15.23 KiB | 1.52 MiB/s, done.
Total 45 (delta 8), reused 0 (delta 0)
To https://github.com/USERNAME/wildlife-detection-system.git
 * [new branch]      main -> main
```

### Step 5: Verify Upload

Visit your repository: `https://github.com/USERNAME/wildlife-detection-system`

✅ Check:
- README.md displays properly
- `models/` directory exists
- `.onnx` files show LFS badge (not raw file content)
- Repository size ~330 MB

---

## 📦 LFS File Sizes

Git LFS will store these large files:

| File | Size | Tracked by LFS |
|------|------|----------------|
| `models/MDV6-yolov10-c/1/model.onnx` | 8.91 MB | ✅ Yes |
| `models/MDV6-yolov10-e/1/model.onnx` | 113 MB | ✅ Yes (>100MB) |
| `models/terai-nepal/1/model.onnx` | 201.8 MB | ✅ Yes (>100MB) |

**Total LFS**: ~324 MB

---

## 🔄 Cloning the Repository

### For End Users (Rangers/Conservationists)

```powershell
# Clone repository (Git LFS will auto-download models)
git clone https://github.com/USERNAME/wildlife-detection-system.git
cd wildlife-detection-system

# Run setup
.\setup.ps1

# Start application
.\run.ps1
```

**Note**: Git LFS must be installed on the user's machine for automatic model download.

### Without Git LFS (Alternative)

If Git LFS is not installed, models won't download automatically. Users can:

1. **Download models manually** from GitHub Releases:
   - Create a release with model files as assets
   - Users download and extract to `./models/`

2. **Use GitHub's download button** (Download ZIP):
   - LFS files appear as text pointers in ZIP
   - Not recommended for end users

---

## 💾 Offline Deployment (No Internet)

For remote forest stations without internet:

### Option 1: Pre-configured USB Drive

**On internet-connected machine:**
```powershell
# Clone with LFS
git clone https://github.com/USERNAME/wildlife-detection-system.git
cd wildlife-detection-system

# Run setup (downloads Python packages)
.\setup.ps1

# Copy entire directory to USB drive
# Size: ~500 MB (includes venv/)
```

**On offline machine:**
```powershell
# Copy from USB to local drive
# No setup needed - just run
.\run.ps1
```

### Option 2: Compressed Archive

**Create offline package:**
```powershell
# After running setup.ps1
Compress-Archive -Path . -DestinationPath wildlife-detection-offline.zip

# Transfer wildlife-detection-offline.zip to offline machine
# Extract and run
.\run.ps1
```

**Size**: ~180 MB compressed (500 MB uncompressed with venv)

---

## 🔧 Troubleshooting

### Git LFS Not Tracking Models

**Symptoms**: Large files fail to push, or show as text pointers

**Solution**:
```powershell
# Check LFS status
git lfs ls-files
# Should list 3 *.onnx files

# If empty, re-track
git lfs track "*.onnx"
git add .gitattributes
git add models/**/*.onnx --force
git commit --amend --no-edit
```

### Push Rejected (File Too Large)

**Error**: `remote: error: File models/MDV6-yolov10-e/1/model.onnx is 118.48 MB; this exceeds GitHub's file size limit of 100.00 MB`

**Solution**: Git LFS not properly configured
```powershell
# Verify .gitattributes exists
cat .gitattributes

# Should contain: *.onnx filter=lfs diff=lfs merge=lfs -text

# If missing, create it
git lfs track "*.onnx"
git add .gitattributes

# Migrate existing large files to LFS
git lfs migrate import --include="*.onnx" --everything

# Force push
git push -f origin main
```

### LFS Bandwidth Exceeded

**Error**: `batch response: This repository is over its data quota`

**Solutions**:
1. **Wait until next month** (1 GB bandwidth resets monthly)
2. **Upgrade to GitHub Pro** (5 GB/month)
3. **Use Git LFS bandwidth packs** (50 GB for $5)
4. **Alternative**: Host models elsewhere, download via script

### Clone Without LFS Models

If users clone without Git LFS installed:
```powershell
# Models will be missing, but can be downloaded manually
# Option 1: Install Git LFS and pull
git lfs install
git lfs pull

# Option 2: Download from Releases page manually
```

---

## 📊 Repository Statistics

After successful upload:

```
Repository Size: ~330 MB
├── Code & Docs: ~5 MB (Git)
├── Models: ~324 MB (Git LFS)
│   ├── MDV6-yolov10-c: 8.91 MB
│   ├── MDV6-yolov10-e: 113 MB (LFS)
│   └── terai-nepal: 201.8 MB (LFS)
└── Assets: <1 MB (Git)
```

**Clone Statistics:**
- Initial clone: ~5 MB (without LFS objects)
- With LFS objects: ~330 MB
- Clone time: 1-5 minutes (depends on connection)

---

## 🎯 Deployment Checklist

Before pushing:
- [x] Git LFS installed
- [x] .gitattributes configured for *.onnx
- [x] Test database deleted (sightings.db)
- [x] __pycache__ removed
- [x] Redundant .md files deleted
- [x] venv/ in .gitignore
- [x] All models present in ./models/
- [x] setup.ps1 tested

After pushing:
- [ ] Repository clones successfully
- [ ] LFS models download automatically
- [ ] setup.ps1 completes without errors
- [ ] Application starts at localhost:8501
- [ ] Detection works with test image/video

---

## 📝 Release Strategy (Recommended)

For easier distribution to non-technical users:

### Create GitHub Release

1. **Tag version**: `v1.0.0`
2. **Title**: "Wildlife Detection System v1.0 - Bhopal Forest Department"
3. **Description**: 
   ```
   Complete offline wildlife detection system for forest rangers.
   
   Includes:
   - MegaDetectorV6 models (compact + enhanced)
   - SpeciesNet classifier (Terai-Nepal)
   - Full documentation
   - Windows setup scripts
   
   Download and run setup.ps1 to get started.
   ```
4. **Attach binaries** (optional):
   - `wildlife-detection-portable.zip` - Ready-to-run package

This provides users a simple "Download ZIP" option without needing Git knowledge.

---

## 🌐 Alternative Hosting (If LFS Limits Hit)

If GitHub LFS limits are a concern:

### Option 1: Hugging Face Hub
```bash
# Hugging Face has generous free tier for ML models
huggingface-cli upload
```

### Option 2: GitLab
- Free tier: 10 GB LFS storage
- Better for large repositories

### Option 3: Self-Hosted Git
- Gitea, GitLab CE
- No LFS limits

### Option 4: Model Registry
- Host models on Zenodo, AWS S3, or Dropbox
- Update setup.ps1 to download from alternative source

---

## 🔐 Security Considerations

### Public Repository
✅ Safe to publish:
- Code is open source
- Models are public (Microsoft, Conservation AI)
- No credentials or sensitive data

⚠️ Consider:
- Test database removed (contains sample detection logs)
- No location data included
- Generic configuration only

### Private Repository
If deploying for sensitive conservation areas:
- Use private GitHub repository
- Limit access to authorized personnel
- Add authentication to application if needed
- Review detection logs before sharing

---

## 📞 Support

For deployment issues:
- Check TROUBLESHOOTING.md
- Review GitHub Issues
- Contact: [Your contact/organization]

For Git LFS help:
- Official docs: https://git-lfs.github.com/
- GitHub LFS guide: https://docs.github.com/en/repositories/working-with-files/managing-large-files
