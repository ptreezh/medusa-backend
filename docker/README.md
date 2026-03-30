# 电商 AI 实训平台 - Docker 配置

## 目录结构

```
docker/
├── Dockerfile.api         # 自研 API 后端
├── Dockerfile.medusa      # Medusa 后端
└── postgres/
    └── init.sql          # 数据库初始化脚本
```

---

## Dockerfile.api

```dockerfile
# 自研 API 后端 Dockerfile
FROM node:18-alpine

WORKDIR /app

# 安装依赖
COPY package*.json ./
RUN npm ci --only=production

# 复制源代码
COPY . .

# 构建 TypeScript
RUN npm run build

# 设置环境变量
ENV NODE_ENV=production
ENV PORT=3000

# 暴露端口
EXPOSE 3000

# 启动命令
CMD ["node", "dist/index.js"]
```

---

## Dockerfile.medusa

```dockerfile
# Medusa 后端 Dockerfile
FROM node:18-alpine

WORKDIR /app

# 安装 Medusa CLI
RUN npm install -g @medusajs/medusa-cli

# 复制源代码
COPY . .

# 安装依赖
RUN npm install

# 设置环境变量
ENV NODE_ENV=production
ENV PORT=9000

# 暴露端口
EXPOSE 9000

# 启动命令
CMD ["medusa", "start"]
```

---

## postgres/init.sql

```sql
-- 数据库初始化脚本
-- 创建扩展
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 创建学校表
CREATE TABLE IF NOT EXISTS schools (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    code VARCHAR(50) UNIQUE NOT NULL,
    logo TEXT,
    banner TEXT,
    theme_color VARCHAR(7) DEFAULT '#2563EB',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 创建初始学校
INSERT INTO schools (id, name, code, logo, banner, theme_color)
VALUES (
    '00000000-0000-0000-0000-000000000001',
    '测试学校',
    'school_001',
    NULL,
    NULL,
    '#2563EB'
) ON CONFLICT (code) DO NOTHING;

-- 创建用户表
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    username VARCHAR(50) NOT NULL,
    password VARCHAR(255) NOT NULL,
    name VARCHAR(100) NOT NULL,
    pinyin VARCHAR(100),
    email VARCHAR(255),
    phone VARCHAR(20),
    role VARCHAR(20) NOT NULL DEFAULT 'STUDENT',
    school_id UUID NOT NULL REFERENCES schools(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(school_id, username)
);

-- 创建班级表
CREATE TABLE IF NOT EXISTS classes (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) NOT NULL,
    grade VARCHAR(20) NOT NULL,
    school_id UUID NOT NULL REFERENCES schools(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(school_id, name)
);

-- 创建班级 - 学生关联表
CREATE TABLE IF NOT EXISTS class_students (
    class_id UUID NOT NULL REFERENCES classes(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    PRIMARY KEY (class_id, user_id)
);

-- 创建索引
CREATE INDEX idx_users_school_id ON users(school_id);
CREATE INDEX idx_users_username ON users(username);
CREATE INDEX idx_classes_school_id ON classes(school_id);
```

---

## 使用指南

### 启动开发环境

```bash
# 启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down

# 重启服务
docker-compose restart
```

### 访问服务

- **API 后端**: http://localhost:3000
- **Medusa Backend**: http://localhost:9000
- **Medusa Admin**: http://localhost:7000
- **PostgreSQL**: localhost:5432
- **Redis**: localhost:6379

### 健康检查

```bash
# 检查 API 后端
curl http://localhost:3000/health

# 检查 Medusa
curl http://localhost:9000/health

# 检查数据库
docker exec eb_edu_postgres psql -U eb_edu -c "SELECT 1"
```

---

**最后更新**: 2026-03-15
