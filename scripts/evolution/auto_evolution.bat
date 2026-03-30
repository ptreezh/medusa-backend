@echo off
chcp 65001 >nul
setlocal

echo ========================================
echo  自动化持续进化系统 V3.0
echo  电商AI实训平台核心引擎
echo ========================================
echo.

REM 检查Python环境
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python，请先安装Python 3.8+
    pause
    exit /b 1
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
echo  1. 单次运行 (single)
echo  2. 守护进程模式 (daemon)
echo  3. 查看帮助
echo  0. 退出
echo ========================================
echo.

set /p choice=请输入选项 (0-3):

if "%choice%"=="1" goto single
if "%choice%"=="2" goto daemon
if "%choice%"=="3" goto help
if "%choice%"=="0" exit /b

echo 无效选项，请重新选择
timeout /t 2 >nul
goto menu

:single
echo.
echo [执行] 运行单次进化周期...
echo.
python scripts/evolution/evolution_auto.py --mode single
echo.
echo 任务完成，按任意键返回菜单...
pause >nul
goto menu

:daemon
echo.
echo [执行] 启动守护进程模式...
echo [提示] 按 Ctrl+C 可停止守护进程
echo.
python scripts/evolution/evolution_auto.py --mode daemon --interval 1800
goto menu

:help
cls
echo ========================================
echo  帮助信息
echo ========================================
echo.
echo 自动化持续进化系统 V3.0
echo.
echo 功能：
echo   - Hooks事件触发
echo   - 每30分钟自动规划
echo   - Skills自我迭代
echo   - 质量门禁保障
echo   - 版本快照回滚
echo.
echo 使用方法：
echo   python scripts\evolution\evolution_auto.py [选项]
echo.
echo 选项：
echo   --mode single  : 单次运行
echo   --mode daemon  : 守护进程模式
echo   --interval 1800: 守护进程间隔(秒)
echo.
echo 输出报告：
echo   reports\evolution_cycle_*.json
echo.
echo 按任意键返回菜单...
pause >nul
goto menu

endlocal
