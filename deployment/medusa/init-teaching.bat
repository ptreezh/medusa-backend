@echo off
REM ================================================
REM 电商实训平台 - 一键初始化脚本
REM 用途: 教师一键初始化教学环境
REM ================================================

echo ========================================
echo  电商实训平台 - 一键初始化
echo ========================================
echo.

REM 检查Docker
echo [1/5] 检查Docker环境...
docker --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 请先安装Docker Desktop
    pause
    exit /b 1
)
echo [OK] Docker已安装

REM 检查docker-compose
docker-compose --version >nul 2>&1
if errorlevel 1 (
    docker compose version >nul 2>&1
    if errorlevel 1 (
        echo [错误] 请先安装docker-compose
        pause
        exit /b 1
    )
    set DOCKER_COMPOSE=docker compose
) else (
    set DOCKER_COMPOSE=docker-compose
)
echo [OK] Docker Compose已安装

REM 启动服务
echo.
echo [2/5] 启动Medusa服务...
cd /d "%~dp0"
if not exist ".env" copy .env.example .env
%DOCKER_COMPOSE% up -d

REM 等待服务就绪
echo.
echo [3/5] 等待服务就绪...
timeout /t 30 /nobreak >nul

REM 执行基础数据初始化
echo.
echo [4/5] 初始化基础数据...
docker-compose exec -T medusa-server node migrations/run.js 2>nul
if exist "init-scripts\01-seed-data.sql" (
    docker-compose exec -T postgres psql -U medusa -d medusa -f /docker-entrypoint-initdb.d/01-seed-data.sql 2>nul
)

REM 执行教学数据初始化
echo.
echo [5/5] 初始化教学数据...
if exist "init-scripts\02-teaching-data.sql" (
    docker-compose exec -T postgres psql -U medusa -d medusa -f /docker-entrypoint-initdb.d/02-teaching-data.sql 2>nul
)

echo.
echo ========================================
echo  初始化完成!
echo ========================================
echo.
echo 访问地址:
echo   - 管理后台: http://localhost:7000
echo   - 演示店铺: http://localhost:8000
echo   - 数据库管理: http://localhost:5050
echo.
echo 默认账户:
echo   - 教师: teacher@training.local
echo   - 初始密码: Training@123
echo.
echo 批量导入学生:
echo   node scripts/import-students.js --file samples/students.csv
echo.
pause
