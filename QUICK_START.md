# 快速开始指南

## 概述

本文档提供电商 AI 实训平台开发环境的快速搭建指南，帮助开发者在 10 分钟内开始开发。

---

## 前置要求

### 必需软件

| 软件 | 版本 | 用途 | 下载地址 |
|------|------|------|----------|
| Node.js | ≥18.x | 后端运行 | https://nodejs.org/ |
| Docker | ≥20.10 | 容器化部署 | https://www.docker.com/ |
| Git | ≥2.0 | 版本控制 | https://git-scm.com/ |

### 可选软件

| 软件 | 用途 |
|------|------|
| VS Code | 代码编辑器 |
| Postman | API 测试 |
| DBeaver | 数据库管理 |

---

## 快速开始（5 分钟）

### 步骤 1: 克隆项目

```bash
cd F:\aa
# 项目已在本地，跳过此步骤
```

### 步骤 2: 安装依赖

```bash
cd F:\aa\stigmergy-eb-edu\medusa-backend
npm install
```

### 步骤 3: 配置环境变量

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件（使用默认配置即可）
```

### 步骤 4: 启动开发环境

```bash
# 使用 Docker Compose 启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f
```

### 步骤 5: 验证安装

```bash
# 检查 API 后端
curl http://localhost:3000/health

# 检查 Medusa
curl http://localhost:9000/health

# 检查数据库
docker exec eb_edu_postgres psql -U eb_edu -c "SELECT 1"
```

**预期输出**:
```json
// API 后端
{
  "status": "ok",
  "timestamp": "2026-03-15T10:00:00.000Z",
  "uptime": 123.456
}

// Medusa
{"status":"ok"}

// 数据库
 ?column? 
----------
        1
```

---

## 开发模式

### 启动开发服务器

```bash
cd medusa-backend

# 热重载模式（推荐）
npm run dev

# 访问 http://localhost:3000/health
```

### 运行测试

```bash
# 运行所有测试
npm test

# 监听模式
npm run test:watch

# 生成覆盖率报告
npm run test -- --coverage
```

### 代码检查

```bash
# ESLint 检查
npm run lint

# 自动修复
npm run lint:fix
```

---

## 数据库操作

### 使用 Prisma

```bash
# 生成 Prisma 客户端
npx prisma generate

# 数据库迁移
npx prisma migrate dev --name init

# 打开 Prisma Studio（数据库可视化）
npx prisma studio

# 重置数据库
npx prisma migrate reset
```

### 直接访问数据库

```bash
# 进入数据库容器
docker exec -it eb_edu_postgres psql -U eb_edu -d eb_edu_db

# 常用 SQL 命令
\dt              # 查看所有表
\d users         # 查看 users 表结构
SELECT * FROM users;  # 查询用户

# 退出
\q
```

---

## API 测试

### 使用 curl

```bash
# 健康检查
curl http://localhost:3000/health

# API 信息
curl http://localhost:3000/api/v1

# 404 测试
curl http://localhost:3000/not-found
```

### 使用 Postman

1. 导入 Postman 集合（待创建）
2. 设置环境变量 `base_url = http://localhost:3000`
3. 开始测试 API

### 使用浏览器

访问以下 URL:
- http://localhost:3000/health
- http://localhost:3000/api/v1

---

## 常见问题

### Q1: Docker 容器启动失败

**症状**: `docker-compose up` 报错

**解决方案**:
```bash
# 清理旧容器
docker-compose down -v

# 重新构建
docker-compose up -d --build

# 查看日志
docker-compose logs
```

### Q2: 端口被占用

**症状**: `Error: listen EADDRINUSE: address already in use :::3000`

**解决方案**:
```bash
# Windows: 查找占用端口的进程
netstat -ano | findstr :3000

# 杀死进程（替换 PID）
taskkill /PID <PID> /F

# 或者修改 .env 中的 PORT
PORT=3001
```

### Q3: 数据库连接失败

**症状**: `Error: connect ECONNREFUSED`

**解决方案**:
```bash
# 检查数据库容器
docker ps | grep postgres

# 重启数据库
docker-compose restart postgres

# 检查 DATABASE_URL 配置
cat .env
```

### Q4: TypeScript 编译错误

**症状**: `npm run build` 失败

**解决方案**:
```bash
# 清理缓存
rm -rf dist node_modules

# 重新安装
npm install

# 重新构建
npm run build
```

---

## 项目结构

```
stigmergy-eb-edu/
├── medusa-backend/          # 后端服务
│   ├── src/                 # 源代码
│   │   └── index.ts         # 入口文件
│   ├── tests/               # 测试文件
│   ├── prisma/              # Prisma 配置
│   │   └── schema.prisma    # 数据库模型
│   ├── docs/                # 文档
│   │   └── API.md           # API 文档
│   ├── package.json         # 依赖配置
│   ├── tsconfig.json        # TypeScript 配置
│   └── jest.config.js       # Jest 测试配置
├── docker/                  # Docker 配置
│   ├── Dockerfile.api       # API 后端 Dockerfile
│   └── postgres/
│       └── init.sql         # 数据库初始化脚本
├── docker-compose.yml       # Docker Compose 配置
└── .env.example             # 环境变量模板
```

---

## 下一步

### 学习路径

1. **阅读 API 文档**: `medusa-backend/docs/API.md`
2. **了解数据库模型**: `medusa-backend/prisma/schema.prisma`
3. **查看测试示例**: `medusa-backend/tests/index.test.ts`

### 开发任务

参考 `task_plan.md` 中的任务列表:

**v2.0.1 任务**（本周）:
- [ ] 用户认证 API
- [ ] 学校管理 API
- [ ] 班级管理 API
- [ ] 学生导入功能

**v2.1.0 任务**（下周）:
- [ ] 多租户 MVP
- [ ] Docker 一键部署
- [ ] 种子用户试用

---

## 获取帮助

### 文档资源

- [API 文档](medusa-backend/docs/API.md)
- [架构设计](ARCHITECTURE.md)
- [部署指南](DEPLOYMENT.md)
- [进化路线](EVOLUTION_ROADMAP.md)

### 联系方式

- **项目主页**: https://github.com/stigmergy/stigmergy-eb-edu
- **问题反馈**: https://github.com/stigmergy/stigmergy-eb-edu/issues

---

**最后更新**: 2026-03-15  
**维护者**: 首席架构师
