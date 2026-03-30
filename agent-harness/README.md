# eb_edu CLI

> **电商教学平台命令行工具** | 基于 CLI-Anything 方法论

## 概述

`eb-edu` CLI 是一个生产级的命令行工具，用于管理电商教学平台的全部功能。它将 Express REST API 封装为可交互的 CLI 命令，支持 Agent 自动化调用。

## 安装

```bash
# 方式1: 开发模式安装 (推荐)
cd F:\aa\stigmergy-eb-edu\agent-harness
pip install -e .

# 方式2: 直接运行 (无需安装)
python -m cli_anything.eb_edu

# 方式3: 安装依赖后运行
pip install click requests requests-toolbelt
python -m cli_anything.eb_edu.eb_edu_cli
```

## 快速开始

### 1. 登录

```bash
eb-edu auth login -u <用户名> -p
# 示例
eb-edu auth login -u admin -p password123

# 学生拼音登录
eb-edu auth login-pinyin -p zhangsan -n 张三 -s <school_id>
```

### 2. 管理学校

```bash
# 列出所有学校
eb-edu school list

# 创建学校
eb-edu school create -n "XX大学电商学院" -c "XXU2024"

# 更新学校信息
eb-edu school update <school_id> -n "新名称" -t "#1a56db"
```

### 3. 管理班级

```bash
# 列出班级
eb-edu class list -s <school_id>

# 创建班级
eb-edu class create -n "电商1班" -g 2024 -s <school_id>

# 添加学生到班级
eb-edu class add-students <class_id> -i "stu1,stu2,stu3"
```

### 4. 管理用户

```bash
# 列出用户
eb-edu user list -s <school_id> --role STUDENT

# 创建用户
eb-edu user create -u zhangsan -n 张三 -r STUDENT -s <school_id> -p

# 批量导入学生 (Excel)
eb-edu user import-students -f students.xlsx -c <class_id> -s <school_id>
```

## 命令参考

### 认证 (auth)

| 命令 | 说明 |
|------|------|
| `auth login -u <user> -p` | 登录系统 |
| `auth login-pinyin -p <pinyin> -n <name>` | 学生拼音登录 |
| `auth register -u <user> -n <name> -r <role> -s <school_id>` | 注册用户 |
| `auth logout` | 登出 |
| `auth status` | 查看登录状态 |

### 学校 (school)

| 命令 | 说明 |
|------|------|
| `school list` | 列出所有学校 |
| `school get <id>` | 获取学校详情 |
| `school create -n <name> -c <code>` | 创建学校 |
| `school update <id> -n <name>` | 更新学校 |
| `school delete <id>` | 删除学校 |

### 班级 (class)

| 命令 | 说明 |
|------|------|
| `class list -s <school_id>` | 列出班级 |
| `class get <id>` | 获取班级详情 |
| `class create -n <name> -g <grade> -s <school_id>` | 创建班级 |
| `class update <id> -n <name> -g <grade>` | 更新班级 |
| `class delete <id>` | 删除班级 |
| `class add-students <id> -i <student_ids>` | 添加学生 |

### 用户 (user)

| 命令 | 说明 |
|------|------|
| `user list -s <school_id> --role <role>` | 列出用户 |
| `user get <id>` | 获取用户详情 |
| `user create -u <user> -n <name> -r <role> -s <school_id>` | 创建用户 |
| `user import-students -f <file> -c <class_id>` | 批量导入学生 |
| `user delete <id>` | 删除用户 |

### 管理 (admin)

| 命令 | 说明 |
|------|------|
| `admin health` | 健康检查 |

## 输出模式

### 人类可读模式 (默认)

```bash
eb-edu school list
# 输出友好的格式化文本
```

### JSON模式 (Agent友好)

```bash
eb-edu --json school list
# 输出纯JSON，便于程序解析
```

## 交互模式 (REPL)

```bash
# 不带子命令运行，进入交互模式
eb-edu

# 交互示例
eb-edu> auth login -u admin -p
eb-edu> school list
eb-edu> class create -n 电商1班 -g 2024 -s <school_id>
eb-edu> quit
```

## 配置

配置文件位置: `~/.eb_edu/config.json`

```json
{
  "api_url": "http://localhost:3000",
  "school_id": "xxx",
  "user": {
    "id": "xxx",
    "name": "管理员",
    "role": "ADMIN"
  }
}
```

环境变量:
- `EB_EDU_API_URL` - API服务器地址

令牌文件: `~/.eb_edu/.token`

## 系统要求

- Python >= 3.10
- click >= 8.0
- requests >= 2.28
- requests-toolbelt >= 1.0

## 开发

```bash
# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest cli_anything/eb_edu/tests/ -v

# 测试覆盖率
pytest --cov=cli_anything.eb_edu cli_anything/eb_edu/tests/ -v
```

## 许可

MIT License
