@echo off
chcp 65001 >nul
REM ============================================
REM stigmergy-eb-edu 不眠不休持续进化系统
REM 核心引擎: 智能任务执行器
REM 扫描 → 任务 → 执行 → 反思 → 突破 → 迭代
REM ============================================

SET PROJECT_DIR=F:\aa\stigmergy-eb-edu
SET LOG_DIR=%PROJECT_DIR%\scripts\evolution\reports
SET PYTHON_EXE=python

if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"

echo ========================================
echo [%date% %time%] 不眠不休进化系统启动
echo ========================================
echo.

REM 设置持续运行参数
SET MAX_TIME=1800   REM 30分钟
SET MAX_ITERATIONS=500 REM 500次迭代

echo [配置] 最大运行时间: %MAX_TIME% 秒
echo [配置] 最大迭代次数: %MAX_ITERATIONS%
echo.

REM 运行智能任务执行器（持续模式）
cd /d "%PROJECT_DIR%"
%PYTHON_EXE% scripts\evolution\smart_task_executor.py --continuous --time %MAX_TIME% --max-iterations %MAX_ITERATIONS%

echo.
echo [%date% %time%] 不眠不休进化系统结束
echo ========================================

exit /b 0
