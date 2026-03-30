# Railway 部署完整脚本

**目标**: 一键部署到 Railway

---

## 步骤 1: 准备项目

### 1.1 检查 package.json

确保 `medusa-backend/package.json` 包含：

```json
{
  "scripts": {
    "build": "prisma generate && tsc",
    "start": "node dist/index.js",
    "dev": "tsx watch src/index.ts",
    "db:migrate": "prisma migrate deploy"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### 1.2 创建 Railway 配置文件

创建 `railway.json`：

```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "npm run db:migrate && npm start",
    "healthcheckPath": "/health",
    "healthcheckTimeout": 100,
    "restartPolicyType": "ON_FAILURE"
  }
}
```

### 1.3 创建环境变量示例

创建 `.env.railway`：

```bash
# 数据库（Railway 自动提供）
DATABASE_URL=${{Postgres.DATABASE_URL}}

# JWT
JWT_SECRET=railway-jwt-secret-change-in-production-2026
JWT_EXPIRES_IN=7d

# Cookie
COOKIE_SECRET=railway-cookie-secret-change-in-production

# 服务器
PORT=3000
NODE_ENV=production

# 日志
LOG_LEVEL=info

# 学校配置
DEFAULT_SCHOOL_ID=school_001
DEFAULT_SCHOOL_NAME=Demo School
```

---

## 步骤 2: 推送到 GitHub

```bash
# 初始化 Git（如果还没有）
cd F:\aa\stigmergy-eb-edu
git init
git add .
git commit -m "Initial commit - Railway ready"

# 推送到 GitHub
git remote add origin https://github.com/YOUR_USERNAME/stigmergy-eb-edu.git
git push -u origin main
```

---

## 步骤 3: Railway 部署

### 方式 1: 使用 Railway CLI（推荐）

```bash
# 安装 Railway CLI
npm install -g @railway/cli

# 登录 Railway
railway login

# 初始化项目
cd F:\aa\stigmergy-eb-edu\medusa-backend
railway init

# 创建新项目
railway up

# 添加 PostgreSQL 数据库
railway add postgresql

# 查看环境变量
railway variables

# 部署
railway up --detach
```

### 方式 2: 使用 Railway 网页

1. **访问**: https://railway.app
2. **登录**: 使用 GitHub 账号
3. **新建项目**: New Project → Deploy from GitHub repo
4. **选择仓库**: `stigmergy-eb-edu`
5. **添加数据库**: New → PostgreSQL
6. **配置环境变量**:
   - `DATABASE_URL`（自动从 PostgreSQL 获取）
   - `JWT_SECRET`
   - `COOKIE_SECRET`
   - `NODE_ENV=production`
   - `PORT=3000`
7. **部署**: 自动开始

---

## 步骤 4: 验证部署

### 4.1 获取部署 URL

```bash
railway open
```

或在 Railway 面板查看：`https://YOUR_PROJECT.railway.app`

### 4.2 测试健康检查

```bash
curl https://YOUR_PROJECT.railway.app/health
```

**预期响应**:
```json
{"status":"ok","timestamp":"2026-03-30T23:21:05.159Z"}
```

### 4.3 测试 API

```bash
# 获取商品列表
curl https://YOUR_PROJECT.railway.app/api/v1/products

# 创建商品
curl -X POST https://YOUR_PROJECT.railway.app/api/v1/products \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Product","price":199,"inventory":100}'
```

---

## 步骤 5: 配置 Skills

更新 Skills 的 API 地址：

```python
# 在 skill.py 中
API_BASE_URL = "https://YOUR_PROJECT.railway.app/api/v1"
```

---

## 自动化部署脚本

### deploy-to-railway.bat（Windows）

```batch
@echo off
chcp 65001 >nul
echo ========================================
echo 部署到 Railway
echo ========================================

cd /d %~dp0

echo.
echo 1. 检查 Railway CLI...
where railway >nul 2>&1
if %errorlevel% neq 0 (
    echo 安装 Railway CLI...
    npm install -g @railway/cli
)

echo.
echo 2. 登录 Railway...
railway login

echo.
echo 3. 进入后端目录...
cd medusa-backend

echo.
echo 4. 初始化 Railway 项目...
railway init

echo.
echo 5. 添加 PostgreSQL 数据库...
railway add postgresql

echo.
echo 6. 设置环境变量...
railway variables set JWT_SECRET=railway-jwt-secret-2026
railway variables set COOKIE_SECRET=railway-cookie-secret-2026
railway variables set NODE_ENV=production
railway variables set PORT=3000

echo.
echo 7. 部署...
railway up --detach

echo.
echo 8. 打开项目...
railway open

echo.
echo ========================================
echo 部署完成！
echo ========================================
pause
```

---

## 故障排除

### 问题 1: 部署失败

**检查日志**:
```bash
railway logs
```

**常见原因**:
- 数据库未连接
- 端口配置错误
- 依赖安装失败

### 问题 2: 数据库迁移失败

**手动运行迁移**:
```bash
railway run npm run db:migrate
```

### 问题 3: 环境变量未生效

**检查环境变量**:
```bash
railway variables
```

**重新设置**:
```bash
railway variables set KEY=value
```

---

## 费用监控

**查看使用量**:
```bash
railway usage
```

**免费额度**: $5/月
**预估成本**: $0（在免费额度内）

---

## 完成检查清单

- [ ] 代码已推送到 GitHub
- [ ] Railway 项目已创建
- [ ] PostgreSQL 数据库已添加
- [ ] 环境变量已配置
- [ ] 部署成功
- [ ] 健康检查通过
- [ ] API 测试通过
- [ ] Skills 配置更新

---

**部署脚本版本**: v1.0  
**创建日期**: 2026-03-30  
**目标**: 一键部署到 Railway
