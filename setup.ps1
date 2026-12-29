# Wildlife Detection System - Setup Script
# Sets up Python environment and verifies local models

Write-Host "=====================================" -ForegroundColor Green
Write-Host " Wildlife Detection System - Setup  " -ForegroundColor Green
Write-Host "=====================================" -ForegroundColor Green
Write-Host ""

# Check Python version
Write-Host "[1/4] Checking Python installation..." -ForegroundColor Cyan
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Python not found!" -ForegroundColor Red
    Write-Host "Please install Python 3.11 or 3.12 from python.org" -ForegroundColor Yellow
    exit 1
}

Write-Host "Found: $pythonVersion" -ForegroundColor Green

# Verify Python version is 3.11 or 3.12
if ($pythonVersion -notmatch "Python 3\.(11|12)") {
    Write-Host "WARNING: Python 3.11 or 3.12 is recommended" -ForegroundColor Yellow
    Write-Host "Current version: $pythonVersion" -ForegroundColor Yellow
    $continue = Read-Host "Continue anyway? (y/N)"
    if ($continue -ne "y") {
        exit 1
    }
}

# Create virtual environment
Write-Host ""
Write-Host "[2/4] Creating Python virtual environment..." -ForegroundColor Cyan
if (Test-Path "venv") {
    Write-Host "Virtual environment already exists, skipping..." -ForegroundColor Yellow
} else {
    python -m venv venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to create virtual environment" -ForegroundColor Red
        exit 1
    }
    Write-Host "Virtual environment created successfully" -ForegroundColor Green
}

# Activate and install dependencies
Write-Host ""
Write-Host "[3/4] Installing Python dependencies..." -ForegroundColor Cyan
Write-Host "(This may take a few minutes on first run)" -ForegroundColor Yellow
.\venv\Scripts\Activate.ps1
pip install --upgrade pip --quiet
pip install -r requirements.txt --quiet
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Failed to install dependencies" -ForegroundColor Red
    deactivate
    exit 1
}
Write-Host "Dependencies installed successfully" -ForegroundColor Green

# Verify local models exist
Write-Host ""
Write-Host "[4/4] Verifying AI models..." -ForegroundColor Cyan

$modelsDir = ".\models"
$requiredModels = @("MDV6-yolov10-c", "MDV6-yolov10-e", "terai-nepal")
$allModelsPresent = $true

foreach ($model in $requiredModels) {
    $modelPath = Join-Path $modelsDir $model
    if (Test-Path $modelPath) {
        $modelSize = (Get-ChildItem $modelPath -Recurse -File | Measure-Object -Property Length -Sum).Sum / 1MB
        Write-Host "  ✓ $model found ($('{0:N2}' -f $modelSize) MB)" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $model NOT FOUND" -ForegroundColor Red
        $allModelsPresent = $false
    }
}

if (-not $allModelsPresent) {
    Write-Host ""
    Write-Host "ERROR: Some models are missing from ./models/ directory" -ForegroundColor Red
    Write-Host "Please ensure all models are present before running the application" -ForegroundColor Yellow
    deactivate
    exit 1
}

# Success
Write-Host ""
Write-Host "=====================================" -ForegroundColor Green
Write-Host "     Setup completed successfully!   " -ForegroundColor Green
Write-Host "=====================================" -ForegroundColor Green
Write-Host ""
Write-Host "To start the application, run:" -ForegroundColor Cyan
Write-Host "  .\run.ps1" -ForegroundColor Yellow
Write-Host ""
Write-Host "The application will run at: http://localhost:8501" -ForegroundColor Cyan
Write-Host ""
Write-Host "NOTE: All models are local - no internet required!" -ForegroundColor Green
Write-Host ""

deactivate
