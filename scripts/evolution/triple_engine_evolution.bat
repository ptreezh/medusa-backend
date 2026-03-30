@echo off
chcp 65001 >nul
REM ============================================
REM stigmergy-eb-edu 三引擎不眠不休进化系统
REM 引擎1: 原有进化引擎
REM 引擎2: OpenCLAW风格引擎
REM 引擎3: 智能任务执行引擎 (核心！)
REM ============================================

SET PROJECT_DIR=F:\aa\stigmergy-eb-edu
SET LOG_DIR=%PROJECT_DIR%\scripts\evolution\reports
SET PYTHON_EXE=python

if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"

echo ========================================
echo [%date% %time%] Triple Engine Evolution Start
echo ========================================

echo [%date% %time%] ========== Triple Engine Cycle Start ========== >> "%LOG_DIR%\triple_engine_log.txt"

REM ====== Engine 1: Original Evolution ======
echo [Engine 1/3] Running original evolution engine...
cd /d "%PROJECT_DIR%"
%PYTHON_EXE% scripts\evolution\evolution_auto.py --mode single >> "%LOG_DIR%\engine1_output.txt" 2>&1
if errorlevel 1 (
    echo [Engine 1] Warning: Completed with errors
) else (
    echo [Engine 1] OK
)
echo.

REM ====== Engine 2: OpenCLAW Style ======
echo [Engine 2/3] Running OpenCLAW engine...
%PYTHON_EXE% scripts\evolution\openclaw_evolution.py --once >> "%LOG_DIR%\engine2_output.txt" 2>&1
if errorlevel 1 (
    echo [Engine 2] Warning: Completed with errors
) else (
    echo [Engine 2] OK
)
echo.

REM ====== Engine 3: Smart Task Executor (CORE!) ======
echo [Engine 3/3] Running Smart Task Executor (Auto-Execute Tasks)...
echo [Engine 3/3] This engine will automatically execute tasks!
%PYTHON_EXE% scripts\evolution\smart_task_executor.py --once >> "%LOG_DIR%\engine3_output.txt" 2>&1
if errorlevel 1 (
    echo [Engine 3] Warning: Completed with errors
) else (
    echo [Engine 3] OK
)
echo.

echo [%date% %time%] ========== Triple Engine Cycle End ========== >> "%LOG_DIR%\triple_engine_log.txt"
echo [%date% %time%] ========== Triple Engine Cycle End ==========
echo ========================================
echo  Triple Engine Evolution Complete (With Smart Task Execution!)
echo ========================================

REM Cleanup old logs
forfiles /p "%LOG_DIR%" /s /m *.txt /d -7 /c "cmd /c del @path" 2>nul

exit /b 0