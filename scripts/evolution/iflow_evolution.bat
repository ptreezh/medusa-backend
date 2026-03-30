@echo off
chcp 65001 >nul
REM ============================================
REM stigmergy-eb-edu iFlow进化定时任务
REM 每30分钟调用iFlow CLI执行进化
REM ============================================

SET PROJECT_DIR=F:\aa\stigmergy-eb-edu

cd /d "%PROJECT_DIR%"

REM 调用iFlow CLI执行进化skill
REM iflow命令需要在PATH中可用
iflow --skill evolution --project stigmergy-eb-edu --auto

REM 或者使用stigmergy调用
REM stigmergy iflow "执行stigmergy-eb-edu进化检查"
