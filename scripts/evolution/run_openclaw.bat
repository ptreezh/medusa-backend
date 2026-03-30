@echo off
chcp 65001 >nul
echo.
echo ========================================
echo  电商AI实训平台 - OpenCLAW风格进化引擎
echo ========================================
echo.
echo [模式] 不眠不休持续进化
echo [风格] OpenCLAW记忆机制
echo [间隔] 每5分钟进化周期
echo.
echo 按 Ctrl+C 停止
echo.

REM 设置路径
set SCRIPT_DIR=F:\aa\stigmergy-eb-edu\scripts\evolution
set PYTHON=python

REM 检查Python
%PYTHON% --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

REM 创建必要的目录
if not exist "F:\aa\stigmergy-eb-edu\.evolution" (
    mkdir "F:\aa\stigmergy-eb-edu\.evolution"
)

REM 显示启动信息
echo [启动] 进化引擎已启动
echo [时间] %date% %time%
echo.

REM 持续运行进化周期
:loop
echo [%time%] 执行进化周期...
%PYTHON% "%SCRIPT_DIR%\openclaw_evolution.py" --once

echo.
echo [%time%] 等待5分钟...
timeout /t 300 /nobreak >nul
echo.

goto loop
