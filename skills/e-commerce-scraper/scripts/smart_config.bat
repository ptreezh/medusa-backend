@echo off
chcp 65001 >nul
title 电商API智能配置助手

echo ========================================
echo 🛠️  电商API智能配置助手
echo ========================================
echo.
echo 请选择平台:
echo   1) Jungle Scout
echo   2) Helium 10
echo   3) 卖家精灵
echo   4) 遨虾(AOS)
echo   5) 交互式配置
echo.
set /p choice=请输入选项: 

if "%choice%"=="1" goto js
if "%choice%"=="2" goto h10
if "%choice%"=="3" goto seller
if "%choice%"=="4" goto aoxiao
if "%choice%"=="5" goto interactive
echo 无效选项
pause
exit

:js
echo 正在打开 Jungle Scout...
python scripts\smart_config.py 1
goto end

:h10
echo 正在打开 Helium 10...
python scripts\smart_config.py 2
goto end

:seller
echo 正在打开 卖家精灵...
python scripts\smart_config.py 3
goto end

:aoxiao
echo 正在打开 遨虾...
python scripts\smart_config.py 4
goto end

:interactive
echo 启动交互式配置...
python -c "import asyncio; from scripts.smart_config import interactive_config; asyncio.run(interactive_config())"

:end
echo.
echo ✅ 配置完成!
pause
