@echo off
echo ========================================
echo    Bazi Fortune Telling App
echo ========================================
echo.

echo [1/3] Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found
    pause
    exit /b 1
)
echo [OK] Python is installed
echo.

echo [2/3] Checking API Key...
if not defined ZHIPU_API_KEY (
    echo [ERROR] ZHIPU_API_KEY not set
    echo.
    echo Please set API Key first:
    echo   set ZHIPU_API_KEY=your-api-key
    echo.
    pause
    exit /b 1
)
echo [OK] ZHIPU_API_KEY is set
echo.

echo [3/3] Starting Flask App...
echo.
echo ========================================
echo App is running!
echo Open browser: http://localhost:5000
echo Press Ctrl+C to stop
echo ========================================
echo.

python app.py
pause
