# 电商 AI 实训平台 - 完整测试用例设计

**版本**: v2.0.1  
**创建日期**: 2026-03-15  
**测试策略**: 基于真实用户角色和业务流程

---

## 测试策略

### 测试层次

```
┌─────────────────────────────────────────────────────────────┐
│                    E2E 测试 (Playwright)                     │
│              完整业务流程测试（从用户视角）                   │
├─────────────────────────────────────────────────────────────┤
│                    集成测试 (Supertest)                      │
│              API 接口测试（多接口协作场景）                   │
├─────────────────────────────────────────────────────────────┤
│                    单元测试 (Jest)                           │
│              函数/方法级别测试（单一功能验证）                │
└─────────────────────────────────────────────────────────────┘
```

### 测试覆盖目标

| 测试类型 | 覆盖率目标 | 优先级 |
|---------|-----------|--------|
| 核心业务流程 | 100% | P0 |
| API 端点 | 100% | P0 |
| 边界条件 | 95% | P1 |
| 异常处理 | 95% | P1 |
| 权限控制 | 100% | P0 |

---

## 用户角色定义

### 角色 1: 超级管理员 (ADMIN)

**职责**: 平台管理、学校入驻、系统配置

**典型场景**:
1. 创建学校账号
2. 查看平台统计数据
3. 管理所有学校
4. 配置系统参数

**测试用例**:
- TC-ADMIN-001: 创建新学校
- TC-ADMIN-002: 查看学校列表
- TC-ADMIN-003: 禁用违规学校
- TC-ADMIN-004: 查看平台统计

### 角色 2: 学校管理员 (SCHOOL_ADMIN)

**职责**: 本校管理、教师管理、班级管理

**典型场景**:
1. 创建教师账号
2. 创建班级
3. 导入学生数据
4. 查看本校统计

**测试用例**:
- TC-SADMIN-001: 创建教师账号
- TC-SADMIN-002: 创建班级
- TC-SADMIN-003: Excel 导入学生
- TC-SADMIN-004: 查看本校统计
- TC-SADMIN-005: 管理教师账号

### 角色 3: 教师 (TEACHER)

**职责**: 班级管理、学生指导、成绩管理

**典型场景**:
1. 查看所教班级
2. 添加学生到班级
3. 布置实训任务
4. 查看学生成绩
5. 导出成绩报表

**测试用例**:
- TC-TEACHER-001: 查看班级列表
- TC-TEACHER-002: 添加学生到班级
- TC-TEACHER-003: 查看学生实训进度
- TC-TEACHER-004: 导出成绩报表
- TC-TEACHER-005: 管理班级信息

### 角色 4: 学生 (STUDENT)

**职责**: 完成实训任务、学习技能

**典型场景**:
1. 登录系统（姓名 + 拼音）
2. 查看个人信息
3. 查看班级信息
4. 完成实训任务
5. 查看成绩

**测试用例**:
- TC-STUDENT-001: 拼音登录
- TC-STUDENT-002: 查看个人信息
- TC-STUDENT-003: 查看班级
- TC-STUDENT-004: 查看实训任务
- TC-STUDENT-005: 查看成绩

---

## 单元测试用例

### 认证模块 (auth.test.ts)

#### 用户注册

```typescript
describe('用户注册', () => {
  test('TC-AUTH-001: 应成功注册新用户', async () => {
    // 前置条件：无
    // 测试步骤：提供完整的注册信息
    // 预期结果：返回用户信息，不包含密码
  });

  test('TC-AUTH-002: 用户名已存在应返回错误', async () => {
    // 前置条件：已存在相同用户名的用户
    // 测试步骤：使用已存在的用户名注册
    // 预期结果：返回 409，错误码 USER_002
  });

  test('TC-AUTH-003: 密码长度不足应返回错误', async () => {
    // 前置条件：无
    // 测试步骤：密码长度小于 6
    // 预期结果：返回 400，包含验证错误
  });

  test('TC-AUTH-004: 角色不合法应返回错误', async () => {
    // 前置条件：无
    // 测试步骤：使用无效的角色值
    // 预期结果：返回 400，包含验证错误
  });

  test('TC-AUTH-005: 必填字段缺失应返回错误', async () => {
    // 前置条件：无
    // 测试步骤：缺少 username/password/name
    // 预期结果：返回 400，包含验证错误
  });
});
```

#### 用户登录

