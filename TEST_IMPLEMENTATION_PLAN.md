# 测试实施计划

**版本**: v2.0.2  
**创建日期**: 2026-03-15  
**目标**: 实现 100% 核心功能测试覆盖

---

## 测试文件结构

```
medusa-backend/tests/
├── setup.ts                    # 全局测试配置 ✅
├── index.test.ts               # 基础测试 ✅
├── api.test.ts                 # API 测试 ✅
├── unit/                       # 单元测试
│   ├── auth.test.ts            # 认证测试（待创建）
│   ├── schools.test.ts         # 学校管理测试（待创建）
│   ├── classes.test.ts         # 班级管理测试（待创建）
│   ├── users.test.ts           # 用户管理测试（待创建）
│   └── middleware.test.ts      # 中间件测试（待创建）
├── integration/                # 集成测试
│   ├── school-onboarding.test.ts   # 学校入驻流程（待创建）
│   ├── student-import.test.ts      # 学生导入流程（待创建）
│   ├── class-management.test.ts    # 班级管理流程（待创建）
│   └── permission.test.ts          # 权限验证流程（待创建）
├── e2e/                        # E2E 测试
│   ├── admin-workflow.test.ts      # 管理员工作流（待创建）
│   ├── teacher-workflow.test.ts    # 教师工作流（待创建）
│   └── student-workflow.test.ts    # 学生工作流（待创建）
└── fixtures/                   # 测试数据
    ├── users.ts                # 用户测试数据（待创建）
    ├── schools.ts              # 学校测试数据（待创建）
    ├── classes.ts              # 班级测试数据（待创建）
    └── excel-files/            # Excel 测试文件（待创建）
```

---

## 实施优先级

### Phase 1: 单元测试（2026-03-16 至 2026-03-18）

**目标**: 核心业务逻辑 100% 覆盖

| 文件 | 测试用例数 | 预计时间 | 状态 |
|------|-----------|---------|------|
| auth.test.ts | 15 | 4 小时 | 📋 待创建 |
| schools.test.ts | 12 | 3 小时 | 📋 待创建 |
| classes.test.ts | 15 | 4 小时 | 📋 待创建 |
| users.test.ts | 20 | 5 小时 | 📋 待创建 |
| middleware.test.ts | 12 | 3 小时 | 📋 待创建 |

**小计**: 74 个测试用例，19 小时

### Phase 2: 集成测试（2026-03-19 至 2026-03-22）

**目标**: 核心业务流程 100% 覆盖

| 文件 | 测试用例数 | 预计时间 | 状态 |
|------|-----------|---------|------|
| school-onboarding.test.ts | 5 | 4 小时 | 📋 待创建 |
| student-import.test.ts | 8 | 6 小时 | 📋 待创建 |
| class-management.test.ts | 6 | 4 小时 | 📋 待创建 |
| permission.test.ts | 10 | 6 小时 | 📋 待创建 |

**小计**: 29 个测试用例，20 小时

### Phase 3: E2E 测试（2026-03-23 至 2026-03-26）

**目标**: 用户场景 100% 覆盖

| 文件 | 测试用例数 | 预计时间 | 状态 |
|------|-----------|---------|------|
| admin-workflow.test.ts | 8 | 8 小时 | 📋 待创建 |
| teacher-workflow.test.ts | 10 | 8 小时 | 📋 待创建 |
| student-workflow.test.ts | 10 | 8 小时 | 📋 待创建 |

**小计**: 28 个测试用例，24 小时

### Phase 4: 性能和边界测试（2026-03-27 至 2026-03-29）

**目标**: 边界条件和性能指标达标

| 文件 | 测试用例数 | 预计时间 | 状态 |
|------|-----------|---------|------|
| boundary.test.ts | 15 | 6 小时 | 📋 待创建 |
| error-handling.test.ts | 12 | 6 小时 | 📋 待创建 |
| performance.test.ts | 8 | 8 小时 | 📋 待创建 |

**小计**: 35 个测试用例，20 小时

---

## 测试数据准备

### 测试数据库

```typescript
// 每个测试使用独立数据库
testDb: eb_edu_test_${Date.now()}

// 测试后自动清理
afterEach(async () => {
  await prisma.$executeRaw`DROP SCHEMA public CASCADE`;
  await prisma.$executeRaw`CREATE SCHEMA public`;
  await prisma.$executeRaw`GRANT ALL ON SCHEMA public TO eb_edu`;
});
```

### 测试数据工厂

```typescript
// tests/fixtures/users.ts
export const userFactory = {
  admin: () => ({
    username: `admin_${Date.now()}`,
    password: 'Admin@123',
    name: '测试管理员',
    role: 'ADMIN' as const,
    schoolId: 'school_001',
  }),
  schoolAdmin: (schoolId: string) => ({
    username: `school_admin_${Date.now()}`,
    password: 'SchoolAdmin@123',
    name: '学校管理员',
    role: 'SCHOOL_ADMIN' as const,
    schoolId,
  }),
  teacher: (schoolId: string) => ({
    username: `teacher_${Date.now()}`,
    password: 'Teacher@123',
    name: '张老师',
    role: 'TEACHER' as const,
    schoolId,
  }),
  student: (schoolId: string) => ({
    username: `student_${Date.now()}`,
    password: 'Student@123',
    name: '李学生',
    pinyin: 'lixuesheng',
    role: 'STUDENT' as const,
    schoolId,
  }),
};
```

