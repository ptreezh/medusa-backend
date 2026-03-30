# QWEN.md - 电商 AI 实训平台开发指南

## 项目概述

**stigmergy-eb-edu** 是基于 Stigmergy 跨 CLI 协作框架的电子商务专业 AI 实训平台，为高职院校培养"AI 时代电商运营人才"提供智能化解决方案。

### 核心特性

- 🤖 **AI 智能教学**：利用 qwen、codebuddy、claude 等 CLI 内置 LLM，提供个性化学习路径
- 🛒 **电商全流程覆盖**：从商品上架到订单处理，从数据分析到营销推广
- 🌐 **跨境电商支持**：多语言、多货币、国际物流、海外营销
- 📚 **15 个核心技能**：已完成内容质量优化，建立统一质量标准
- 🎯 **四阶段教学法**：理论讲解→实践操作→项目实践→反思提升
- 💻 **开源技术栈**：基于 Medusa 开源电商平台，无授权费用

### 技术架构

```
┌─────────────────────────────────────────────────────────────────┐
│                    电子商务专业实训平台                           │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐  ┌─────────────────┐  ┌────────────────┐ │
│  │   店铺运营      │  │   数据运营      │  │  跨境电商      │ │
│  │  Store Ops      │  │   Data Ops      │  │  Cross-Border  │ │
│  └────────┬────────┘  └────────┬────────┘  └───────┬────────┘ │
│           │                    │                    │          │
│           └────────────────────┼────────────────────┘          │
│                                ▼                               │
│                    ┌─────────────────────┐                    │
│                    │   Medusa 电商平台    │                    │
│                    │  (开源电商基座)     │                    │
│                    └─────────────────────┘                    │
└─────────────────────────────────────────────────────────────────┘
```

## 项目结构

```
stigmergy-eb-edu/
├── README.md                          # 项目说明
├── ARCHITECTURE.md                    # 架构设计
├── DEPLOYMENT.md                      # 部署指南
├── COURSEWARE_DESIGN.md               # 课件设计标准
├── LEARNING_PATH.md                   # 学习路径体系
├── STRATEGIC_EVOLUTION_PLAN.md        # 战略规划
├── feature_list.json                  # 功能清单
├── task_plan.md                       # 任务计划
├── progress.md                        # 进度日志
├── findings.md                        # 研究发现
│
├── skills/                            # AI 技能系统（15 个技能已完成优化）
│   ├── ai-customer-service/           # AI 客户服务技能
│   ├── ai-marketing-operation/        # AI 智能营销技能
│   ├── cross-border-logistics/        # 跨境物流管理技能
│   ├── cross-border-operation/        # 跨境电商运营技能
│   ├── e-commerce-scraper/            # 电商数据爬虫技能
│   ├── evolution/                     # 自动化进化系统
│   ├── live-streaming-ecommerce/      # 直播电商运营技能
│   ├── medusa-data-operation/         # Medusa 数据运营技能
│   ├── medusa-ecommerce-training/     # 电商实战培训技能
│   ├── medusa-marketing/              # Medusa 网络营销技能
│   ├── medusa-store-operation/        # Medusa 店铺运营技能
│   ├── private-traffic-operation/     # 私域流量运营技能
│   ├── social-commerce-operation/     # 社交电商运营技能
│   ├── SKILL_QUALITY_STANDARD.md      # 技能质量标准规范
│   └── SKILL_INTEGRATION_AND_ECOSYSTEM.md  # 技能整合与生态系统
│
├── curriculum-packages/               # 课程体系
│   ├── foundation/                    # 基础课程
│   │   └── ecommerce-basics/          # 电商基础
│   ├── practical/                     # 实践课程
│   │   ├── advanced-practice/         # 进阶实践
│   │   ├── data-operation/            # 数据运营
│   │   ├── live-streaming-ecommerce/  # 直播电商
│   │   ├── private-traffic-operation/ # 私域流量
│   │   ├── short-video-operation/     # 短视频运营
│   │   ├── smart-customer-service/    # 智能客服
│   │   ├── social-commerce-operation/ # 社交电商
│   │   ├── store-operation/           # 店铺运营
│   │   ├── user-operation/            # 用户运营
│   │   └── visual-design/             # 视觉设计
│   ├── professional/                  # 专业课程
│   └── cases/                         # 案例库
│
├── courseware/                        # 课件资源（与 skills 对应）
│   └── [各技能课件目录]
│
├── deployment/                        # 部署配置
│   ├── docker/                        # Docker 配置
│   └── kubernetes/                    # K8s 配置
│
├── scripts/                           # 部署脚本
└── tests/                             # 测试用例
```

