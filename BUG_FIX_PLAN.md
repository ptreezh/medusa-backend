# Bug 修复计划

**版本**: v2.0.2  
**创建日期**: 2026-03-15  
**优先级**: P0 安全问题优先修复

---

## P0 - 安全问题（必须修复）

### Bug 1: 缺少速率限制

**严重程度**: 🔴 高  
**影响**: 暴力破解、接口滥用  
**位置**: `src/routes/auth.ts`

#### 修复方案

1. 安装依赖
```bash
npm install express-rate-limit
```

2. 创建限流中间件
```typescript
// src/middleware/rateLimit.ts
import rateLimit from 'express-rate-limit';

// 登录限流
export const loginLimiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 分钟
  max: 5, // 每个 IP 最多 5 次尝试
  message: {
    success: false,
    error: '尝试次数过多，请稍后再试',
    code: 'AUTH_005',
  },
  standardHeaders: true,
  legacyHeaders: false,
});

// 注册限流
export const registerLimiter = rateLimit({
  windowMs: 60 * 60 * 1000, // 1 小时
  max: 10, // 每小时最多 10 次注册
  message: {
    success: false,
    error: '注册过于频繁，请稍后再试',
    code: 'AUTH_006',
  },
});

// 通用 API 限流
export const apiLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  max: 100,
  message: {
    success: false,
    error: '请求过于频繁',
    code: 'API_001',
  },
});
```

3. 应用到路由
```typescript
// src/routes/auth.ts
import { loginLimiter, registerLimiter } from '../middleware/rateLimit';

router.post('/login', loginLimiter, async (req, res) => {...});
router.post('/register', registerLimiter, async (req, res) => {...});
```

**预计时间**: 1 小时  
**状态**: 📋 待修复

---

### Bug 2: 拼音登录安全性不足

**严重程度**: 🔴 高  
**影响**: 学生账户可能被未授权访问  
**位置**: `src/routes/auth.ts:160-200`

#### 修复方案

1. 修改数据库 Schema，添加密码修改标记
```prisma
// prisma/schema.prisma
model User {
  // ... 现有字段
  hasChangedPassword Boolean @default(false)
  mustChangePassword Boolean @default(true)
}
```

2. 修改拼音登录逻辑
```typescript
// src/routes/auth.ts
router.post('/login-by-pinyin', async (req, res) => {
  // ... 验证和查找用户
  
  // 检查是否是首次登录
  if (user.hasChangedPassword === false) {
    return res.status(403).json({
      success: false,
      error: '首次登录需要修改密码',
      code: 'AUTH_004',
      mustChangePassword: true,
      tempToken: tempToken, // 临时 token，仅用于修改密码
    });
  }
  
  // 正常登录流程
  const token = jwt.sign({...}, JWT_SECRET, {...});
  res.json({ success: true, data: { token, user } });
});
```

3. 添加修改密码端点
```typescript
// src/routes/auth.ts
router.post('/change-password', authenticateToken, async (req, res) => {
  const { oldPassword, newPassword } = req.body;
  
  // 验证旧密码
  // 更新新密码
  // 标记已修改密码
});
```

**预计时间**: 2 小时  
**状态**: 📋 待修复

---

## P1 - 功能问题（应该修复）

### Bug 3: 审计日志缺失

**严重程度**: 🟡 中  
**影响**: 无法追踪登录行为，安全审计困难  
**位置**: 所有认证端点

#### 修复方案

1. 创建审计日志表
```prisma
// prisma/schema.prisma
model LoginLog {
  id        String   @id @default(uuid())
  userId    String
  username  String
  ip        String?
  userAgent String?
  success   Boolean
  reason    String?
  timestamp DateTime @default(now())
  
  @@index([userId])
  @@index([timestamp])
  @@map("login_logs")
}
```

2. 记录登录日志
```typescript
// src/routes/auth.ts
// 登录成功后
await prisma.loginLog.create({
  data: {
    userId: user.id,
    username: user.username,
    ip: req.ip,
    userAgent: req.get('user-agent'),
    success: true,
    timestamp: new Date(),
  },
});

// 登录失败
await prisma.loginLog.create({
  data: {
    username: req.body.username,
    ip: req.ip,
    userAgent: req.get('user-agent'),
    success: false,
    reason: '密码错误',
    timestamp: new Date(),
  },
});
```

