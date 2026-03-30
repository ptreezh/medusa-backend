@echo off
chcp 65001 >nul
echo ========================================
echo 电商 AI 实训平台 - Medusa 后端快速部署（SQLite）
echo ========================================
echo.

cd /d %~dp0

echo 1. 备份原有 schema...
if exist prisma\schema.prisma (
    copy /Y prisma\schema.prisma prisma\schema.prisma.backup
)

echo.
echo 2. 创建 SQLite schema...
(
echo generator client {
echo   provider = "prisma-client-js"
echo }
echo.
echo datasource db {
echo   provider = "sqlite"
echo   url      = env^("DATABASE_URL"^)
echo }
echo.
echo // 学校表
echo model School {
echo   id          String   @id @default^(uuid^())
echo   name        String
echo   code        String   @unique
echo   createdAt   DateTime @default^(now^())
echo   updatedAt   DateTime @updatedAt
echo   users       User[]
echo   classes     Class[]
echo   @@map^("schools"^)
echo }
echo.
echo // 用户表
echo model User {
echo   id        String   @id @default^(uuid^())
echo   username  String   @unique
echo   password  String
echo   name      String
echo   email     String?
echo   role      String   @default^("student"^)
echo   schoolId  String
echo   createdAt DateTime @default^(now^())
echo   updatedAt DateTime @updatedAt
echo   school    School @relation^(fields: [schoolId], references: [id]^)
echo   @@map^("users"^)
echo }
echo.
echo // 班级表
echo model Class {
echo   id          String   @id @default^(uuid^())
echo   name        String
echo   schoolId    String
echo   createdAt   DateTime @default^(now^())
echo   updatedAt   DateTime @updatedAt
echo   school      School @relation^(fields: [schoolId], references: [id]^)
echo   @@map^("classes"^)
echo }
) > prisma\schema.prisma

echo.
echo 3. 复制环境配置...
copy /Y .env.sqlite .env

echo.
echo 4. 创建数据目录...
if not exist data mkdir data

echo.
echo 5. 检查依赖...
if not exist node_modules (
    echo 安装依赖...
    call npm install
) else (
    echo 依赖已安装
)

echo.
echo 6. 运行数据库迁移...
call npm run db:migrate

echo.
echo ========================================
echo 部署完成！
echo.
echo 启动服务：npm run dev
echo API 地址：http://localhost:9000/health
echo ========================================
echo.
pause
