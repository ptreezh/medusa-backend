@echo off
cd /d F:\aa\stigmergy-eb-edu\scripts\evolution
start /b python smart_task_executor.py --continuous --time 3600 --max-iterations 500 >> reports\ever_running_log.txt 2>&1
echo Engine started at %time%
