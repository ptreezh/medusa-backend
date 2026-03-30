# 电商 AI 实训平台 - Medusa 后端部署与联调测试指南

**版本**: v1.0  
**创建日期**: 2026-03-31  
**目标**: 真实部署 medusa 后端，进行 Skills 联调测试

---

## 📋 部署环境要求

### 必需环境

| 环境 | 版本 | 用途 | 状态 |
|------|------|------|------|
| **Node.js** | >= 18.0.0 | 运行 Medusa 后端 | ⏳ 待检查 |
| **npm** | >= 9.0.0 | 包管理 | ⏳ 待检查 |
| **Python** | >= 3.10 | 运行 Skills | ✅ 已安装 (3.12) |

### 可选环境

| 环境 | 版本 | 用途 | 状态 |
|------|------|------|------|
| **PostgreSQL** | >= 13 | 生产数据库 | ⏳ 可选 |
| **Redis** | >= 6 | 缓存和队列 | ⏳ 可选 |
| **SQLite** | 内置 | 开发数据库 | ✅ 推荐（无需安装） |

---

## 🚀 快速部署（使用 SQLite）

### 步骤 1: 检查环境

```bash
# 检查 Node.js 版本
node --version

# 检查 npm 版本
npm --version

# 检查 Python 版本
python --version
```

### 步骤 2: 安装依赖

```bash
cd F:\aa\stigmergy-eb-edu\medusa-backend

# 安装 Node.js 依赖
npm install
```

### 步骤 3: 配置环境变量

```bash
# 复制环境配置
cp .env.example .env

# 编辑 .env 文件
# 设置数据库路径（使用 SQLite）
DATABASE_URL="file:./data/training.db"
```

### 步骤 4: 初始化数据库

```bash
# 创建数据目录
mkdir data

# 运行数据库迁移
npm run db:migrate

# 初始化示例数据
npm run db:seed
```

### 步骤 5: 启动后端服务

```bash
# 开发模式（热重载）
npm run dev

# 或生产模式
npm run build
npm start
```

### 步骤 6: 验证服务

```bash
# 检查 API 是否运行
curl http://localhost:9000/health

# 或在浏览器访问
http://localhost:9000/health
```

---

## 💾 免费部署空间推荐

### 1. Railway（推荐）

**特点**：
- ✅ 免费额度：$5/月
- ✅ 自动部署
- ✅ 支持 PostgreSQL
- ✅ 支持 Node.js

**部署步骤**：
1. 注册：https://railway.app
2. 创建新项目
3. 连接 GitHub 仓库
4. 配置环境变量
5. 自动部署

**链接**：https://railway.app

### 2. Render

**特点**：
- ✅ 免费额度：750 小时/月
- ✅ 支持 PostgreSQL
- ✅ 自动 HTTPS
- ✅ 支持 Docker

**部署步骤**：
1. 注册：https://render.com
2. 创建 Web Service
3. 连接 GitHub
4. 配置构建命令：`npm install && npm run build`
5. 配置启动命令：`npm start`

**链接**：https://render.com

### 3. Vercel

**特点**：
- ✅ 完全免费（个人项目）
- ✅ 自动部署
- ✅ 全球 CDN
- ⚠️ 不支持长时间运行的服务

**适用场景**：静态站点、Serverless 函数

**链接**：https://vercel.com

### 4. Netlify

**特点**：
- ✅ 完全免费（个人项目）
- ✅ 自动部署
- ✅ 支持 Serverless 函数
- ⚠️ 不支持长时间运行的服务

**链接**：https://netlify.com

### 5. Fly.io

**特点**：
- ✅ 免费额度：3 个共享 VM
- ✅ 支持 PostgreSQL
- ✅ 全球部署
- ⚠️ 需要信用卡验证

**链接**：https://fly.io

### 6. Oracle Cloud Always Free

**特点**：
- ✅ 永久免费
- ✅ 2 个 VM 实例
- ✅ 24GB 内存
- ✅ 4 个 ARM 核心
- ⚠️ 需要信用卡验证

**链接**：https://oracle.com/cloud/free

---

## 🔧 本地开发环境配置

### Windows 环境

**安装 Node.js**：
1. 下载：https://nodejs.org
2. 选择 LTS 版本（18.x 或 20.x）
3. 运行安装程序
4. 验证：`node --version`

**安装 Python**：
1. 下载：https://python.org
2. 选择 Python 3.10+
3. 安装时勾选 "Add to PATH"
4. 验证：`python --version`

**安装 Git**：
1. 下载：https://git-scm.com
2. 运行安装程序
3. 验证：`git --version`

### Linux 环境

```bash
# Ubuntu/Debian
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs
sudo apt-get install -y python3
sudo apt-get install -y git

# CentOS/RHEL
curl -fsSL https://rpm.nodesource.com/setup_18.x | sudo bash -
sudo yum install -y nodejs
sudo yum install -y python3
sudo yum install -y git
```

