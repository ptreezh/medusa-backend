@echo off
chcp 65001 >nul
title 电商AI实训平台 - 不眠不休进化系统

echo ========================================
echo   电商AI实训平台 - 不眠不休进化系统
echo ========================================
echo.

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo [OK] Python已就绪
echo.

REM 创建必要的目录
if not exist "F:\aa\stigmergy-eb-edu\.evolution" mkdir "F:\aa\stigmergy-eb-edu\.evolution"
if not exist "F:\aa\stigmergy-eb-edu\.evolution\logs" mkdir "F:\aa\stigmergy-eb-edu\.evolution\logs"
if not exist "F:\aa\stigmergy-eb-edu\.evolution\snapshots" mkdir "F:\aa\stigmergy-eb-edu\.evolution\snapshots"

echo [OK] 目录已创建
echo.

REM 显示运行模式
echo [模式] 不眠不休持续工作
echo [间隔] 每5分钟健康检查
echo [任务] 队列处理、决策检查、死锁检测
echo.

REM 创建状态文件
if not exist "F:\aa\stigmergy-eb-edu\.evolution\state.json" (
    echo {
    echo   "last_evolution": null,
    echo   "consecutive_success": 0,
    echo   "consecutive_fail": 0,
    echo   "pending_evolution": false
    echo } > "F:\aa\stigmergy-eb-edu\.evolution\state.json"
)

if not exist "F:\aa\stigmergy-eb-edu\.evolution\queue.json" (
    echo {
    echo   "pending": [],
    echo   "running": [],
    echo   "completed": [],
    echo   "failed": []
    echo } > "F:\aa\stigmergy-eb-edu\.evolution\queue.json"
)

echo [OK] 状态文件已初始化
echo.

echo ========================================
echo 进化引擎已启动！
echo.
echo 按 Ctrl+C 停止
echo ========================================
echo.

REM 持续运行定时检查（每5分钟 = 300秒）
:loop
echo [%time%] 执行定时检查...
python "F:\aa\stigmergy-eb-edu\scripts\evolution\hook_timer.py"
echo.

timeout /t 300 /nobreak >nul
goto loop
