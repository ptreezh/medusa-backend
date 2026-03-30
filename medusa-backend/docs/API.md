# 电商 AI 实训平台 - API 文档

**版本**: v2.1.0  
**基础 URL**: `http://localhost:3000/api/v1`  
**更新日期**: 2026-03-15

---

## 概述

本文档描述电商 AI 实训平台的 RESTful API 接口规范。

### 认证方式

所有需要认证的接口都要求在 Header 中携带 JWT Token：

```
Authorization: Bearer <your_jwt_token>
```

### 响应格式

#### 成功响应

```json
{
  "success": true,
  "data": { ... },
  "message": "操作成功"
}
```

#### 错误响应

```json
{
  "success": false,
  "error": "错误信息",
  "code": "ERROR_CODE"
}
```

### 错误码

| 错误码 | 说明 |
|--------|------|
| AUTH_001 | 认证失败 |
| AUTH_002 | Token 过期 |
| AUTH_003 | 权限不足 |
| USER_001 | 用户不存在 |
| USER_002 | 用户名已存在 |
| USER_003 | 不能删除自己的账号 |
| SCHOOL_001 | 学校不存在 |
| SCHOOL_002 | 学校代码已存在 |
| CLASS_001 | 班级不存在 |
| CLASS_002 | 班级名称已存在 |
| VALIDATION_001 | 参数验证失败 |
| SERVER_001 | 服务器内部错误 |

---

## API 端点

### 健康检查

#### GET /health

检查服务运行状态。

**响应示例**:
```json
{
  "status": "ok",
  "timestamp": "2026-03-15T10:00:00.000Z",
  "uptime": 123.456
}
```

---

### 认证接口

#### POST /api/v1/auth/register

用户注册。

**请求体**:
```json
{
  "username": "zhangsan",
  "password": "Password123!",
  "name": "张三",
  "email": "zhangsan@example.com",
  "phone": "13800138000",
  "schoolId": "school_001",
  "role": "STUDENT"
}
```

**成功响应 (201)**:
```json
{
  "success": true,
  "data": {
    "id": "user_uuid",
    "username": "zhangsan",
    "name": "张三",
    "email": "zhangsan@example.com",
    "role": "STUDENT",
    "schoolId": "school_001",
    "createdAt": "2026-03-15T10:00:00.000Z"
  },
  "message": "注册成功"
}
```

**错误响应**:
- 400 - 参数验证失败
- 409 - 用户名已存在
- 500 - 服务器错误

---

#### POST /api/v1/auth/login

用户登录（用户名 + 密码）。

**请求体**:
```json
{
  "username": "zhangsan",
  "password": "Password123!",
  "schoolId": "school_001"
}
```

**成功响应 (200)**:
```json
{
  "success": true,
  "data": {
    "token": "jwt_token_here",
    "expiresIn": "7d",
    "user": {
      "id": "user_uuid",
      "username": "zhangsan",
      "name": "张三",
      "email": "zhangsan@example.com",
      "role": "STUDENT",
      "school": {
        "id": "school_uuid",
        "name": "测试学校",
        "code": "school_001",
        "logo": "https://example.com/logo.png",
        "themeColor": "#2563EB"
      }
    }
  },
  "message": "登录成功"
}
```

**错误响应**:
- 400 - 参数验证失败
- 401 - 用户名或密码错误
- 500 - 服务器错误

---

#### POST /api/v1/auth/login-by-pinyin

学生通过姓名拼音登录（初始密码为拼音）。

**请求体**:
```json
{
  "name": "张三",
  "pinyin": "zhangsan",
  "schoolId": "school_001"
}
```

**成功响应 (200)**:
```json
{
  "success": true,
  "data": {
    "token": "jwt_token_here",
    "expiresIn": "7d",
    "user": {
      "id": "user_uuid",
      "username": "student_123456",
      "name": "张三",
      "pinyin": "zhangsan",
      "role": "STUDENT",
      "school": {
        "id": "school_uuid",
        "name": "测试学校",
        "code": "school_001",
        "themeColor": "#2563EB"
      }
    }
  },
  "message": "登录成功"
}
```

