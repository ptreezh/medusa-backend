@echo off
chcp 65001 >nul
echo ========================================
echo Railway 一键部署脚本
echo ========================================
echo.

cd /d %~dp0

echo 步骤 1: 检查 Git...
where git >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Git 未安装，请先安装 Git: https://git-scm.com/
    pause
    exit /b 1
)
echo ✅ Git 已安装

echo.
echo 步骤 2: 初始化 Git 仓库...
if not exist .git (
    git init
    echo ✅ Git 仓库已初始化
) else (
    echo ✅ Git 仓库已存在
)

echo.
echo 步骤 3: 添加所有文件...
git add .
echo ✅ 文件已添加

echo.
echo 步骤 4: 提交更改...
git commit -m "Railway deployment ready" || echo 没有更改需要提交

echo.
echo 步骤 5: 检查远程仓库...
git remote -v | findstr origin >nul 2>&1
if %errorlevel% neq 0 (
    echo 请输入你的 GitHub 仓库地址:
    echo 格式：https://github.com/YOUR_USERNAME/stigmergy-eb-edu.git
    set /p REPO_URL=远程仓库地址：
    git remote add origin %REPO_URL%
    echo ✅ 远程仓库已添加
) else (
    echo ✅ 远程仓库已配置
)

echo.
echo ========================================
echo Git 准备完成！
echo ========================================
echo.
echo 下一步：推送到 GitHub
echo.
echo 请按以下步骤操作：
echo.
echo 1. 打开浏览器访问：https://github.com/new
echo.
echo 2. 创建新仓库:
echo    - 仓库名：stigmergy-eb-edu
echo    - 可见性：Public
echo    - 不要初始化
echo.
echo 3. 创建完成后，输入仓库地址:
set /p REPO_URL=GitHub 仓库地址：

git remote set-url origin %REPO_URL%
git push -u origin main

echo.
echo ========================================
echo 推送完成！
echo ========================================
echo.
echo 下一步：Railway 部署
echo.
echo 请按以下步骤操作：
echo.
echo 1. 打开浏览器访问：https://railway.app
echo.
echo 2. 登录 Railway:
echo    - 点击 "Start a New Project"
echo    - 使用 GitHub 账号登录
echo.
echo 3. 创建项目:
echo    - 点击 "New Project"
echo    - 选择 "Deploy from GitHub repo"
echo    - 选择 "stigmergy-eb-edu" 仓库
echo    - 点击 "Deploy Now"
echo.
echo 4. 添加数据库:
echo    - 点击 "New" → "Database" → "Add PostgreSQL"
echo    - 等待创建完成
echo.
echo 5. 配置环境变量:
echo    在 Railway 面板 "Variables" 中添加:
echo    - JWT_SECRET=railway-jwt-secret-2026
echo    - COOKIE_SECRET=railway-cookie-secret-2026
echo    - NODE_ENV=production
echo    - PORT=3000
echo.
echo 6. 等待部署完成（约 2-5 分钟）
echo.
echo 7. 获取部署 URL:
echo    - Settings → Domains
echo    - 复制 URL
echo.
echo ========================================
echo 部署完成后，运行以下命令更新 Skills:
echo python skills\eb-edu\update-api-url.py --url YOUR_RAILWAY_URL
echo ========================================
echo.
pause