```typescript
describe('用户登录', () => {
  test('TC-AUTH-006: 应成功登录并返回 Token', async () => {
    // 前置条件：已注册用户
    // 测试步骤：提供正确的用户名和密码
    // 预期结果：返回 JWT Token 和用户信息
  });

  test('TC-AUTH-007: 密码错误应返回错误', async () => {
    // 前置条件：已注册用户
    // 测试步骤：提供错误的密码
    // 预期结果：返回 401，错误码 AUTH_001
  });

  test('TC-AUTH-008: 用户不存在应返回错误', async () => {
    // 前置条件：无
    // 测试步骤：使用不存在的用户名
    // 预期结果：返回 401，错误码 AUTH_001
  });

  test('TC-AUTH-009: 学生拼音登录应成功', async () => {
    // 前置条件：已注册学生用户
    // 测试步骤：提供姓名和拼音
    // 预期结果：返回 JWT Token 和用户信息
  });

  test('TC-AUTH-010: 拼音登录姓名不匹配应返回错误', async () => {
    // 前置条件：已注册学生用户
    // 测试步骤：提供正确的拼音但姓名不匹配
    // 预期结果：返回 401，错误码 AUTH_001
  });
});
```

### 学校管理模块 (schools.test.ts)

```typescript
describe('学校管理', () => {
  describe('创建学校', () => {
    test('TC-SCHOOL-001: 超级管理员应成功创建学校', async () => {
      // 前置条件：ADMIN 登录
      // 测试步骤：提供完整的学校信息
      // 预期结果：创建成功，返回学校信息
    });

    test('TC-SCHOOL-002: 学校代码已存在应返回错误', async () => {
      // 前置条件：已存在相同代码的学校
      // 测试步骤：使用已存在的代码创建
      // 预期结果：返回 409，错误码 SCHOOL_002
    });

    test('TC-SCHOOL-003: 非超级管理员创建学校应返回权限错误', async () => {
      // 前置条件：非 ADMIN 用户登录
      // 测试步骤：尝试创建学校
      // 预期结果：返回 403，错误码 AUTH_003
    });
  });

  describe('查询学校', () => {
    test('TC-SCHOOL-004: 应成功获取学校列表', async () => {
      // 前置条件：已登录用户
      // 测试步骤：GET /api/v1/schools
      // 预期结果：返回学校列表
    });

    test('TC-SCHOOL-005: 应成功获取学校详情', async () => {
      // 前置条件：已登录用户，学校存在
      // 测试步骤：GET /api/v1/schools/:id
      // 预期结果：返回学校详情和统计信息
    });

    test('TC-SCHOOL-006: 学校不存在应返回 404', async () => {
      // 前置条件：已登录用户
      // 测试步骤：查询不存在的学校 ID
      // 预期结果：返回 404，错误码 SCHOOL_001
    });
  });

  describe('更新学校', () => {
    test('TC-SCHOOL-007: 学校管理员应成功更新本校信息', async () => {
      // 前置条件：SCHOOL_ADMIN 登录
      // 测试步骤：更新本校信息
      // 预期结果：更新成功
    });

    test('TC-SCHOOL-008: 学校管理员更新他校应返回权限错误', async () => {
      // 前置条件：SCHOOL_ADMIN 登录
      // 测试步骤：更新其他学校信息
      // 预期结果：返回 403，错误码 AUTH_003
    });

    test('TC-SCHOOL-009: 主题色格式错误应返回验证错误', async () => {
      // 前置条件：已登录用户
      // 测试步骤：提供无效的十六进制颜色
      // 预期结果：返回 400，包含验证错误
    });
  });

  describe('删除学校', () => {
    test('TC-SCHOOL-010: 超级管理员应成功删除学校', async () => {
      // 前置条件：ADMIN 登录，学校存在
      // 测试步骤：DELETE /api/v1/schools/:id
      // 预期结果：删除成功
    });

    test('TC-SCHOOL-011: 删除不存在的学校应返回 404', async () => {
      // 前置条件：ADMIN 登录
      // 测试步骤：删除不存在的学校
      // 预期结果：返回 404，错误码 SCHOOL_001
    });
  });
});
```

### 班级管理模块 (classes.test.ts)