**错误响应**:
- 400 - 参数验证失败
- 401 - 姓名或拼音错误
- 500 - 服务器错误

---

### 学校管理

#### GET /api/v1/schools

获取学校列表（需要认证）。

**Headers**:
```
Authorization: Bearer <token>
```

**成功响应 (200)**:
```json
{
  "success": true,
  "data": [
    {
      "id": "school_uuid",
      "name": "测试学校",
      "code": "school_001",
      "logo": "https://example.com/logo.png",
      "banner": "https://example.com/banner.jpg",
      "themeColor": "#2563EB",
      "createdAt": "2026-03-15T10:00:00.000Z"
    }
  ]
}
```

**错误响应**:
- 401 - 未认证
- 500 - 服务器错误

---

#### GET /api/v1/schools/:id

获取学校详情。

**Headers**:
```
Authorization: Bearer <token>
```

**成功响应 (200)**:
```json
{
  "success": true,
  "data": {
    "id": "school_uuid",
    "name": "测试学校",
    "code": "school_001",
    "logo": "https://example.com/logo.png",
    "banner": "https://example.com/banner.jpg",
    "themeColor": "#2563EB",
    "createdAt": "2026-03-15T10:00:00.000Z",
    "updatedAt": "2026-03-15T10:00:00.000Z",
    "_count": {
      "users": 100,
      "classes": 10
    }
  }
}
```

**错误响应**:
- 401 - 未认证
- 404 - 学校不存在
- 500 - 服务器错误

---

#### POST /api/v1/schools

创建学校（需要超级管理员权限）。

**Headers**:
```
Authorization: Bearer <token>
```

**请求体**:
```json
{
  "name": "测试学校",
  "code": "school_001",
  "logo": "https://example.com/logo.png",
  "banner": "https://example.com/banner.jpg",
  "themeColor": "#2563EB"
}
```

**成功响应 (201)**:
```json
{
  "success": true,
  "data": {
    "id": "school_uuid",
    "name": "测试学校",
    "code": "school_001",
    "logo": "https://example.com/logo.png",
    "banner": "https://example.com/banner.jpg",
    "themeColor": "#2563EB",
    "createdAt": "2026-03-15T10:00:00.000Z"
  },
  "message": "学校创建成功"
}
```

**错误响应**:
- 400 - 参数验证失败
- 401 - 未认证
- 403 - 权限不足
- 409 - 学校代码已存在
- 500 - 服务器错误

---

#### PUT /api/v1/schools/:id

更新学校（需要学校管理员或超级管理员权限）。

**Headers**:
```
Authorization: Bearer <token>
```

**请求体**:
```json
{
  "name": "新学校名称",
  "logo": "https://example.com/new-logo.png",
  "banner": "https://example.com/new-banner.jpg",
  "themeColor": "#10B981"
}
```

**成功响应 (200)**:
```json
{
  "success": true,
  "data": {
    "id": "school_uuid",
    "name": "新学校名称",
    "code": "school_001",
    "logo": "https://example.com/new-logo.png",
    "banner": "https://example.com/new-banner.jpg",
    "themeColor": "#10B981",
    "updatedAt": "2026-03-15T10:00:00.000Z"
  },
  "message": "学校更新成功"
}
```

**错误响应**:
- 400 - 参数验证失败
- 401 - 未认证
- 403 - 权限不足
- 404 - 学校不存在
- 500 - 服务器错误

---

#### DELETE /api/v1/schools/:id

删除学校（需要超级管理员权限）。

**Headers**:
```
Authorization: Bearer <token>
```

**成功响应 (200)**:
```json
{
  "success": true,
  "message": "学校删除成功"
}
```

**错误响应**:
- 401 - 未认证
- 403 - 权限不足
- 404 - 学校不存在
- 500 - 服务器错误

---

### 班级管理

#### GET /api/v1/classes

获取班级列表。

**Headers**:
```
Authorization: Bearer <token>
```

**查询参数**:
- `schoolId` (可选): 学校 ID 过滤