**预计时间**: 2 小时  
**状态**: 📋 待修复

---

### Bug 4: 错误格式不统一

**严重程度**: 🟡 低  
**影响**: 前端处理困难，国际化困难  
**位置**: 所有 API 端点

#### 修复方案

创建统一的错误处理中间件
```typescript
// src/middleware/errorHandler.ts
import { Request, Response, NextFunction } from 'express';

export class AppError extends Error {
  code: string;
  status: number;
  
  constructor(message: string, code: string, status: number = 400) {
    super(message);
    this.code = code;
    this.status = status;
  }
}

export const errorHandler = (
  err: Error,
  req: Request,
  res: Response,
  next: NextFunction
) => {
  if (err instanceof AppError) {
    return res.status(err.status).json({
      success: false,
      error: err.message,
      code: err.code,
    });
  }
  
  // Prisma 错误
  if (err.name === 'PrismaClientKnownRequestError') {
    return res.status(400).json({
      success: false,
      error: '数据库操作失败',
      code: 'DB_001',
    });
  }
  
  // 默认错误
  console.error('Unhandled error:', err);
  return res.status(500).json({
    success: false,
    error: process.env.NODE_ENV === 'development' ? err.message : '服务器错误',
    code: 'SERVER_001',
  });
};
```

**预计时间**: 2 小时  
**状态**: 📋 待修复

---

## P2 - 代码质量（建议修复）

### Bug 5: 测试覆盖率不足

**严重程度**: 🟢 低  
**影响**: 代码质量无法保证  
**位置**: 全局

#### 修复方案

1. 配置覆盖率要求
```javascript
// jest.config.js
coverageThreshold: {
  global: {
    branches: 75,
    functions: 90,
    lines: 90,
    statements: 90,
  },
},
```

2. 添加覆盖率检查脚本
```json
// package.json
{
  "scripts": {
    "test:coverage": "jest --coverage",
    "test:ci": "jest --coverage --ci --maxWorkers=2"
  }
}
```

**预计时间**: 8 小时  
**状态**: 📋 待修复

---

## 修复优先级

| 优先级 | Bug | 影响 | 预计时间 | 计划版本 |
|--------|-----|------|---------|---------|
| P0 | 速率限制缺失 | 安全 | 1 小时 | v2.0.2 |
| P0 | 拼音登录安全 | 安全 | 2 小时 | v2.0.2 |
| P1 | 审计日志缺失 | 审计 | 2 小时 | v2.0.3 |
| P1 | 错误格式不统一 | 质量 | 2 小时 | v2.0.3 |
| P2 | 测试覆盖率不足 | 质量 | 8 小时 | v2.1.0 |

---

## 修复时间表

### 2026-03-16（今天）
- [ ] 修复速率限制（P0）
- [ ] 修复拼音登录安全（P0）
- [ ] 执行认证测试

### 2026-03-17
- [ ] 实施审计日志（P1）
- [ ] 统一错误格式（P1）
- [ ] 执行集成测试

### 2026-03-18
- [ ] 提升测试覆盖率（P2）
- [ ] 执行完整测试套件
- [ ] 准备 v2.0.2 发布

---

## 验证标准

### 速率限制验证
```bash
# 连续发送 6 次登录请求
for i in {1..6}; do
  curl -X POST http://localhost:3000/api/v1/auth/login \
    -H "Content-Type: application/json" \
    -d '{"username":"test","password":"wrong","schoolId":"school_001"}'
done

# 第 6 次应该返回 429 Too Many Requests
```

### 拼音登录安全验证
```bash
# 首次登录
curl -X POST http://localhost:3000/api/v1/auth/login-by-pinyin \
  -H "Content-Type: application/json" \
  -d '{"name":"张三","pinyin":"zhangsan","schoolId":"school_001"}'

# 应该返回 403 和 mustChangePassword: true
```

### 审计日志验证
```bash
# 登录后查看数据库
psql -U eb_edu -d eb_edu_db -c "SELECT * FROM login_logs ORDER BY timestamp DESC LIMIT 5;"

# 应该有两条记录（登录成功和失败）
```

---

**计划创建时间**: 2026-03-15 22:45  
**负责人**: 首席架构师  
**下次更新**: 2026-03-16
