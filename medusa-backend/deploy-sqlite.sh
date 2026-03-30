#!/usr/bin/env bash
# Medusa 后端快速部署脚本（SQLite 版本）

echo "========================================"
echo "电商 AI 实训平台 - Medusa 后端快速部署"
echo "========================================"

# 进入后端目录
cd medusa-backend

# 1. 备份原有 schema
echo "备份原有 schema..."
cp prisma/schema.prisma prisma/schema.prisma.backup

# 2. 修改为 SQLite
echo "修改为 SQLite 配置..."
cat > prisma/schema.prisma << 'EOF'
generator client {
  provider = "prisma-client-js"
}

datasource db {
  provider = "sqlite"
  url      = env("DATABASE_URL")
}

// 学校表
model School {
  id          String   @id @default(uuid())
  name        String
  code        String   @unique
  logo        String?
  banner      String?
  themeColor  String?  @default("#2563EB")
  createdAt   DateTime @default(now())
  updatedAt   DateTime @updatedAt

  users       User[]
  classes     Class[]

  @@map("schools")
}

// 用户表
model User {
  id        String   @id @default(uuid())
  username  String   @unique
  password  String
  name      String
  email     String?
  phone     String?
  role      String   @default("student")
  schoolId  String
  createdAt DateTime @default(now())
  updatedAt DateTime @updatedAt

  school    School @relation(fields: [schoolId], references: [id])

  @@map("users")
}

// 班级表
model Class {
  id          String   @id @default(uuid())
  name        String
  schoolId    String
  createdAt   DateTime @default(now())
  updatedAt   DateTime @updatedAt

  school      School @relation(fields: [schoolId], references: [id])

  @@map("classes")
}
EOF

# 3. 复制环境配置
echo "复制环境配置..."
cp .env.sqlite .env

# 4. 创建数据目录
echo "创建数据目录..."
mkdir data

# 5. 安装依赖（如果未安装）
if [ ! -d "node_modules" ]; then
    echo "安装依赖..."
    npm install
fi

# 6. 运行数据库迁移
echo "运行数据库迁移..."
npm run db:migrate

# 7. 启动服务
echo "启动服务..."
npm run dev &

# 8. 等待服务启动
echo "等待服务启动..."
sleep 5

# 9. 验证服务
echo "验证服务..."
curl http://localhost:9000/health || echo "服务启动中..."

echo ""
echo "========================================"
echo "部署完成！"
echo "API 地址：http://localhost:9000"
echo "========================================"