```typescript
describe('班级管理', () => {
  describe('创建班级', () => {
    test('TC-CLASS-001: 教师应成功创建班级', async () => {
      // 前置条件：TEACHER 登录
      // 测试步骤：提供班级名称和年级
      // 预期结果：创建成功
    });

    test('TC-CLASS-002: 班级名称重复应返回错误', async () => {
      // 前置条件：已存在同名班级
      // 测试步骤：使用相同名称创建
      // 预期结果：返回 409，错误码 CLASS_002
    });

    test('TC-CLASS-003: 学生创建班级应返回权限错误', async () => {
      // 前置条件：STUDENT 登录
      // 测试步骤：尝试创建班级
      // 预期结果：返回 403，错误码 AUTH_003
    });
  });

  describe('查询班级', () => {
    test('TC-CLASS-004: 应成功获取班级列表', async () => {
      // 前置条件：已登录用户
      // 测试步骤：GET /api/v1/classes
      // 预期结果：返回班级列表，包含学生数量
    });

    test('TC-CLASS-005: 应成功获取班级详情和学生列表', async () => {
      // 前置条件：已登录用户，班级存在
      // 测试步骤：GET /api/v1/classes/:id
      // 预期结果：返回班级详情和完整学生列表
    });

    test('TC-CLASS-006: 跨校查询班级应返回空或错误', async () => {
      // 前置条件：A 学校用户
      // 测试步骤：查询 B 学校的班级
      // 预期结果：返回空列表或 403
    });
  });

  describe('管理班级学生', () => {
    test('TC-CLASS-007: 应成功添加学生到班级', async () => {
      // 前置条件：TEACHER 登录，班级和学生存在
      // 测试步骤：POST /api/v1/classes/:id/students
      // 预期结果：添加成功
    });

    test('TC-CLASS-008: 添加不存在的班级应返回 404', async () => {
      // 前置条件：TEACHER 登录
      // 测试步骤：添加到不存在的班级
      // 预期结果：返回 404，错误码 CLASS_001
    });

    test('TC-CLASS-009: 添加不存在的学生应返回错误', async () => {
      // 前置条件：TEACHER 登录
      // 测试步骤：添加不存在的学生 ID
      // 预期结果：返回错误
    });

    test('TC-CLASS-010: 批量添加学生应成功', async () => {
      // 前置条件：TEACHER 登录，多个学生存在
      // 测试步骤：添加多个学生 ID
      // 预期结果：全部添加成功
    });
  });

  describe('更新和删除班级', () => {
    test('TC-CLASS-011: 应成功更新班级信息', async () => {
      // 前置条件：TEACHER 登录，班级存在
      // 测试步骤：PUT /api/v1/classes/:id
      // 预期结果：更新成功
    });

    test('TC-CLASS-012: 应成功删除班级', async () => {
      // 前置条件：ADMIN 或 SCHOOL_ADMIN 登录
      // 测试步骤：DELETE /api/v1/classes/:id
      // 预期结果：删除成功
    });

    test('TC-CLASS-013: 删除不存在的班级应返回 404', async () => {
      // 前置条件：已登录用户
      // 测试步骤：删除不存在的班级
      // 预期结果：返回 404，错误码 CLASS_001
    });
  });
});
```

### 用户管理模块 (users.test.ts)

