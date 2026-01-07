@echo off
echo ========================================
echo    Installing Dependencies
echo ========================================
echo.

echo [1/2] Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found
    echo Please install Python 3.8+
    pause
    exit /b 1
)
python --version
echo.

echo [2/2] Installing packages...
echo.
pip install Flask==3.0.0
pip install flask-cors==4.0.0
pip install anthropic==0.40.0
pip install lunar-python==1.2.0
echo.

if errorlevel 1 (
    echo [ERROR] Install failed
    echo.
    echo Try mirror:
    echo pip install Flask flask-cors anthropic lunar-python -i https://pypi.tuna.tsinghua.edu.cn/simple
    pause
    exit /b 1
)

echo ========================================
echo [SUCCESS] Installed!
echo ========================================
echo.
echo Next:
echo 1. set ZHIPU_API_KEY=your-key
echo 2. run.bat
echo.
pause
