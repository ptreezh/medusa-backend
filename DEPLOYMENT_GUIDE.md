# 电商 AI 实训平台 - 部署指南

**版本**: v2.0.1  
**更新日期**: 2026-03-15

---

## 概述

本文档提供电商 AI 实训平台的部署指南，包括本地开发环境部署和生产环境部署。

---

## 方式一：本地开发部署（推荐）

### 前置要求

| 软件 | 版本 | 下载地址 |
|------|------|----------|
| Node.js | ≥18.x | https://nodejs.org/ |
| PostgreSQL | ≥13 | https://www.postgresql.org/ |
| Redis | ≥6 | https://redis.io/ |
| Git | ≥2.0 | https://git-scm.com/ |

### 步骤 1: 安装 PostgreSQL

**Windows**:
1. 下载 PostgreSQL 15: https://www.postgresql.org/download/windows/
2. 安装时记住密码（默认用户：postgres）
3. 添加 PostgreSQL 到 PATH

**验证安装**:
```bash
psql --version
```

### 步骤 2: 创建数据库

```bash
# 连接到 PostgreSQL
psql -U postgres

# 创建数据库
CREATE DATABASE eb_edu_db;
CREATE USER eb_edu WITH PASSWORD 'eb_edu_password';
GRANT ALL PRIVILEGES ON DATABASE eb_edu_db TO eb_edu;

# 退出
\q
```

### 步骤 3: 安装 Redis

**Windows**:
1. 下载 Redis for Windows: https://github.com/microsoftarchive/redis/releases
2. 解压并运行 `redis-server.exe`

**验证安装**:
```bash
redis-cli ping
# 应返回：PONG
```

### 步骤 4: 克隆项目

```bash
cd F:\aa\stigmergy-eb-edu
```

### 步骤 5: 安装依赖

```bash
cd medusa-backend
npm install
```

### 步骤 6: 配置环境变量

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件，确保以下配置正确：
# DATABASE_URL=postgres://eb_edu:eb_edu_password@localhost:5432/eb_edu_db
# REDIS_URL=redis://localhost:6379
# JWT_SECRET=your-jwt-secret-change-in-production
```

### 步骤 7: 数据库迁移

```bash
# 生成 Prisma 客户端
npx prisma generate

# 执行数据库迁移
npx prisma migrate dev --name init

# 查看数据库（可选）
npx prisma studio
```

### 步骤 8: 启动服务

```bash
# 开发模式（热重载）
npm run dev

# 或者生产模式
npm run build
npm run start
```

### 步骤 9: 验证部署

**浏览器访问**:
- API 信息：http://localhost:3000/api/v1
- 健康检查：http://localhost:3000/health

**使用 curl 测试**:
```bash
# 健康检查
curl http://localhost:3000/health

# API 信息
curl http://localhost:3000/api/v1

# 创建测试用户
curl -X POST http://localhost:3000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "Admin@123",
    "name": "系统管理员",
    "email": "admin@example.com",
    "schoolId": "school_001",
    "role": "ADMIN"
  }'
```

---

## 方式二：Docker 部署（待 Docker 可用）

### 前置要求

| 软件 | 版本 |
|------|------|
| Docker | ≥20.10 |
| Docker Compose | ≥2.0 |

### 步骤 1: 启动所有服务

```bash
docker-compose up -d
```

### 步骤 2: 查看日志

```bash
# 查看所有服务日志
docker-compose logs -f

# 查看 API 日志
docker-compose logs -f api

# 查看数据库日志
docker-compose logs -f postgres
```

### 步骤 3: 执行数据库迁移

```bash
# 进入 API 容器
docker-compose exec api sh

# 执行迁移
npx prisma migrate dev

# 退出容器
exit
```

### 步骤 4: 验证部署

```bash
# 健康检查
curl http://localhost:3000/health

# API 信息
curl http://localhost:3000/api/v1
```

### 停止服务

```bash
# 停止所有服务
docker-compose down

# 停止并删除数据卷（谨慎使用）
docker-compose down -v
```

---

## 方式三：生产环境部署

### 服务器要求

| 配置 | 要求 |
|------|------|
| CPU | ≥4 核 |
| 内存 | ≥8GB |
| 存储 | ≥50GB SSD |
| 操作系统 | Ubuntu 20.04+ / CentOS 8+ |

### 步骤 1: 安装依赖

```bash
# Ubuntu/Debian
sudo apt update
sudo apt install -y nodejs npm postgresql redis-server

# CentOS/RHEL
sudo yum install -y nodejs postgresql-server redis
```

### 步骤 2: 配置 PostgreSQL

```bash
# 启动 PostgreSQL
sudo systemctl start postgresql
sudo systemctl enable postgresql

# 创建数据库
sudo -u postgres psql -c "CREATE DATABASE eb_edu_db;"
sudo -u postgres psql -c "CREATE USER eb_edu WITH PASSWORD 'eb_edu_password';"
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE eb_edu_db TO eb_edu;"
```

### 步骤 3: 配置 Redis

```bash
# 启动 Redis
sudo systemctl start redis
sudo systemctl enable redis
```

### 步骤 4: 部署应用

```bash
# 克隆项目
git clone https://github.com/stigmergy/stigmergy-eb-edu.git
cd stigmergy-eb-edu/medusa-backend