```typescript
describe('用户管理', () => {
  describe('查询用户', () => {
    test('TC-USER-001: 应成功获取用户列表（分页）', async () => {
      // 前置条件：已登录用户
      // 测试步骤：GET /api/v1/users?page=1&limit=20
      // 预期结果：返回分页用户列表
    });

    test('TC-USER-002: 应按角色过滤用户列表', async () => {
      // 前置条件：已登录用户
      // 测试步骤：GET /api/v1/users?role=STUDENT
      // 预期结果：只返回学生用户
    });

    test('TC-USER-003: 应成功获取用户详情', async () => {
      // 前置条件：已登录用户，用户存在
      // 测试步骤：GET /api/v1/users/:id
      // 预期结果：返回用户详情和班级信息
    });

    test('TC-USER-004: 查询不存在用户应返回 404', async () => {
      // 前置条件：已登录用户
      // 测试步骤：查询不存在的用户 ID
      // 预期结果：返回 404，错误码 USER_001
    });
  });

  describe('创建用户', () => {
    test('TC-USER-005: 管理员应成功创建用户', async () => {
      // 前置条件：ADMIN 或 SCHOOL_ADMIN 登录
      // 测试步骤：POST /api/v1/users
      // 预期结果：创建成功
    });

    test('TC-USER-006: 创建重复用户名应返回错误', async () => {
      // 前置条件：已存在相同用户名
      // 测试步骤：使用已存在的用户名创建
      // 预期结果：返回 409，错误码 USER_002
    });

    test('TC-USER-007: 学生创建用户应返回权限错误', async () => {
      // 前置条件：STUDENT 登录
      // 测试步骤：尝试创建用户
      // 预期结果：返回 403，错误码 AUTH_003
    });
  });

  describe('批量导入学生', () => {
    test('TC-USER-008: 应成功从 Excel 导入学生', async () => {
      // 前置条件：TEACHER 登录，准备 Excel 文件
      // 测试步骤：POST /api/v1/users/students/import
      // 预期结果：导入成功，返回导入结果
    });

    test('TC-USER-009: 导入空文件应返回错误', async () => {
      // 前置条件：TEACHER 登录
      // 测试步骤：上传空 Excel 文件
      // 预期结果：返回 400，错误码 VALIDATION_001
    });

    test('TC-USER-010: 导入部分失败应返回详细结果', async () => {
      // 前置条件：TEACHER 登录，Excel 包含有效和无效数据
      // 测试步骤：上传混合数据的 Excel
      // 预期结果：返回成功和失败数量，以及详细信息
    });

    test('TC-USER-011: 导入时自动添加到班级', async () => {
      // 前置条件：TEACHER 登录，班级存在
      // 测试步骤：上传 Excel 并指定 classId
      // 预期结果：导入成功并添加到班级
    });
  });

  describe('更新和删除用户', () => {
    test('TC-USER-012: 应成功更新用户信息', async () => {
      // 前置条件：已登录用户，用户存在
      // 测试步骤：PUT /api/v1/users/:id
      // 预期结果：更新成功
    });

    test('TC-USER-013: 更新邮箱格式错误应返回验证错误', async () => {
      // 前置条件：已登录用户
      // 测试步骤：提供无效的邮箱格式
      // 预期结果：返回 400，包含验证错误
    });

    test('TC-USER-014: 应成功删除用户', async () => {
      // 前置条件：ADMIN 或 SCHOOL_ADMIN 登录
      // 测试步骤：DELETE /api/v1/users/:id
      // 预期结果：删除成功
    });

    test('TC-USER-015: 删除自己应返回错误', async () => {
      // 前置条件：已登录用户
      // 测试步骤：删除自己的账号
      // 预期结果：返回 400，错误码 USER_003
    });

    test('TC-USER-016: 学生删除用户应返回权限错误', async () => {
      // 前置条件：STUDENT 登录
      // 测试步骤：尝试删除其他用户
      // 预期结果：返回 403，错误码 AUTH_003
    });
  });
});
```

### 认证中间件模块 (middleware.test.ts)

```typescript
describe('认证中间件', () => {
  describe('JWT Token 验证', () => {
    test('TC-MW-001: 有效 Token 应通过验证', async () => {
      // 前置条件：有效的 JWT Token
      // 测试步骤：携带 Token 访问受保护接口
      // 预期结果：请求通过，req.user 包含用户信息
    });

    test('TC-MW-002: 缺失 Token 应返回 401', async () => {
      // 前置条件：无
      // 测试步骤：访问受保护接口但不携带 Token
      // 预期结果：返回 401，错误码 AUTH_001
    });

    test('TC-MW-003: 过期 Token 应返回 401', async () => {
      // 前置条件：过期的 JWT Token
      // 测试步骤：携带过期 Token 访问
      // 预期结果：返回 401，错误码 AUTH_002
    });

    test('TC-MW-004: 无效 Token 应返回 403', async () => {
      // 前置条件：伪造的 Token
      // 测试步骤：携带无效 Token 访问
      // 预期结果：返回 403，错误码 AUTH_003
    });

    test('TC-MW-005: Token 格式错误应返回 401', async () => {
      // 前置条件：格式错误的 Token（缺少 Bearer）
      // 测试步骤：携带格式错误的 Token
      // 预期结果：返回 401，错误码 AUTH_001
    });
  });

  describe('RBAC 权限验证', () => {
    test('TC-MW-006: 管理员应访问受保护资源', async () => {
      // 前置条件：ADMIN 角色 Token
      // 测试步骤：访问需要 ADMIN 权限的接口
      // 预期结果：请求通过
    });

    test('TC-MW-007: 普通用户访问管理员资源应返回 403', async () => {
      // 前置条件：STUDENT 角色 Token
      // 测试步骤：访问需要 ADMIN 权限的接口
      // 预期结果：返回 403，错误码 AUTH_003
    });

    test('TC-MW-008: 教师应能访问教师资源', async () => {
      // 前置条件：TEACHER 角色 Token
      // 测试步骤：访问需要 TEACHER 权限的接口
      // 预期结果：请求通过
    });
  });

  describe('多租户隔离', () => {
    test('TC-MW-009: 用户应能访问本校数据', async () => {
      // 前置条件：A 学校用户 Token
      // 测试步骤：访问 A 学校资源
      // 预期结果：请求通过
    });

    test('TC-MW-010: 用户访问他校数据应返回 403', async () => {
      // 前置条件：A 学校用户 Token
      // 测试步骤：访问 B 学校资源
      // 预期结果：返回 403，错误码 AUTH_003
    });

    test('TC-MW-011: 超级管理员应能访问所有学校', async () => {
      // 前置条件：ADMIN 角色 Token
      // 测试步骤：访问任意学校资源
      // 预期结果：请求通过
    });
  });
});
```

