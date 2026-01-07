@echo off
echo ========================================
echo    Installing Dependencies
echo ========================================
echo.

echo [1/2] Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found
    echo Please install Python 3.8+ first
    pause
    exit /b 1
)
python --version
echo.

echo [2/2] Installing Python packages...
echo.
pip install Flask==3.0.0
pip install flask-cors==4.0.0
pip install anthropic==0.40.0
pip install lunar-python==1.2.0
echo.

if errorlevel 1 (
    echo [ERROR] Installation failed
    echo.
    echo Try using China mirror:
    echo   pip install Flask flask-cors anthropic lunar-python -i https://pypi.tuna.tsinghua.edu.cn/simple
    pause
    exit /b 1
)

echo ========================================
echo [SUCCESS] All dependencies installed!
echo ========================================
echo.
echo Next steps:
echo 1. Set API Key: set ZHIPU_API_KEY=your-key
echo 2. Run app: START.BAT
echo.
pause