**成功响应 (200)**:
```json
{
  "success": true,
  "data": [
    {
      "id": "class_uuid",
      "name": "电商 1 班",
      "grade": "2023 级",
      "schoolId": "school_001",
      "createdAt": "2026-03-15T10:00:00.000Z",
      "school": {
        "name": "测试学校",
        "code": "school_001"
      },
      "students": [
        {
          "id": "user_uuid",
          "name": "张三",
          "username": "zhangsan"
        }
      ],
      "_count": {
        "students": 45
      }
    }
  ]
}
```

**错误响应**:
- 401 - 未认证
- 500 - 服务器错误

---

#### GET /api/v1/classes/:id

获取班级详情。

**Headers**:
```
Authorization: Bearer <token>
```

**成功响应 (200)**:
```json
{
  "success": true,
  "data": {
    "id": "class_uuid",
    "name": "电商 1 班",
    "grade": "2023 级",
    "schoolId": "school_001",
    "school": {
      "name": "测试学校",
      "code": "school_001",
      "logo": "https://example.com/logo.png",
      "themeColor": "#2563EB"
    },
    "students": [
      {
        "id": "user_uuid",
        "username": "zhangsan",
        "name": "张三",
        "email": "zhangsan@example.com",
        "phone": "13800138000",
        "createdAt": "2026-03-15T10:00:00.000Z"
      }
    ]
  }
}
```

**错误响应**:
- 401 - 未认证
- 404 - 班级不存在
- 500 - 服务器错误

---

#### POST /api/v1/classes

创建班级。

**Headers**:
```
Authorization: Bearer <token>
```

**请求体**:
```json
{
  "name": "电商 1 班",
  "grade": "2023 级",
  "schoolId": "school_001"
}
```

**成功响应 (201)**:
```json
{
  "success": true,
  "data": {
    "id": "class_uuid",
    "name": "电商 1 班",
    "grade": "2023 级",
    "schoolId": "school_001",
    "createdAt": "2026-03-15T10:00:00.000Z"
  },
  "message": "班级创建成功"
}
```

**错误响应**:
- 400 - 参数验证失败
- 401 - 未认证
- 403 - 权限不足
- 409 - 班级名称已存在
- 500 - 服务器错误

---

#### POST /api/v1/classes/:id/students

添加学生到班级。

**Headers**:
```
Authorization: Bearer <token>
```

**请求体**:
```json
{
  "studentIds": [
    "user_uuid_1",
    "user_uuid_2"
  ]
}
```

**成功响应 (200)**:
```json
{
  "success": true,
  "message": "成功添加 2 名学生到班级"
}
```

**错误响应**:
- 400 - 参数验证失败
- 401 - 未认证
- 403 - 权限不足
- 404 - 班级不存在
- 500 - 服务器错误

---

### 用户管理

#### GET /api/v1/users

获取用户列表。

**Headers**:
```
Authorization: Bearer <token>
```

**查询参数**:
- `schoolId` (可选): 学校 ID 过滤
- `role` (可选): 角色过滤 (ADMIN/SCHOOL_ADMIN/TEACHER/STUDENT)
- `page` (可选): 页码，默认 1
- `limit` (可选): 每页数量，默认 20

**成功响应 (200)**:
```json
{
  "success": true,
  "data": {
    "users": [
      {
        "id": "user_uuid",
        "username": "zhangsan",
        "name": "张三",
        "email": "zhangsan@example.com",
        "phone": "13800138000",
        "role": "STUDENT",
        "createdAt": "2026-03-15T10:00:00.000Z"
      }
    ],
    "total": 100,
    "page": 1,
    "limit": 20,
    "totalPages": 5
  }
}
```

**错误响应**:
- 401 - 未认证
- 500 - 服务器错误

---

#### GET /api/v1/users/:id

获取用户详情。

**Headers**:
```
Authorization: Bearer <token>
```

