@echo off
chcp 65001 >nul
setlocal

echo ========================================
echo  电商AI实训平台 - 持久化进化系统
echo ========================================
echo.

REM 检查Python环境
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

REM 检查依赖
echo [1/3] 检查依赖...
pip install aiohttp pyyaml --quiet
if errorlevel 1 (
    echo [警告] 依赖安装遇到问题，继续尝试运行...
)

REM 获取脚本目录
set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%.."

REM 显示菜单
:menu
cls
echo ========================================
echo  请选择运行模式：
echo ========================================
echo  1. 每日任务 (daily)
echo  2. 每周任务 (weekly)
echo  3. 每月任务 (monthly)
echo  4. 守护进程模式 (daemon)
echo  5. 查看帮助
echo  0. 退出
echo ========================================
echo.

set /p choice=请输入选项 (0-5):

if "%choice%"=="1" goto daily
if "%choice%"=="2" goto weekly
if "%choice%"=="3" goto monthly
if "%choice%"=="4" goto daemon
if "%choice%"=="5" goto help
if "%choice%"=="0" exit /b

echo 无效选项，请重新选择
timeout /t 2 >nul
goto menu

:daily
echo.
echo [执行] 运行每日任务...
python scripts/evolution/long_running_evolution.py --mode daily
echo.
echo 任务完成，按任意键返回菜单...
pause >nul
goto menu

:weekly
echo.
echo [执行] 运行每周任务...
python scripts/evolution/long_running_evolution.py --mode weekly
echo.
echo 任务完成，按任意键返回菜单...
pause >nul
goto menu

:monthly
echo.
echo [执行] 运行每月任务...
python scripts/evolution/long_running_evolution.py --mode monthly
echo.
echo 任务完成，按任意键返回菜单...
pause >nul
goto menu

:daemon
echo.
echo [执行] 启动守护进程模式...
echo [提示] 按 Ctrl+C 可停止守护进程
echo.
python scripts/evolution/long_running_evolution.py --mode daemon
goto menu

:help
cls
echo ========================================
echo  帮助信息
echo ========================================
echo.
echo 使用方法：
echo   python scripts\evolution\long_running_evolution.py [选项]
echo.
echo 选项：
echo   --mode daily    : 执行每日任务
echo   --mode weekly   : 执行每周任务
echo   --mode monthly  : 执行每月任务
echo   --mode daemon   : 守护进程模式（持续运行）
echo.
echo 配置文件：
echo   scripts\evolution\evolution_config.yaml
echo.
echo 报告输出：
echo   reports\
echo.
echo 按任意键返回菜单...
pause >nul
goto menu

endlocal