### macOS 环境

```bash
# 使用 Homebrew
brew install node@18
brew install python@3.10
brew install git
```

---

## 🧪 Skills 联调测试

### 测试准备

**1. 确保后端运行**：
```bash
cd F:\aa\stigmergy-eb-edu\medusa-backend
npm run dev
```

**2. 配置 Skills 连接**：
```bash
# 编辑 skill 配置文件
# 设置 MEDUSA_API_URL=http://localhost:9000
```

### 测试用例

#### 测试 1: 查看商品列表

```bash
cd F:\aa\stigmergy-eb-edu\skills\eb-edu\teacher\medusa-list-products

# 运行 Skill
python skill.py

# 预期输出：
# ✅ 商品列表
# 1. 商品 A - ¥199
# 2. 商品 B - ¥299
# ...
```

#### 测试 2: 创建商品

```bash
cd F:\aa\stigmergy-eb-edu\teacher\medusa-create-product

# 运行 Skill
python skill.py --title "测试商品" --price 199 --description "测试描述"

# 预期输出：
# ✅ 商品创建成功
# 商品 ID: prod_xxx
```

#### 测试 3: 查看订单

```bash
cd F:\aa\stigmergy-eb-edu\teacher\medusa-list-orders

# 运行 Skill
python skill.py

# 预期输出：
# ✅ 订单列表
# 1. 订单 ORD-001 - ¥399
# 2. 订单 ORD-002 - ¥599
# ...
```

### 批量测试脚本

```bash
cd F:\aa\stigmergy-eb-edu\skills\eb-edu

# 运行批量测试
python verify_all_skills.py
```

---

## 🐛 常见问题

### 问题 1: npm install 失败

**症状**：
```
npm ERR! network timeout
```

**解决**：
```bash
# 切换淘宝镜像
npm config set registry https://registry.npmmirror.com

# 重新安装
npm install
```

### 问题 2: 数据库迁移失败

**症状**：
```
Error: Can't connect to database
```

**解决**：
```bash
# 检查数据库配置
cat .env | grep DATABASE_URL

# 创建数据目录
mkdir data

# 重新迁移
npm run db:migrate
```

### 问题 3: 端口被占用

**症状**：
```
Error: listen EADDRINUSE: address already in use :::9000
```

**解决**：
```bash
# Windows: 查找占用端口的进程
netstat -ano | findstr :9000

# 杀死进程
taskkill /F /PID <PID>

# 或修改端口
# 编辑 .env，设置 PORT=9001
```

### 问题 4: Python Skills 无法连接后端

**症状**：
```
Connection refused: localhost:9000
```

**解决**：
```bash
# 确保后端已启动
npm run dev

# 检查 API URL 配置
# 在 skill.py 中设置正确的 API_BASE_URL
```

---

## 📊 测试检查清单

### 部署检查

- [ ] Node.js >= 18.0.0 已安装
- [ ] npm >= 9.0.0 已安装
- [ ] Python >= 3.10 已安装
- [ ] 依赖已安装（npm install）
- [ ] .env 配置正确
- [ ] 数据库已初始化
- [ ] 后端服务已启动
- [ ] API 可访问（http://localhost:9000/health）

### Skills 联调检查

- [ ] medusa-list-products 可运行
- [ ] medusa-create-product 可运行
- [ ] medusa-list-orders 可运行
- [ ] medusa-create-order 可运行
- [ ] medusa-create-customer 可运行
- [ ] train-product-listing 可运行
- [ ] train-order-processing 可运行
- [ ] train-customer-service 可运行

### 功能检查

- [ ] 商品 CRUD 操作正常
- [ ] 订单 CRUD 操作正常
- [ ] 客户 CRUD 操作正常
- [ ] 库存管理正常
- [ ] 支付配置正常
- [ ] 物流管理正常
- [ ] 数据分析正常

---

## 📝 部署日志模板

```markdown
# 部署日志

**部署日期**: 2026-03-31
**部署环境**: [本地/云服务器]
**部署人员**: [姓名]

## 环境检查

- [ ] Node.js: v18.x.x
- [ ] npm: v9.x.x
- [ ] Python: v3.10.x

## 部署步骤

1. [ ] 克隆仓库
2. [ ] 安装依赖
3. [ ] 配置环境变量
4. [ ] 初始化数据库
5. [ ] 启动服务
6. [ ] 验证 API

## 测试结果

- [ ] /health 接口正常
- [ ] 商品列表正常
- [ ] 创建商品正常
- [ ] 订单列表正常
- [ ] Skills 联调正常

## 问题记录

[记录遇到的问题和解决方案]

## 备注

[其他需要说明的信息]
```

---

**部署指南版本**: v1.0  
**创建日期**: 2026-03-31  
**维护者**: 电商 AI 实训平台运维团队  
**状态**: ⏳ 待部署验证