**成功响应 (200)**:
```json
{
  "success": true,
  "data": {
    "id": "user_uuid",
    "username": "zhangsan",
    "name": "张三",
    "pinyin": "zhangsan",
    "email": "zhangsan@example.com",
    "phone": "13800138000",
    "role": "STUDENT",
    "schoolId": "school_001",
    "createdAt": "2026-03-15T10:00:00.000Z",
    "updatedAt": "2026-03-15T10:00:00.000Z",
    "classes": [
      {
        "id": "class_uuid",
        "name": "电商 1 班",
        "grade": "2023 级"
      }
    ],
    "school": {
      "name": "测试学校",
      "code": "school_001"
    }
  }
}
```

**错误响应**:
- 401 - 未认证
- 404 - 用户不存在
- 500 - 服务器错误

---

#### POST /api/v1/users

创建用户。

**Headers**:
```
Authorization: Bearer <token>
```

**请求体**:
```json
{
  "username": "zhangsan",
  "password": "Password123!",
  "name": "张三",
  "email": "zhangsan@example.com",
  "phone": "13800138000",
  "role": "STUDENT",
  "schoolId": "school_001"
}
```

**成功响应 (201)**:
```json
{
  "success": true,
  "data": {
    "id": "user_uuid",
    "username": "zhangsan",
    "name": "张三",
    "email": "zhangsan@example.com",
    "role": "STUDENT",
    "schoolId": "school_001",
    "createdAt": "2026-03-15T10:00:00.000Z"
  },
  "message": "用户创建成功"
}
```

**错误响应**:
- 400 - 参数验证失败
- 401 - 未认证
- 403 - 权限不足
- 409 - 用户名已存在
- 500 - 服务器错误

---

#### POST /api/v1/users/students/import

批量导入学生（Excel）。

**Headers**:
```
Authorization: Bearer <token>
```

**Content-Type**: `multipart/form-data`

**表单参数**:
- `file`: Excel 文件（.xlsx 或.xls）
- `schoolId` (可选): 学校 ID
- `classId` (可选): 班级 ID

**Excel 格式**:
| 姓名 | 用户名 | 邮箱 | 手机号 |
|------|--------|------|--------|
| 张三 | zhangsan | zhangsan@example.com | 13800138000 |
| 李四 | lisi | lisi@example.com | 13900139000 |

**成功响应 (200)**:
```json
{
  "success": true,
  "data": {
    "imported": 45,
    "failed": 0,
    "details": [
      {
        "row": 2,
        "name": "张三",
        "username": "zhangsan",
        "status": "success"
      }
    ]
  },
  "message": "导入完成，成功 45 人，失败 0 人"
}
```

**错误响应**:
- 400 - 参数验证失败
- 401 - 未认证
- 403 - 权限不足
- 500 - 服务器错误

---

#### PUT /api/v1/users/:id

更新用户。

**Headers**:
```
Authorization: Bearer <token>
```

**请求体**:
```json
{
  "name": "新姓名",
  "email": "newemail@example.com",
  "phone": "13900139000"
}
```

**成功响应 (200)**:
```json
{
  "success": true,
  "data": {
    "id": "user_uuid",
    "username": "zhangsan",
    "name": "新姓名",
    "email": "newemail@example.com",
    "phone": "13900139000",
    "role": "STUDENT",
    "updatedAt": "2026-03-15T10:00:00.000Z"
  },
  "message": "用户更新成功"
}
```

**错误响应**:
- 400 - 参数验证失败
- 401 - 未认证
- 403 - 权限不足
- 404 - 用户不存在
- 500 - 服务器错误

---

#### DELETE /api/v1/users/:id

删除用户。

**Headers**:
```
Authorization: Bearer <token>
```

**成功响应 (200)**:
```json
{
  "success": true,
  "message": "用户删除成功"
}
```

**错误响应**:
- 401 - 未认证
- 403 - 权限不足
- 404 - 用户不存在
- 400 - 不能删除自己的账号
- 500 - 服务器错误

---

## 速率限制

- 普通接口：100 次/分钟
- 认证接口：10 次/分钟
- 导入接口：5 次/小时

---

## 版本历史

| 版本 | 日期 | 变更 |
|------|------|------|
| v2.1.0 | 2026-03-15 | 初始版本，新增认证、学校、班级、用户管理 API |

---

**最后更新**: 2026-03-15  
**维护者**: 首席架构师