# 安装依赖
npm install

# 编译
npm run build
```

### 步骤 5: 配置环境变量

```bash
# 创建生产环境配置
cat > .env << EOF
DATABASE_URL=postgres://eb_edu:eb_edu_password@localhost:5432/eb_edu_db
REDIS_URL=redis://localhost:6379
JWT_SECRET=$(openssl rand -base64 32)
JWT_EXPIRES_IN=7d
NODE_ENV=production
PORT=3000
EOF
```

### 步骤 6: 数据库迁移

```bash
npx prisma migrate deploy
```

### 步骤 7: 配置 systemd 服务

```bash
sudo cat > /etc/systemd/system/eb-edu-api.service << EOF
[Unit]
Description=电商 AI 实训平台 API
After=network.target postgresql.service redis.service

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/stigmergy-eb-edu/medusa-backend
ExecStart=/usr/bin/node dist/index.js
Restart=on-failure
Environment=NODE_ENV=production

[Install]
WantedBy=multi-user.target
EOF

# 重新加载 systemd
sudo systemctl daemon-reload

# 启动服务
sudo systemctl start eb-edu-api
sudo systemctl enable eb-edu-api
```

### 步骤 8: 配置 Nginx 反向代理

```bash
sudo cat > /etc/nginx/sites-available/eb-edu-api << EOF
server {
    listen 80;
    server_name api.example.com;

    location / {
        proxy_pass http://localhost:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade \$http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host \$host;
        proxy_cache_bypass \$http_upgrade;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
    }
}
EOF

# 启用配置
sudo ln -s /etc/nginx/sites-available/eb-edu-api /etc/nginx/sites-enabled/

# 测试配置
sudo nginx -t

# 重新加载 Nginx
sudo systemctl reload nginx
```

### 步骤 9: 验证部署

```bash
# 健康检查
curl https://api.example.com/health

# API 信息
curl https://api.example.com/api/v1
```

---

## 常见问题

### Q1: 数据库连接失败

**症状**: `PrismaClientInitializationError: Environment variable not found: DATABASE_URL`

**解决方案**:
```bash
# 检查 .env 文件是否存在
cat .env

# 检查 DATABASE_URL 是否正确
echo $DATABASE_URL

# 重启服务
npm run dev
```

### Q2: 端口被占用

**症状**: `Error: listen EADDRINUSE: address already in use :::3000`

**解决方案**:
```bash
# Windows: 查找占用端口的进程
netstat -ano | findstr :3000

# 杀死进程（替换 PID）
taskkill /PID <PID> /F

# 或者修改端口
# 编辑 .env 文件，设置 PORT=3001
```

### Q3: Prisma 迁移失败

**症状**: `Prisma migrate dev` 报错

**解决方案**:
```bash
# 重置数据库（开发环境）
npx prisma migrate reset

# 或者手动执行 SQL
psql -U eb_edu -d eb_edu_db -f docker/postgres/init.sql
```

### Q4: Redis 连接失败

**症状**: 启动时报 Redis 连接错误

**解决方案**:
```bash
# 检查 Redis 是否运行
redis-cli ping

# 启动 Redis（Windows）
redis-server.exe

# 启动 Redis（Linux）
sudo systemctl start redis
```

### Q5: JWT Token 无效

**症状**: API 返回 `AUTH_002` 或 `AUTH_003` 错误

**解决方案**:
1. 检查 JWT_SECRET 是否一致
2. 检查 Token 是否过期
3. 重新登录获取新 Token

---

## 监控和运维

### 日志查看

```bash
# 查看应用日志
tail -f logs/app.log

# 查看错误日志
grep ERROR logs/app.log
```

### 性能监控

```bash
# 查看内存使用
node --inspect dist/index.js

# 查看 CPU 使用
top -p $(pgrep -f 'node dist/index.js')
```

### 备份数据库

```bash
# 备份
pg_dump -U eb_edu eb_edu_db > backup_$(date +%Y%m%d).sql

# 恢复
psql -U eb_edu eb_edu_db < backup_$(date +%Y%m%d).sql
```

---

## 附录

### 环境变量说明

| 变量 | 说明 | 默认值 |
|------|------|--------|
| DATABASE_URL | PostgreSQL 连接字符串 | - |
| REDIS_URL | Redis 连接字符串 | redis://localhost:6379 |
| JWT_SECRET | JWT 密钥 | - |
| JWT_EXPIRES_IN | Token 过期时间 | 7d |
| NODE_ENV | 运行环境 | development |
| PORT | 服务端口 | 3000 |
| LOG_LEVEL | 日志级别 | info |
| LOG_FILE | 日志文件路径 | logs/app.log |

### 端口说明

| 服务 | 端口 | 用途 |
|------|------|------|
| API | 3000 | REST API |
| PostgreSQL | 5432 | 数据库 |
| Redis | 6379 | 缓存 |

---

**最后更新**: 2026-03-15  
**维护者**: 首席架构师