---

## 集成测试用例

### 完整业务流程测试

#### 场景 1: 学校入驻完整流程

```typescript
describe('集成测试：学校入驻流程', () => {
  test('TC-INT-001: 完整学校入驻流程', async () => {
    // 步骤 1: 超级管理员创建学校
    const school = await createSchool({
      name: '测试学校',
      code: 'test_school',
    });

    // 步骤 2: 创建学校管理员
    const admin = await createUser({
      username: 'school_admin',
      role: 'SCHOOL_ADMIN',
      schoolId: school.id,
    });

    // 步骤 3: 学校管理员登录
    const { token } = await login(admin.username, 'password');

    // 步骤 4: 创建班级
    const class1 = await createClass({
      name: '电商 1 班',
      grade: '2023 级',
      schoolId: school.id,
    }, token);

    // 步骤 5: 创建教师
    const teacher = await createUser({
      username: 'teacher1',
      role: 'TEACHER',
      schoolId: school.id,
    }, token);

    // 步骤 6: 验证创建结果
    expect(school.id).toBeDefined();
    expect(admin.id).toBeDefined();
    expect(class1.id).toBeDefined();
    expect(teacher.id).toBeDefined();
  });
});
```

#### 场景 2: 学生批量导入流程

```typescript
describe('集成测试：学生批量导入流程', () => {
  test('TC-INT-002: Excel 导入学生完整流程', async () => {
    // 准备：创建学校和班级
    const school = await createSchool({ name: '测试学校', code: 'import_test' });
    const class1 = await createClass({ name: '电商 1 班', schoolId: school.id });

    // 准备：教师登录
    const teacher = await createUser({ role: 'TEACHER', schoolId: school.id });
    const { token } = await login(teacher.username, 'password');

    // 准备 Excel 文件
    const excelBuffer = createExcelFile([
      ['姓名', '用户名', '邮箱', '手机号'],
      ['张三', 'zhangsan', 'zhangsan@test.com', '13800138000'],
      ['李四', 'lisi', 'lisi@test.com', '13900139000'],
      ['王五', 'wangwu', 'wangwu@test.com', '13700137000'],
    ]);

    // 执行导入
    const result = await importStudents(excelBuffer, {
      schoolId: school.id,
      classId: class1.id,
    }, token);

    // 验证：导入结果
    expect(result.imported).toBe(3);
    expect(result.failed).toBe(0);

    // 验证：学生已添加到班级
    const classDetail = await getClassDetail(class1.id, token);
    expect(classDetail.students.length).toBe(3);

    // 验证：学生可以用拼音登录
    const { token: studentToken } = await loginByPinyin('张三', 'zhangsan');
    expect(studentToken).toBeDefined();
  });

  test('TC-INT-003: Excel 导入部分失败处理', async () => {
    // 准备：创建学校和教师
    const school = await createSchool({ name: '测试学校', code: 'partial_import' });
    const teacher = await createUser({ role: 'TEACHER', schoolId: school.id });
    const { token } = await login(teacher.username, 'password');

    // 准备包含错误的 Excel
    const excelBuffer = createExcelFile([
      ['姓名', '用户名', '邮箱', '手机号'],
      ['张三', 'zhangsan', 'zhangsan@test.com', '13800138000'], // 有效
      ['', 'empty', 'empty@test.com', '13900139000'], // 无效：姓名为空
      ['王五', 'wangwu', 'invalid-email', '13700137000'], // 无效：邮箱格式错误
    ]);

    // 执行导入
    const result = await importStudents(excelBuffer, { schoolId: school.id }, token);

    // 验证：部分成功
    expect(result.imported).toBe(1);
    expect(result.failed).toBe(2);

    // 验证：返回详细错误信息
    expect(result.details).toHaveLength(3);
    expect(result.details[0].status).toBe('success');
    expect(result.details[1].status).toBe('failed');
    expect(result.details[1].error).toContain('姓名');
  });
});
```

