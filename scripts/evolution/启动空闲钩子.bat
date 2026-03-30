@echo off
chcp 65001 >nul
echo ========================================
echo   启动系统空闲钩子
echo   功能：自动对齐使命、反思总结、规划长时任务
echo ========================================

cd /d "%~dp0"

REM 启动空闲钩子（持续运行模式）
REM - idle-threshold: 空闲60秒触发
REM - interval: 每10秒检查一次
python idle_hook.py --continuous --idle-threshold 60 --interval 10

pause