## 技能体系（15 个核心技能）

### 核心基础技能

| 技能名称 | 功能描述 | 状态 |
|---------|---------|------|
| **medusa-store-operation** | Medusa 店铺运营技能 | ✅ 已优化 |
| **medusa-data-operation** | Medusa 数据运营技能 | ✅ 已优化 |
| **e-commerce-scraper** | 电商数据爬虫技能 | ✅ 已优化 |

### 专业运营技能

| 技能名称 | 功能描述 | 状态 |
|---------|---------|------|
| **ai-marketing-operation** | AI 智能营销技能 | ✅ 已优化 |
| **cross-border-operation** | 跨境电商运营技能 | ✅ 已优化 |
| **live-streaming-ecommerce** | 直播电商运营技能 | ✅ 已优化 |
| **private-traffic-operation** | 私域流量运营技能 | ✅ 已优化 |
| **social-commerce-operation** | 社交电商运营技能 | ✅ 已优化 |

### 数据分析技能

| 技能名称 | 功能描述 | 状态 |
|---------|---------|------|
| **medusa-ecommerce-training** | 电商实战培训技能 | ✅ 已优化 |

### 系统管理技能

| 技能名称 | 功能描述 | 状态 |
|---------|---------|------|
| **cross-border-logistics** | 跨境物流管理技能 | ✅ 已优化 |
| **evolution** | 自动化进化系统 | ✅ 已优化 |

### 网络营销技能

| 技能名称 | 功能描述 | 状态 |
|---------|---------|------|
| **medusa-marketing** | Medusa 网络营销技能 | ✅ 已优化 |

### 其他技能

| 技能名称 | 功能描述 | 状态 |
|---------|---------|------|
| **ai-customer-service** | AI 客户服务技能 | ✅ 已优化 |

## 开发指南

### 前置要求

- **stigmergy** ≥ 1.6.5
- **CLI 工具**：qwen, codebuddy, claude, iflow
- **Python** ≥ 3.10
- **Node.js** ≥ 18（用于 Medusa 和 stigmergy）
- **PostgreSQL** ≥ 13（数据库）
- **Redis** ≥ 6（缓存和队列）

### 环境配置

```bash
# 克隆项目
git clone https://github.com/stigmergy/stigmergy-eb-edu.git
cd stigmergy-eb-edu

# 安装 Python 依赖
pip install -r requirements.txt

# 安装 Node.js 依赖（Medusa）
npm install

# 配置环境变量
cp .env.example .env
# 编辑.env 文件，设置数据库连接、Redis 连接、API 密钥等
```

### 数据库初始化

```bash
# 创建数据库
createdb medusa_edu

# 运行数据库迁移
npm run migrate

# 初始化数据
npm run seed
```

### 启动服务

```bash
# 启动 Medusa 后端
npm run start

# 启动管理后台
npm run start:admin

# 启动前端
npm run start:frontend

# 启动技能服务
python scripts/start_skills.py
```

### 验证安装

```bash
# 检查 API 服务
curl http://localhost:9000/health

# 检查管理后台
open http://localhost:7000

# 检查前端
open http://localhost:3000
```

## 测试命令

### 单元测试（Jest）

```bash
cd medusa-backend

# 运行所有测试
npm test

# 运行单个测试文件
npm test -- tests/auth.test.ts

# 运行匹配模式的测试
npm test -- --testPathPattern=auth

# 监听模式
npm run test:watch

# 生成覆盖率报告
npm run test:coverage
```

### E2E 测试（Playwright）

```bash
# 运行 E2E 测试
npm run test:e2e

# 运行带 UI 的 E2E 测试
npm run test:e2e:ui

# 查看测试报告
npm run test:e2e:report
```

### Python 技能测试

```bash
# 运行技能测试
pytest tests/test_skill.py -v

# 运行特定测试函数
pytest tests/test_skill.py::test_function_name -v
```

## 代码风格指南

### TypeScript 规范

#### 导入（按字母顺序，内部模块使用绝对路径）

```typescript
import { Router } from 'express'
import { body, validationResult } from 'express-validator'
import jwt from 'jsonwebtoken'

import { StudentService } from '../database/services'
import { authenticateToken } from '../middleware/auth'
```

#### 命名约定

- **类/类型**: `PascalCase` (如 `StudentService`, `AuthRouter`)
- **函数/方法**: `camelCase` (如 `findByUsername`, `createUser`)
- **变量**: `camelCase` (如 `studentId`, `token`)
- **常量**: `UPPER_SNAKE_CASE` (如 `JWT_SECRET`, `MAX_LOGIN_ATTEMPTS`)
- **文件**: `kebab-case` (如 `auth.routes.ts`, `student.service.ts`)
- **私有方法**: 前缀 `_` (如 `_validateInput`)

