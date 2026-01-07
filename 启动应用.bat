@echo off
chcp 65001 >nul
echo ========================================
echo    八字算命Web应用 - 启动脚本
echo ========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo [1/4] 检查环境变量...
if not defined ZHIPU_API_KEY (
    echo [警告] 环境变量 ZHIPU_API_KEY 未设置
    echo.
    echo 请先设置API Key:
    echo   set ZHIPU_API_KEY=your-api-key
    echo.
    pause
    exit /b 1
)

echo [OK] ZHIPU_API_KEY 已设置
echo.

echo [2/4] 安装Python依赖...
pip install -r requirements.txt
if errorlevel 1 (
    echo [错误] 依赖安装失败
    pause
    exit /b 1
)
echo.

echo [3/4] 创建日志目录...
if not exist logs mkdir logs
echo.

echo [4/4] 启动Flask应用...
echo.
echo ========================================
echo 应用已启动!
echo 请在浏览器中访问: http://localhost:5000
echo 按 Ctrl+C 停止应用
echo ========================================
echo.

python app.py
