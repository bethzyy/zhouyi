@echo off
echo ========================================
echo    Testing Bazi App
echo ========================================
echo.

echo [1/2] Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found
    pause
    exit /b 1
)
echo [OK] Python installed
echo.

echo [2/2] Checking API Key...
if not defined ZHIPU_API_KEY (
    echo [ERROR] ZHIPU_API_KEY not set
    echo.
    echo Run: set ZHIPU_API_KEY=your-key
    echo.
    pause
    exit /b 1
)
echo [OK] API Key set
echo.

echo Running tests...
echo.
python test_full.py
echo.
pause