#### 场景 3: 班级管理和学生分配

```typescript
describe('集成测试：班级管理和学生分配', () => {
  test('TC-INT-004: 完整班级管理流程', async () => {
    // 准备：创建学校、教师、学生
    const school = await createSchool({ name: '测试学校', code: 'class_mgmt' });
    const teacher = await createUser({ role: 'TEACHER', schoolId: school.id });
    const students = await Promise.all([
      createUser({ role: 'STUDENT', schoolId: school.id, name: '张三' }),
      createUser({ role: 'STUDENT', schoolId: school.id, name: '李四' }),
      createUser({ role: 'STUDENT', schoolId: school.id, name: '王五' }),
    ]);

    const { token } = await login(teacher.username, 'password');

    // 步骤 1: 创建班级
    const class1 = await createClass({ name: '电商 1 班', schoolId: school.id }, token);

    // 步骤 2: 添加学生到班级
    await addStudentsToClass(class1.id, students.map(s => s.id), token);

    // 步骤 3: 验证班级学生列表
    const classDetail = await getClassDetail(class1.id, token);
    expect(classDetail.students).toHaveLength(3);

    // 步骤 4: 从班级移除学生
    await removeStudentFromClass(class1.id, students[0].id, token);

    // 步骤 5: 验证移除结果
    const updatedClass = await getClassDetail(class1.id, token);
    expect(updatedClass.students).toHaveLength(2);

    // 步骤 6: 更新班级信息
    const updated = await updateClass(class1.id, { name: '电商 2 班' }, token);
    expect(updated.name).toBe('电商 2 班');
  });
});
```

#### 场景 4: 用户权限验证

```typescript
describe('集成测试：用户权限验证', () => {
  test('TC-INT-005: 跨角色权限验证', async () => {
    // 准备：创建各角色用户
    const school = await createSchool({ name: '测试学校', code: 'permission_test' });
    const admin = await createUser({ role: 'ADMIN' });
    const schoolAdmin = await createUser({ role: 'SCHOOL_ADMIN', schoolId: school.id });
    const teacher = await createUser({ role: 'TEACHER', schoolId: school.id });
    const student = await createUser({ role: 'STUDENT', schoolId: school.id });

    // 测试：创建学校（仅 ADMIN）
    await expect(createSchool({ name: '新学校', code: 'new' }, schoolAdmin.token))
      .rejects.toThrow('权限不足');
    await expect(createSchool({ name: '新学校', code: 'new' }, teacher.token))
      .rejects.toThrow('权限不足');
    await expect(createSchool({ name: '新学校', code: 'new' }, student.token))
      .rejects.toThrow('权限不足');

    // 测试：管理班级（TEACHER 及以上）
    await expect(createClass({ name: '测试班', schoolId: school.id }, student.token))
      .rejects.toThrow('权限不足');

    // 测试：多租户隔离
    const otherSchool = await createSchool({ name: '其他学校', code: 'other' });
    await expect(getClassList({ schoolId: otherSchool.id }, teacher.token))
      .rejects.toThrow('无权访问');
  });
});
```

---

## E2E 测试用例（Playwright）

### 真实用户场景测试

#### 场景 1: 学校管理员日常工作

```typescript
import { test, expect } from '@playwright/test';

test.describe('学校管理员日常工作流程', () => {
  test('TC-E2E-001: 完整的学校管理员工作日', async ({ page }) => {
    // 1. 登录
    await page.goto('/login');
    await page.fill('[name="username"]', 'school_admin');
    await page.fill('[name="password"]', 'Admin@123');
    await page.click('button[type="submit"]');
    await expect(page).toHaveURL('/dashboard');

    // 2. 查看学校概览
    await page.click('text=学校管理');
    await expect(page.locator('.school-stats')).toBeVisible();

    // 3. 创建新班级
    await page.click('text=创建班级');
    await page.fill('[name="name"]', '电商 2 班');
    await page.fill('[name="grade"]', '2024 级');
    await page.click('button[type="submit"]');
    await expect(page.locator('.toast-success')).toBeVisible();

    // 4. 导入学生
    await page.click('text=学生管理');
    await page.click('text=批量导入');
    await page.setInputFiles('input[type="file"]', 'test-data/students.xlsx');
    await page.click('button[type="submit"]');
    await expect(page.locator('.import-result')).toBeVisible();

    // 5. 验证导入结果
    const importedCount = await page.locator('.imported-count').textContent();
    expect(importedCount).toBe('45');

    // 6. 分配学生到班级
    await page.click('text=电商 2 班');
    await page.click('text=添加学生');
    await page.check('input[type="checkbox"][value="student1"]');
    await page.check('input[type="checkbox"][value="student2"]');
    await page.click('button[type="submit"]');

    // 7. 验证分配结果
    await expect(page.locator('.student-list li')).toHaveCount(2);
  });
});
```