#### Express 路由模式

```typescript
import { Router } from 'express'
import { body, validationResult } from 'express-validator'

const router = Router()

router.post('/endpoint',
  body('field').isLength({ min: 1 }).withMessage('错误信息'),
  async (req, res) => {
    try {
      const errors = validationResult(req)
      if (!errors.isEmpty()) {
        return res.status(400).json({ 
          success: false, 
          errors: errors.array() 
        })
      }
      
      const result = await someAsyncOperation(req.body)
      
      res.json({ success: true, data: result })
    } catch (error: any) {
      res.status(500).json({ 
        success: false, 
        error: error.message || '操作失败' 
      })
    }
  }
)

export default router
```

#### 服务层模式

```typescript
export const StudentService = {
  create: async (data: CreateStudentInput): Promise<Student> => {
    const hashedPassword = await bcrypt.hash(data.password, 10)
    // ... 数据库操作
  },

  findByUsername: (username: string): Student | undefined => {
    return db.prepare('SELECT * FROM students WHERE username = ?')
      .get(username)
  }
}
```

### 错误处理

- 在异步路由处理器中使用 try-catch
- 返回一致的 JSON 结构：`{ success: boolean, data?: any, error?: string }`
- 使用合适的 HTTP 状态码 (200, 201, 400, 401, 403, 404, 500)
- 提供有意义的中文错误信息

```typescript
try {
  const user = await UserService.findById(id)
  if (!user) {
    return res.status(404).json({ success: false, error: '用户不存在' })
  }
  res.json({ success: true, data: user })
} catch (error: any) {
  console.error('Error:', error)
  res.status(500).json({ success: false, error: '服务器错误' })
}
```

### 数据库规范（SQLite/better-sqlite3）

- 使用预编译语句和参数化查询
- 禁止直接将用户输入插入 SQL

```typescript
// 正确
db.prepare('SELECT * FROM students WHERE username = ?').get(username)

// 错误 - SQL 注入风险
db.prepare(`SELECT * FROM students WHERE username = '${username}'`)
```

## 添加新技能

### 1. 创建技能目录

```bash
mkdir -p skills/new-skill-name
cd skills/new-skill-name
```

### 2. 创建技能配置文件

```json
{
  "name": "new-skill-name",
  "version": "1.0.0",
  "description": "技能描述",
  "author": "你的名字",
  "category": "ecommerce",
  "tags": ["电商", "实训", "技能"]
}
```

### 3. 编写技能文档

按照 `SKILL_QUALITY_STANDARD.md` 的标准编写：

```markdown
# 技能名称

## 概述
详细描述技能的功能和使用场景

## 核心能力
列出技能培养的核心能力

## 技术架构
说明技术实现架构

## 学习目标
明确学习完成后应掌握的技能

## 课程模块
详细的课程模块设计

## 教学体系
四阶段渐进式教学法设计

## 评估标准
技能评估和认证标准

## 示例代码
提供完整的代码示例
```

### 4. 测试技能

```bash
# 运行技能测试
python tests/test_new_skill.py

# 验证技能功能
stigmergy skill test new-skill-name
```

## 添加新课程

### 1. 创建课程目录

```bash
mkdir -p curriculum-packages/new-course
cd curriculum-packages/new-course
```

### 2. 创建课程大纲

```markdown
# 课程名称

## 课程目标
- 目标 1
- 目标 2
- 目标 3

## 课程内容
- 模块 1：内容描述
- 模块 2：内容描述
- 模块 3：内容描述

## 学时安排
- 理论：X 学时
- 实践：Y 学时
- 考核：Z 学时

## 考核方式
- 平时成绩：30%
- 实践项目：40%
- 期末考试：30%
```

### 3. 创建教学资源

```bash
# 创建课件目录
mkdir slides exercises assessments

# 添加 PPT 课件（遵循 COURSEWARE_DESIGN.md 标准）
# 添加练习题目
# 添加考核试卷
```

## 关键文件

### 配置文件

- **`.env`** - 环境变量配置（JWT_SECRET、数据库连接等）
- **`package.json`** - Node.js 依赖和脚本
- **`requirements.txt`** - Python 依赖
- **`tsconfig.json`** - TypeScript 配置

### 核心文档

