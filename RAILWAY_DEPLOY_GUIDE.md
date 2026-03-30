# Railway 部署完整指南（无需 CLI）

**更新日期**: 2026-03-30  
**部署方式**: 网页部署（最简单，无需安装 CLI）

---

## ✅ 准备工作（已完成）

- ✅ Node.js v22.14.0 已安装
- ✅ npm 10.9.2 已安装
- ✅ 代码在本地
- ✅ railway.json 已创建
- ✅ nixpacks.toml 已创建

---

## 📝 步骤 1: 推送到 GitHub

### 1.1 创建 GitHub 仓库

访问：https://github.com/new

**仓库信息**:
- 仓库名：`stigmergy-eb-edu`
- 可见性：Public 或 Private（推荐 Public）
- 不要初始化（我们会推送现有代码）

### 1.2 推送代码

```bash
# 进入项目目录
cd F:\aa\stigmergy-eb-edu

# 初始化 Git
git init

# 添加所有文件
git add .

# 提交
git commit -m "Initial commit - Railway ready"

# 关联远程仓库（替换 YOUR_USERNAME）
git remote add origin https://github.com/YOUR_USERNAME/stigmergy-eb-edu.git

# 推送
git push -u origin main
```

**如果已经有 Git 仓库**:
```bash
git add .
git commit -m "Railway deployment ready"
git push
```

---

## 📝 步骤 2: Railway 部署（网页方式）

### 2.1 注册 Railway

1. 访问：https://railway.app
2. 点击 "Start a New Project"
3. 使用 GitHub 账号登录

### 2.2 创建项目

1. 点击 "New Project"
2. 选择 "Deploy from GitHub repo"
3. 选择 `stigmergy-eb-edu` 仓库
4. 点击 "Deploy Now"

### 2.3 添加 PostgreSQL 数据库

1. 点击 "New" → "Database" → "Add PostgreSQL"
2. 等待数据库创建（约 30 秒）
3. 数据库 URL 会自动添加到环境变量

### 2.4 配置环境变量

在 Railway 面板中，点击 "Variables" → "Add Variable"：

```
JWT_SECRET=railway-jwt-secret-change-in-production-2026
COOKIE_SECRET=railway-cookie-secret-change-in-production
NODE_ENV=production
PORT=3000
DEFAULT_SCHOOL_ID=school_001
DEFAULT_SCHOOL_NAME=Railway Demo School
```

**注意**: `DATABASE_URL` 会自动从 PostgreSQL 获取，无需手动添加！

### 2.5 等待部署

Railway 会自动：
1. 检测 Node.js 项目
2. 安装依赖（npm install）
3. 构建项目（npm run build）
4. 运行数据库迁移（npm run db:migrate）
5. 启动服务（npm start）

部署时间：约 2-5 分钟

---

## 📝 步骤 3: 验证部署

### 3.1 获取部署 URL

在 Railway 面板：
1. 点击 "Settings"
2. 找到 "Domains"
3. 复制 URL：`https://YOUR_PROJECT.up.railway.app`

### 3.2 测试健康检查

在浏览器访问：
```
https://YOUR_PROJECT.up.railway.app/health
```

**预期响应**:
```json
{"status":"ok","timestamp":"2026-03-30T23:21:05.159Z"}
```

### 3.3 测试 API

```bash
# 获取商品列表
curl https://YOUR_PROJECT.up.railway.app/api/v1/products

# 创建商品
curl -X POST https://YOUR_PROJECT.up.railway.app/api/v1/products \
  -H "Content-Type: application/json" \
  -d '{"title":"Railway Product","price":199,"inventory":100}'
```

---

## 📝 步骤 4: 更新 Skills 配置

更新所有 Skills 的 API 地址：

```python
# 在 skill.py 中修改
API_BASE_URL = "https://YOUR_PROJECT.up.railway.app/api/v1"
```

或使用脚本批量更新：

```bash
cd F:\aa\stigmergy-eb-edu\skills\eb-edu
python update-api-url.py --url https://YOUR_PROJECT.up.railway.app/api/v1
```

---

## 📝 步骤 5: 自动部署

Railway 已配置自动部署：

1. **推送代码到 GitHub** → Railway 自动部署
2. **每次 Push** → 自动构建和部署
3. **无需手动操作**

---

## 🐛 故障排除

### 问题 1: 部署失败

**查看日志**:
1. Railway 面板 → "Deployments"
2. 点击最近的部署
3. 查看构建日志

**常见原因**:
- 数据库连接失败 → 检查 DATABASE_URL
- 构建失败 → 检查 package.json scripts
- 启动失败 → 检查 start 命令

### 问题 2: 数据库迁移失败

**手动运行迁移**:
1. Railway 面板 → "Settings"
2. 点击 "Open Shell"
3. 运行：`npm run db:migrate`

### 问题 3: 502 Bad Gateway

**原因**: 服务未启动成功

**解决**:
1. 检查日志
2. 确认 PORT=3000
3. 重启服务（Railway 会自动重启）

---

## 💰 费用说明

**免费额度**:
- $5/月 信用额度
- 约 500 小时运行时间
- 足够个人项目/测试

**监控使用量**:
1. Railway 面板 → "Usage"
2. 查看当前消费
3. 设置预算提醒

**预估成本**: $0/月（在免费额度内）

---

## ✅ 完成检查清单

- [ ] GitHub 仓库已创建
- [ ] 代码已推送
- [ ] Railway 项目已创建
- [ ] PostgreSQL 已添加
- [ ] 环境变量已配置
- [ ] 部署成功
- [ ] 健康检查通过
- [ ] API 测试通过
- [ ] Skills 配置已更新

---

## 🎯 快速参考

**Railway 面板**: https://railway.app  
**GitHub 仓库**: https://github.com/YOUR_USERNAME/stigmergy-eb-edu  
**部署 URL**: https://YOUR_PROJECT.up.railway.app  

**关键文件**:
- `railway.json` - Railway 配置
- `nixpacks.toml` - 构建配置
- `.env.railway.example` - 环境变量示例

---

**部署指南版本**: v1.0  
**更新日期**: 2026-03-30  
**部署方式**: 网页部署（无需 CLI）  
**预计时间**: 10-15 分钟
