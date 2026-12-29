# Wildlife Detection System - Quick Launch Script

Write-Host "===============================================" -ForegroundColor Cyan
Write-Host "Wildlife Detection System" -ForegroundColor Cyan
Write-Host "Launching..." -ForegroundColor Cyan
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host ""

# Check if virtual environment exists
if (-not (Test-Path "venv")) {
    Write-Host "✗ Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please run setup.ps1 first" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Press any key to exit..." -ForegroundColor Gray
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    exit 1
}

# Activate virtual environment
& ".\venv\Scripts\Activate.ps1"

# Launch Streamlit app
Write-Host "Starting application..." -ForegroundColor Yellow
Write-Host "Browser will open automatically at http://localhost:8501" -ForegroundColor Green
Write-Host ""
Write-Host "Press CTRL+C to stop the application" -ForegroundColor Yellow
Write-Host ""

streamlit run app.py
