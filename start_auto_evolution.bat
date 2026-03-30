@echo off
chcp 65001 >nul
echo ========================================
echo 电商 AI 实训平台 - 自主进化系统
echo 全自动持续进化引擎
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

echo [信息] 进化引擎已启动
echo [模式] 全自动持续进化
echo [组件] 
echo   - 后台工作进程 (background_worker.py)
echo   - 任务执行器 (auto_task_executor.py)
echo   - Qwen Hook (qwen_hook.py)
echo.
echo [间隔] 每 5 分钟健康检查 + 任务执行
echo.
echo 按 Ctrl+C 停止
echo.
echo 日志文件：F:\aa\stigmergy-eb-edu\.evolution\auto_evolution.log
echo.

REM 启动日志记录
set LOG_FILE=F:\aa\stigmergy-eb-edu\.evolution\auto_evolution.log

echo [%DATE% %TIME%] 自主进化系统启动 >> %LOG_FILE%

:loop
echo [%DATE% %TIME%] 执行健康检查和任务处理 >> %LOG_FILE%

REM 运行后台工作进程（健康检查）
python "F:\aa\stigmergy-eb-edu\scripts\evolution\background_worker.py" >> %LOG_FILE% 2>&1

REM 运行任务执行器（处理 1 个任务）
python "F:\aa\stigmergy-eb-edu\scripts\evolution\auto_task_executor.py" --max-iterations 1 --continuous >> %LOG_FILE% 2>&1

REM 等待 5 分钟
timeout /t 300 /nobreak >nul

goto loop
