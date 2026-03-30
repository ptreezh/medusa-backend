@echo off
chcp 65001 >nul
REM ============================================
REM stigmergy-eb-edu 自动化进化定时任务
REM 每30分钟自动执行一次进化检查
REM ============================================

SET PROJECT_DIR=F:\aa\stigmergy-eb-edu
SET LOG_DIR=%PROJECT_DIR%\scripts\evolution\reports
SET PYTHON_EXE=python

REM 确保日志目录存在
if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"

echo [%date% %time%] 开始执行进化检查...

REM 切换到项目目录
cd /d "%PROJECT_DIR%"

REM 执行进化脚本
%PYTHON_EXE% scripts\evolution\evolution_auto.py --mode single

echo [%date% %time%] 进化检查完成