#### 场景 2: 教师日常工作

```typescript
test.describe('教师日常工作流程', () => {
  test('TC-E2E-002: 教师管理班级和学生', async ({ page }) => {
    // 1. 登录
    await page.goto('/login');
    await page.fill('[name="username"]', 'teacher1');
    await page.fill('[name="password"]', 'Teacher@123');
    await page.click('button[type="submit"]');

    // 2. 查看所教班级
    await page.click('text=我的班级');
    await expect(page.locator('.class-card')).toHaveCount(3);

    // 3. 查看班级详情
    await page.click('text=电商 1 班');
    await expect(page.locator('.student-table')).toBeVisible();

    // 4. 添加学生到班级
    await page.click('text=添加学生');
    await page.fill('[name="search"]', '张三');
    await page.click('button:has-text("搜索")');
    await page.click('button:has-text("添加")');

    // 5. 查看学生实训进度
    await page.click('text=实训进度');
    await expect(page.locator('.progress-bar')).toBeVisible();

    // 6. 导出成绩报表
    await page.click('text=成绩管理');
    await page.click('text=导出报表');
    await page.selectOption('select[name="format"]', 'excel');
    await page.click('button[type="submit"]');

    // 7. 验证下载
    const download = await page.waitForEvent('download');
    expect(download.suggestedFilename()).toContain('成绩报表');
  });
});
```

#### 场景 3: 学生学习和实训

```typescript
test.describe('学生学习和实训流程', () => {
  test('TC-E2E-003: 学生完整学习流程', async ({ page }) => {
    // 1. 拼音登录
    await page.goto('/login');
    await page.click('text=拼音登录');
    await page.fill('[name="name"]', '张三');
    await page.fill('[name="pinyin"]', 'zhangsan');
    await page.click('button[type="submit"]');

    // 2. 查看个人信息
    await page.click('text=个人中心');
    await expect(page.locator('[name="name"]')).toHaveValue('张三');

    // 3. 查看班级信息
    await page.click('text=我的班级');
    await expect(page.locator('.class-info')).toContainText('电商 1 班');

    // 4. 查看实训任务
    await page.click('text=实训任务');
    await expect(page.locator('.task-list')).toBeVisible();

    // 5. 开始实训
    await page.click('text=店铺运营实训');
    await page.click('button:has-text("开始实训")');

    // 6. 完成实训步骤
    await page.fill('[name="product-name"]', '测试商品');
    await page.fill('[name="price"]', '99.99');
    await page.click('button:has-text("提交")');

    // 7. 查看成绩
    await page.click('text=我的成绩');
    await expect(page.locator('.score')).toBeVisible();
    const score = await page.locator('.score').textContent();
    expect(parseInt(score)).toBeGreaterThan(0);
  });
});
```

---

## 边界条件和异常测试

### 边界条件测试

```typescript
describe('边界条件测试', () => {
  test('TC-BOUNDARY-001: 用户名长度边界', async () => {
    // 测试最小长度
    await expect(register({ username: 'ab', password: 'Password123!' }))
      .rejects.toThrow('长度必须在 3-50 之间');

    // 测试最大长度
    const longUsername = 'a'.repeat(50);
    await expect(register({ username: longUsername, password: 'Password123!' }))
      .resolves.toBeDefined();

    // 测试超过最大长度
    const tooLong = 'a'.repeat(51);
    await expect(register({ username: tooLong, password: 'Password123!' }))
      .rejects.toThrow('长度必须在 3-50 之间');
  });

  test('TC-BOUNDARY-002: 分页边界', async () => {
    // 测试第 1 页
    const page1 = await getUsers({ page: 1, limit: 20 });
    expect(page1.page).toBe(1);

    // 测试空页
    const emptyPage = await getUsers({ page: 999, limit: 20 });
    expect(emptyPage.users).toHaveLength(0);

    // 测试负数页
    await expect(getUsers({ page: -1, limit: 20 }))
      .rejects.toThrow('页码必须大于 0');
  });

  test('TC-BOUNDARY-003: 批量操作边界', async () => {
    // 测试空数组
    await expect(addStudentsToClass(classId, [], token))
      .rejects.toThrow('学生 ID 不能为空');

    // 测试大量数据（1000 个学生）
    const largeBatch = Array(1000).fill('user-uuid');
    const result = await addStudentsToClass(classId, largeBatch, token);
    expect(result).toBeDefined();
  });
});
```