---

## 测试执行命令

```bash
# 运行所有测试
npm test

# 运行单元测试
npm test -- --testPathPattern=tests/unit

# 运行集成测试
npm test -- --testPathPattern=tests/integration

# 运行 E2E 测试
npm run test:e2e

# 运行特定测试文件
npm test -- tests/unit/auth.test.ts

# 运行并生成覆盖率报告
npm test -- --coverage

# 监听模式
npm run test:watch
```

---

## 测试环境配置

### 环境变量

```bash
# .env.test
DATABASE_URL=postgres://eb_edu:eb_edu_password@localhost:5432/eb_edu_test
REDIS_URL=redis://localhost:6379
JWT_SECRET=test-jwt-secret
NODE_ENV=test
PORT=3001
LOG_LEVEL=error
```

### Jest 配置

```javascript
// jest.config.js
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'node',
  roots: ['<rootDir>/src', '<rootDir>/tests'],
  testMatch: [
    '**/__tests__/**/*.ts',
    '**/?(*.)+(spec|test).ts'
  ],
  transform: {
    '^.+\\.ts$': 'ts-jest',
  },
  collectCoverageFrom: [
    'src/**/*.ts',
    '!src/**/*.d.ts',
    '!src/**/*.enum.ts',
  ],
  coverageThreshold: {
    global: {
      branches: 75,
      functions: 90,
      lines: 90,
      statements: 90,
    },
  },
  setupFilesAfterEnv: ['./tests/setup.ts'],
  testTimeout: 30000,
  maxWorkers: '50%',
};
```

---

## 质量门禁

### 覆盖率要求

| 指标 | 目标值 | 门禁 |
|------|--------|------|
| 语句覆盖率 | ≥90% | CI 失败 |
| 分支覆盖率 | ≥75% | CI 失败 |
| 函数覆盖率 | ≥90% | CI 失败 |
| 行覆盖率 | ≥90% | CI 失败 |

### 性能要求

| 指标 | 目标值 | 门禁 |
|------|--------|------|
| 单元测试执行时间 | <5 分钟 | 警告 |
| 集成测试执行时间 | <10 分钟 | 警告 |
| E2E 测试执行时间 | <15 分钟 | 警告 |
| 总测试执行时间 | <30 分钟 | CI 失败 |

---

## CI/CD 集成

### GitHub Actions

```yaml
# .github/workflows/test.yml
name: Tests

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest

    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_USER: eb_edu
          POSTGRES_PASSWORD: eb_edu_password
          POSTGRES_DB: eb_edu_test
        ports:
          - 5432:5432
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5

      redis:
        image: redis:7-alpine
        ports:
          - 6379:6379
        options: >-
          --health-cmd "redis-cli ping"
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5

    steps:
      - uses: actions/checkout@v3

      - name: Setup Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
          cache: 'npm'
          cache-dependency-path: medusa-backend/package-lock.json

      - name: Install dependencies
        working-directory: ./medusa-backend
        run: npm ci

      - name: Run linter
        working-directory: ./medusa-backend
        run: npm run lint

      - name: Run unit tests
        working-directory: ./medusa-backend
        run: npm test -- --testPathPattern=tests/unit --coverage

      - name: Run integration tests
        working-directory: ./medusa-backend
        run: npm test -- --testPathPattern=tests/integration

      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          files: ./medusa-backend/coverage/coverage.json
          flags: backend
```

---

## 进度跟踪

### 测试用例统计

| 类别 | 已创建 | 待创建 | 总计 | 完成率 |
|------|--------|--------|------|--------|
| 单元测试 | 9 | 65 | 74 | 12% |
| 集成测试 | 0 | 29 | 29 | 0% |
| E2E 测试 | 3 | 25 | 28 | 11% |
| 性能测试 | 0 | 35 | 35 | 0% |
| **总计** | **12** | **154** | **166** | **7%** |

### 每日更新

| 日期 | 创建文件 | 测试用例 | 累计覆盖 |
|------|---------|---------|---------|
| 2026-03-15 | api.test.ts | 9 | 7% |
| 2026-03-16 | - | - | - |

---

## 风险和缓解

### 风险 1: 数据库依赖

**风险**: 测试需要 PostgreSQL 和 Redis

**缓解**:
- 提供 Docker Compose 测试环境
- 使用内存数据库进行单元测试
- CI 环境自动配置数据库

### 风险 2: 测试执行时间

**风险**: 测试数量增加导致执行时间过长

**缓解**:
- 并行执行测试
- 测试分片
- 优化测试数据准备

### 风险 3: 测试维护成本

**风险**: 代码变更导致测试失效

**缓解**:
- 使用测试数据工厂
- 避免硬编码
- 定期审查和更新测试

---

**文档版本**: v1.0  
**创建日期**: 2026-03-15  
**维护者**: 首席架构师  
**下次更新**: 2026-03-16
