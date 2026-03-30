@echo off
cd /d F:\aa\stigmergy-eb-edu\scripts\evolution
start /b python plan_driven_executor.py --continuous --max-iterations 1000 >> reports\plan_driven_log.txt 2>&1
echo Plan-driven engine started at %time%