### 异常处理测试

```typescript
describe('异常处理测试', () => {
  test('TC-ERROR-001: 数据库连接失败', async () => {
    // 模拟数据库不可用
    process.env.DATABASE_URL = 'postgresql://invalid:5432';

    await expect(register(testUser))
      .rejects.toThrow('数据库连接失败');

    // 恢复
    process.env.DATABASE_URL = originalDbUrl;
  });

  test('TC-ERROR-002: 文件上传超限', async () => {
    const largeFile = createLargeExcel(20 * 1024 * 1024); // 20MB

    await expect(importStudents(largeFile, {}, token))
      .rejects.toThrow('文件大小超过限制');
  });

  test('TC-ERROR-003: 并发冲突处理', async () => {
    // 同时创建两个相同名称的班级
    const [result1, result2] = await Promise.allSettled([
      createClass({ name: '并发班级', schoolId }, token),
      createClass({ name: '并发班级', schoolId }, token),
    ]);

    expect(result1.status).toBe('fulfilled');
    expect(result2.status).toBe('rejected');
    expect((result2 as any).reason).toContain('班级名称已存在');
  });

  test('TC-ERROR-004: Token 并发刷新', async () => {
    // 多个请求同时使用即将过期的 Token
    const expiringToken = generateExpiringToken();

    const results = await Promise.all([
      apiRequest('/users', expiringToken),
      apiRequest('/users', expiringToken),
      apiRequest('/users', expiringToken),
    ]);

    // 所有请求都应该成功或都失败
    const allSuccess = results.every(r => r.status === 200);
    const allFail = results.every(r => r.status === 401);
    expect(allSuccess || allFail).toBe(true);
  });
});
```

---

## 性能测试用例

### 负载测试

```typescript
describe('性能测试', () => {
  test('TC-PERF-001: 高并发登录', async () => {
    const startTime = Date.now();
    const promises = Array(100).fill(null).map(() => login('testuser', 'password'));

    const results = await Promise.all(promises);
    const duration = Date.now() - startTime;

    expect(results.filter(r => r.status === 200).length).toBeGreaterThan(90);
    expect(duration).toBeLessThan(5000); // 5 秒内完成
  });

  test('TC-PERF-002: 大数据量查询', async () => {
    // 准备 10000 条用户数据
    await seedUsers(10000);

    const startTime = Date.now();
    const users = await getUsers({ page: 1, limit: 100 });
    const duration = Date.now() - startTime;

    expect(users.users).toHaveLength(100);
    expect(duration).toBeLessThan(1000); // 1 秒内返回
  });

  test('TC-PERF-003: Excel 导入性能', async () => {
    // 准备 1000 行数据的 Excel
    const excelBuffer = createLargeExcel(1000);

    const startTime = Date.now();
    const result = await importStudents(excelBuffer, {}, token);
    const duration = Date.now() - startTime;

    expect(result.imported).toBe(1000);
    expect(duration).toBeLessThan(10000); // 10 秒内完成
  });
});
```

---

## 测试执行计划

### 测试优先级

| 优先级 | 测试类型 | 执行频率 | 负责人 |
|--------|---------|---------|--------|
| P0 | 核心业务流程 | 每次提交 | 开发团队 |
| P0 | 认证和权限 | 每次提交 | 开发团队 |
| P1 | API 集成测试 | 每日构建 | QA 团队 |
| P1 | 边界条件 | 每周 | QA 团队 |
| P2 | E2E 场景 | 每周 | QA 团队 |
| P2 | 性能测试 | 每版本 | 性能团队 |

### 测试覆盖率目标

```
-------------------|---------|----------|---------|---------|-------------------
File               | % Stmts | % Branch | % Funcs | % Lines | Uncovered Line #s
-------------------|---------|----------|---------|---------|-------------------
All files          |   85.00 |    75.00 |   90.00 |   85.00 |
 src/              |   90.00 |    80.00 |   95.00 |   90.00 |
 src/routes/       |   85.00 |    75.00 |   90.00 |   85.00 |
 src/middleware/   |   95.00 |    85.00 |  100.00 |   95.00 |
-------------------|---------|----------|---------|---------|-------------------
```

---

**文档版本**: v1.0  
**创建日期**: 2026-03-15  
**维护者**: 首席架构师  
**更新周期**: 每次功能更新时同步更新