- **`README.md`** - 项目说明
- **`ARCHITECTURE.md`** - 架构设计
- **`DEPLOYMENT.md`** - 部署指南
- **`LEARNING_PATH.md`** - 学习路径体系
- **`COURSEWARE_DESIGN.md`** - 课件设计标准
- **`SKILL_QUALITY_STANDARD.md`** - 技能质量标准
- **`SKILL_INTEGRATION_AND_ECOSYSTEM.md`** - 技能整合与生态系统

### 数据库

- **`medusa-backend/src/database/db.ts`** - SQLite 连接配置
- **`medusa-backend/src/database/services/`** - 数据库服务层

### 认证

- **`medusa-backend/src/middleware/auth.ts`** - JWT 验证中间件

## 环境变量配置

```bash
# 核心环境变量
DATABASE_URL=postgres://username:password@host:port/database
REDIS_URL=redis://host:port
NODE_ENV=production|development
PORT=9000

# 安全配置
JWT_SECRET=your-jwt-secret-key
COOKIE_SECRET=your-cookie-secret-key
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=admin_password

# 邮件配置
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=noreply@example.com
```

## 进度状态

### 已完成功能 ✅

#### 内容质量优化（100% 完成）
- [x] **15 个技能文档全面优化**：所有技能目录的 README.md 文档已重写
- [x] **技能质量标准规范**：创建了 SKILL_QUALITY_STANDARD.md
- [x] **技能整合生态系统**：创建了 SKILL_INTEGRATION_AND_ECOSYSTEM.md
- [x] **示例代码补充**：为关键技能创建了完整的示例代码
- [x] **教学体系完善**：建立了四阶段渐进式教学法
- [x] **评估认证体系**：建立了完整的技能评估和认证标准

#### 项目基础功能 ✅
- [x] 项目架构设计
- [x] 技术选型确定
- [x] 多高校管理方案
- [x] 技能考核评估标准
- [x] 课程体系规划

### 进行中功能 🚧
- [ ] **项目总体 README 更新**：正在更新以反映最新优化成果
- [ ] **部署文档完善**：需要更新 DEPLOYMENT.md 文档
- [ ] **技能验证测试**：需要验证所有优化后的技能文档

### 待完成功能 📋
- [ ] Medusa 平台集成实现
- [ ] 多高校管理模块开发
- [ ] 学生店铺批量创建
- [ ] 实训任务布置系统
- [ ] 成绩管理模块
- [ ] 测试用例编写
- [ ] 性能优化和监控

## 常见问题

### 数据库连接失败

```bash
# 检查 PostgreSQL 服务状态
sudo systemctl status postgresql

# 检查连接
psql -h localhost -U medusa -d medusa_edu

# 检查防火墙
sudo ufw status
sudo ufw allow 5432/tcp
```

### Redis 连接失败

```bash
# 检查 Redis 服务状态
sudo systemctl status redis

# 测试 Redis 连接
redis-cli ping

# 检查配置
cat /etc/redis/redis.conf | grep bind
```

### Node.js 应用启动失败

```bash
# 检查端口占用
netstat -tulpn | grep :9000

# 检查依赖
npm list --depth=0

# 清理并重新安装
rm -rf node_modules package-lock.json
npm install
```

### Docker 容器启动失败

```bash
# 查看容器日志
docker logs medusa-container

# 检查容器状态
docker ps -a

# 重启容器
docker-compose restart medusa
```

## 贡献指南

### 报告问题
1. 在 GitHub Issues 中创建新问题
2. 描述问题的详细情况
3. 提供复现步骤和环境信息
4. 添加相关截图或日志

### 提交代码
1. Fork 项目仓库
2. 创建功能分支
3. 提交代码更改
4. 创建 Pull Request
5. 等待代码审查

### 开发规范
1. **代码规范**：遵循项目代码规范
2. **文档要求**：所有功能必须有文档
3. **测试要求**：关键功能必须有测试
4. **提交信息**：使用规范的提交信息格式

## 联系方式

- **项目主页**：https://github.com/stigmergy/stigmergy-eb-edu
- **问题反馈**：https://github.com/stigmergy/stigmergy-eb-edu/issues
- **文档网站**：https://stigmergy-eb-edu.readthedocs.io/

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 致谢

感谢以下开源项目和工具：
- [Medusa](https://medusajs.com/) - 开源电商平台
- [Stigmergy](https://github.com/stigmergy) - 跨 CLI 协作框架
- [Qwen](https://github.com/QwenLM) - AI CLI 工具
- [Codebuddy](https://github.com/codebuddy) - 代码助手

---

**版本**：2.0.0（内容质量优化版）
**更新日期**：2026 年 3 月 15 日
**状态**：内容质量优化完成，开发中
