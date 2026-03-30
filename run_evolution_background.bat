@echo off
chcp 65001 >nul
echo ========================================
echo 电商 AI 实训平台 - 不眠不休进化系统
echo ========================================
echo.

REM 检查 Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到 Python，请先安装 Python 3.8+
    pause
    exit /b 1
)

REM 创建必要的目录
if not exist "F:\aa\stigmergy-eb-edu\.evolution" mkdir "F:\aa\stigmergy-eb-edu\.evolution"
if not exist "F:\aa\stigmergy-eb-edu\.evolution\reflections" mkdir "F:\aa\stigmergy-eb-edu\.evolution\reflections"

echo [启动] 进化引擎已启动
echo [模式] 不眠不休持续工作
echo [间隔] 每 5 分钟健康检查
echo.
echo 按 Ctrl+C 停止
echo.
echo 日志文件：F:\aa\stigmergy-eb-edu\.evolution\worker.log
echo.

REM 持续运行定时检查
:loop
python "F:\aa\stigmergy-eb-edu\scripts\evolution\background_worker.py"
if errorlevel 1 (
    echo [错误] 工作进程异常退出，5 秒后重启...
    timeout /t 5 /nobreak >nul
)
goto loop
