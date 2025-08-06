@echo off
echo ========================================
echo Rantilini Portfolio Website Setup
echo ========================================

echo.
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.11+ from https://python.org
    pause
    exit /b 1
)
echo Python detected!

echo.
echo Installing Python dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed!

echo.
echo Creating placeholder images...
python create_placeholder_images.py
if errorlevel 1 (
    echo WARNING: Failed to create placeholder images
    echo You may need to install Pillow: pip install Pillow
)

echo.
echo Running data integrity tests...
python test_portfolio.py
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the server:
echo   python app.py
echo.
echo Then visit: http://localhost:8080
echo.
echo Test NDA codes: DEMO2024, TEST1234
echo ========================================
pause
