@echo off
title Wildlife Detection & Anti-Poaching Monitor
color 0A

:: Automatically switch to the folder where this script is located
cd /d "%~dp0"

echo ============================================================
echo   WILDLIFE DETECTION ^& ANTI-POACHING SURVEILLANCE SYSTEM
echo ============================================================
echo.

:: 1. Check if Python is installed and accessible
python --version >nul 2>&1
if %errorlevel% neq 0 (
    color 0C
    echo [ERROR] Python is not installed or not added to PATH!
    echo Please install Python 3.11 or 3.12 from python.org
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    pause
    exit /b
)

:: 2. Create required directories and default dark theme configuration
echo [1/4] Verifying directory structure and theme configuration...
if not exist ".streamlit" mkdir ".streamlit"
if not exist "exports" mkdir "exports"

if not exist ".streamlit\config.toml" (
    (
        echo [theme]
        echo base = "dark"
        echo primaryColor = "#10B981"
        echo backgroundColor = "#0F172A"
        echo secondaryBackgroundColor = "#1E293B"
        echo textColor = "#F8FAFC"
        echo font = "sans serif"
        echo.
        echo [server]
        echo headless = false
        echo.
        echo [browser]
        echo gatherUsageStats = false
    ) > ".streamlit\config.toml"
)

:: 3. Set environment variable to use local bundled models
set "SPARROW_ENGINE_MODEL_DIR=%~dp0models"
echo [2/4] AI models directory: %SPARROW_ENGINE_MODEL_DIR%

:: Verify models exist
if not exist "models\MDV6-yolov10-c\1\model.onnx" (
    color 0E
    echo [WARNING] AI models not found in models\ directory!
    echo Expected: models\MDV6-yolov10-c\, models\MDV6-yolov10-e\, models\terai-nepal\
    echo.
    echo The application may fail to start. Please ensure models are present.
    echo.
    pause
)

:: 4. First-time virtual environment & package setup (skipped on subsequent runs)
if not exist "venv\Scripts\activate.bat" (
    echo [3/4] First-time setup: Creating virtual environment ^& installing dependencies...
    echo       (This will take 2-4 minutes. Please wait...)
    echo.
    python -m venv venv
    call venv\Scripts\activate.bat
    python -m pip install --upgrade pip --quiet
    pip install -r requirements.txt --quiet

    if %errorlevel% equ 0 (
        echo.
        echo       Dependencies installed successfully!
        
        :: Create a Desktop shortcut automatically on first setup
        echo       Creating desktop shortcut...
        powershell -Command "$WS = New-Object -ComObject WScript.Shell; $SC = $WS.CreateShortcut([Environment]::GetFolderPath('Desktop') + '\Wildlife Monitor.lnk'); $SC.TargetPath = '%~dp0Run_Wildlife_Monitor.bat'; $SC.WorkingDirectory = '%~dp0'; $SC.IconLocation = 'shell32.dll,13'; $SC.Description = 'Wildlife Detection System'; $SC.Save()"
        echo       Desktop shortcut created: "Wildlife Monitor.lnk"
        echo.
    ) else (
        color 0C
        echo [ERROR] Failed to install dependencies!
        echo Please check your internet connection and try again.
        pause
        exit /b
    )
) else (
    echo [3/4] Virtual environment verified.
    call venv\Scripts\activate.bat
)

:: 5. Verify core application files and launch
if not exist "app.py" (
    color 0C
    echo [ERROR] app.py not found in %~dp0!
    echo Please ensure all application files are present.
    pause
    exit /b
)

echo [4/4] All systems ready! Launching application...
echo.
echo ============================================================
echo   Opening browser at http://localhost:8501
echo   Keep this window open while using the application.
echo   Press Ctrl+C to stop the server.
echo ============================================================
echo.

streamlit run app.py

:: If Streamlit exits or crashes
color 0E
echo.
echo ============================================================
echo   Application stopped.
echo   Double-click this file again to restart.
echo ============================================================
pause
