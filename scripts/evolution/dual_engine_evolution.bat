@echo off
chcp 65001 >nul
REM ============================================
REM stigmergy-eb-edu Dual Engine Evolution Task
REM Engine 1: Original evolution engine
REM Engine 2: OpenCLAW-style engine
REM ============================================

SET PROJECT_DIR=F:\aa\stigmergy-eb-edu
SET LOG_DIR=%PROJECT_DIR%\scripts\evolution\reports
SET PYTHON_EXE=python

if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"

echo ========================================
echo [%date% %time%] Dual Engine Evolution Start
echo ========================================

echo [%date% %time%] ========== Dual Engine Cycle Start ========== >> "%LOG_DIR%\dual_engine_log.txt"

REM ====== Engine 1: Original Evolution ======
echo [Engine 1/2] Running original evolution engine...
echo [Engine 1/2] Running... >> "%LOG_DIR%\dual_engine_log.txt"
cd /d "%PROJECT_DIR%"
%PYTHON_EXE% scripts\evolution\evolution_auto.py --mode single >> "%LOG_DIR%\engine1_output.txt" 2>&1
if errorlevel 1 (
    echo [Engine 1] Warning: Completed with errors
    echo [Engine 1] Warning: Completed with errors >> "%LOG_DIR%\dual_engine_log.txt"
) else (
    echo [Engine 1] OK
    echo [Engine 1] OK >> "%LOG_DIR%\dual_engine_log.txt"
)

echo.

REM ====== Engine 2: OpenCLAW Style ======
echo [Engine 2/2] Running OpenCLAW engine...
echo [Engine 2/2] Running... >> "%LOG_DIR%\dual_engine_log.txt"
%PYTHON_EXE% scripts\evolution\openclaw_evolution.py --once >> "%LOG_DIR%\engine2_output.txt" 2>&1
if errorlevel 1 (
    echo [Engine 2] Warning: Completed with errors
    echo [Engine 2] Warning: Completed with errors >> "%LOG_DIR%\dual_engine_log.txt"
) else (
    echo [Engine 2] OK
    echo [Engine 2] OK >> "%LOG_DIR%\dual_engine_log.txt"
)

echo.
echo [%date% %time%] ========== Dual Engine Cycle End ========== >> "%LOG_DIR%\dual_engine_log.txt"
echo [%date% %time%] ========== Dual Engine Cycle End ==========
echo ========================================
echo  Dual Engine Evolution Complete
echo ========================================

REM Cleanup old logs (keep 7 days)
forfiles /p "%LOG_DIR%" /s /m *.txt /d -7 /c "cmd /c del @path" 2>nul

exit /b 0
