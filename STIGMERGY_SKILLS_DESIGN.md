# 电商 AI 实训平台 - Stigmergy Skills 系统设计

**版本**: v1.0  
**创建日期**: 2026-03-30  
**部署位置**: 本地 Stigmergy  
**调用方**: qwen, opencode, claude, kilocode, codebuddy, qodercli 等

---

## 一、架构设计

### 1.1 系统架构

```
┌─────────────────────────────────────────────────────────────────┐
│  用户 (教师/学生)                                                │
│  自然语言： "帮我创建一个商品上架实训"                           │
└───────────────────┬─────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────────────────────┐
│  AI CLI (qwen/claude/codebuddy/kilocode/qodercli/...)           │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  LLM 智能决策                                             │   │
│  │  - 理解用户意图                                          │   │
│  │  - 匹配 Skill                                           │   │
│  │  - 提取参数                                             │   │
│  └─────────────────────────────────────────────────────────┘   │
└───────────────────┬─────────────────────────────────────────────┘
                    │
                    ▼ 调用 Skill
┌─────────────────────────────────────────────────────────────────┐
│  Stigmergy Skills (本地部署)                                     │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  skill.json (元数据)                                     │   │
│  │  - 名称：eb-edu-create-project                          │   │
│  │  - 描述：创建实训项目                                    │   │
│  │  - 参数：title, deadline, requirements...               │   │
│  │  - 触发词：创建实训、布置任务...                         │   │
│  └─────────────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  skill.py (执行脚本)                                     │   │
│  │  - 调用 stigmergy eb-edu CLI                            │   │
│  │  - 解析返回结果                                          │   │
│  │  - 格式化输出                                            │   │
│  └─────────────────────────────────────────────────────────┘   │
└───────────────────┬─────────────────────────────────────────────┘
                    │
                    ▼ 执行 CLI
┌─────────────────────────────────────────────────────────────────┐
│  stigmergy eb-edu CLI                                           │
│  - stigmergy eb-edu project create --title "..." ...           │
│  - 调用后端 API                                                 │
│  - 返回 JSON 结果                                                 │
└───────────────────┬─────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────────────────────┐
│  medusa-backend API                                             │
│  - POST /api/v1/projects                                       │
│  - 创建实训项目                                                 │
│  - 返回项目信息                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### 1.2 Skill 目录结构

```
~/.stigmergy/skills/eb-edu/
├── README.md                          # Skill 说明
├── skill.json                         # Skill 元数据
├── skill.py                           # Skill 执行脚本
├── requirements.txt                   # Python 依赖
├── config.yaml                        # 配置文件
├── examples/                          # 使用示例
│   ├── teacher_examples.md            # 教师示例
│   └── student_examples.md            # 学生示例
└── tests/                             # 测试
    └── test_skill.py                  # 测试脚本
```

---

## 二、Skill 元数据设计 (skill.json)

### 2.1 通用结构

```json
{
  "name": "eb-edu-create-project",
  "version": "1.0.0",
  "description": "创建实训项目 - 教师可以通过自然语言布置实训任务",
  "author": "电商 AI 实训平台",
  "category": "education",
  "tags": ["电商", "实训", "教学", "项目创建"],
  
  "triggers": {
    "keywords": [
      "创建实训",
      "布置任务",
      "创建项目",
      "发布作业",
      "安排实训"
    ],
    "patterns": [
      "帮我创建一个.*实训",
      "我要布置.*任务",
      "给学生安排.*项目"
    ]
  },
  
  "parameters": {
    "type": "object",
    "required": ["title", "deadline"],
    "properties": {
      "title": {
        "type": "string",
        "description": "实训项目标题",
        "example": "商品上架实训"
      },
      "deadline": {
        "type": "string",
        "description": "截止时间",
        "format": "date-time",
        "example": "2026-04-10 23:59"
      },
      "class_id": {
        "type": "string",
        "description": "班级 ID",
        "default": "auto"
      },
      "type": {
        "type": "string",
        "enum": ["individual", "group"],
        "default": "individual",
        "description": "项目类型：个人/小组"
      },
      "description": {
        "type": "string",
        "description": "项目描述"
      },
      "requirements": {
        "type": "string",
        "description": "项目要求"
      },
      "max_score": {
        "type": "integer",
        "default": 100,
        "description": "满分"
      }
    }
  },
  
  "execution": {
    "runtime": "python3",
    "script": "skill.py",
    "timeout": 60,
    "retry": 2
  },
  
  "output": {
    "format": "markdown",
    "template": "## 实训项目已创建\n\n- **项目 ID**: {project_id}\n- **标题**: {title}\n- **截止日期**: {deadline}\n- **状态**: {status}"
  },
  
  "permissions": {
    "roles": ["ADMIN", "SCHOOL_ADMIN", "TEACHER"],
    "requires_auth": true
  }
}
```

---

## 三、Skill 执行脚本 (skill.py)

### 3.1 通用模板

```python
#!/usr/bin/env python3
"""
电商 AI 实训平台 Skill - 创建实训项目

调用方式:
    stigmergy skill call eb-edu-create-project \\
        --title "商品上架实训" \\
        --deadline "2026-04-10 23:59" \\
        --class-id "class_001"

或在 AI CLI 中自然语言调用:
    "帮我创建一个商品上架实训，4 月 10 日截止"
"""

import json
import sys
import subprocess
import argparse
from pathlib import Path
from datetime import datetime

# Skill 元数据
SKILL_METADATA = {
    "name": "eb-edu-create-project",
    "version": "1.0.0",
    "description": "创建实训项目"
}

def parse_arguments():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(description="创建实训项目")
    
    parser.add_argument(
        "--title",
        type=str,
        required=True,
        help="实训项目标题"
    )
    parser.add_argument(
        "--deadline",
        type=str,
        required=True,
        help="截止时间 (YYYY-MM-DD HH:MM)"
    )
    parser.add_argument(
        "--class-id",
        type=str,
        default="auto",
        help="班级 ID"
    )
    parser.add_argument(
        "--type",
        type=str,
        choices=["individual", "group"],
        default="individual",
        help="项目类型"
    )
    parser.add_argument(
        "--description",
        type=str,
        default="",
        help="项目描述"
    )
    parser.add_argument(
        "--requirements",
        type=str,
        default="",
        help="项目要求"
    )
    parser.add_argument(
        "--max-score",
        type=int,
        default=100,
        help="满分"
    )
    parser.add_argument(
        "--token",
        type=str,
        help="认证 Token (可选，从环境变量获取)"
    )
    
    return parser.parse_args()

def execute_cli_command(command: str) -> dict:
    """执行 CLI 命令并返回结果"""
    try:
        print(f"🔧 执行 CLI 命令：{command}")
        
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            # 解析 JSON 输出
            try:
                return {
                    "success": True,
                    "data": json.loads(result.stdout),
                    "message": "执行成功"
                }
            except json.JSONDecodeError:
                return {
                    "success": True,
                    "data": result.stdout,
                    "message": "执行成功"
                }
        else:
            return {
                "success": False,
                "error": result.stderr,
                "message": "执行失败"
            }
    
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "error": "命令执行超时",
            "message": "timeout"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "异常"
        }

def create_project(args) -> dict:
    """创建实训项目"""
    # 构建 CLI 命令
    cli_command = (
        f"stigmergy eb-edu project create "
        f"--title \"{args.title}\" "
        f"--deadline \"{args.deadline}\" "
    )
    
    # 可选参数
    if args.class_id and args.class_id != "auto":
        cli_command += f"--class-id \"{args.class_id}\" "
    
    if args.type:
        cli_command += f"--type \"{args.type}\" "
    
    if args.description:
        cli_command += f"--description \"{args.description}\" "
    
    if args.requirements:
        cli_command += f"--requirements \"{args.requirements}\" "
    
    if args.max_score:
        cli_command += f"--max-score {args.max_score} "
    
    # 认证 Token
    if args.token:
        cli_command += f"--token \"{args.token}\" "
    
    # 执行命令
    result = execute_cli_command(cli_command)
    
    return result

def format_output(result: dict, args) -> str:
    """格式化输出结果"""
    if result["success"]:
        data = result["data"]
        
        output = f"""
## ✅ 实训项目已创建

### 项目信息
- **项目 ID**: {data.get('id', 'N/A')}
- **标题**: {args.title}
- **类型**: {args.type}
- **截止日期**: {args.deadline}
- **满分**: {args.max_score}分

### 详细说明
{data.get('description', args.description)}

### 项目要求
{data.get('requirements', args.requirements)}

---
**下一步操作**:
- 通知学生查看实训任务
- 监控学生完成进度
- 准备批改实训成果
"""
        return output
    else:
        return f"""
## ❌ 创建失败

**错误信息**: {result.get('error', '未知错误')}

**建议**:
1. 检查认证 Token 是否有效
2. 检查班级 ID 是否正确
3. 检查截止时间格式
4. 联系管理员
"""

def main():
    """主函数"""
    print("=" * 60)
    print(f"🎓 电商 AI 实训平台 Skill - {SKILL_METADATA['description']}")
    print("=" * 60)
    
    # 解析参数
    args = parse_arguments()
    
    # 执行 Skill
    print(f"\n📋 创建实训项目：{args.title}")
    result = create_project(args)
    
    # 输出结果
    output = format_output(result, args)
    print(output)
    
    # 返回结果给 AI CLI
    return 0 if result["success"] else 1

if __name__ == "__main__":
    sys.exit(main())
```

---

## 四、完整 Skills 列表

### 4.1 教师 Skills（12 个）

| Skill 名称 | 功能 | 触发词 | CLI 命令 |
|-----------|------|--------|---------|
| `eb-edu-create-project` | 创建实训 | "创建实训" | `stigmergy eb-edu project create` |
| `eb-edu-grade-project` | 批改实训 | "批改作业" | `stigmergy eb-edu project grade` |
| `eb-edu-create-class` | 创建班级 | "创建班级" | `stigmergy eb-edu class create` |
| `eb-edu-assign-student` | 分配学生 | "分配学生" | `stigmergy eb-edu student assign` |
| `eb-edu-send-notification` | 发送通知 | "通知学生" | `stigmergy eb-edu notification send` |
| `eb-edu-create-exam` | 创建考试 | "安排考试" | `stigmergy eb-edu exam create` |
| `eb-edu-import-students` | 导入学生 | "批量导入学生" | `stigmergy eb-edu student import-batch` |
| `eb-edu-import-teachers` | 导入教师 | "批量导入教师" | `stigmergy eb-edu teacher import-batch` |
| `eb-edu-create-course` | 创建课程 | "创建课程" | `stigmergy eb-edu course create` |
| `eb-edu-set-schedule` | 排课 | "排课表" | `stigmergy eb-edu schedule create` |
| `eb-edu-view-stats` | 查看统计 | "班级统计" | `stigmergy eb-edu report class-stats` |
| `eb-edu-export-grades` | 导出成绩 | "导出成绩" | `stigmergy eb-edu grade export` |

### 4.2 学生 Skills（8 个）

| Skill 名称 | 功能 | 触发词 | CLI 命令 |
|-----------|------|--------|---------|
| `eb-edu-join-class` | 加入班级 | "加入班级" | `stigmergy eb-edu class join` |
| `eb-edu-view-projects` | 查看实训 | "我的实训" | `stigmergy eb-edu project list` |
| `eb-edu-submit-project` | 提交实训 | "提交作业" | `stigmergy eb-edu project submit` |
| `eb-edu-medusa-create-product` | 创建商品 | "上架商品" | `stigmergy eb-edu medusa product create` |
| `eb-edu-medusa-create-order` | 创建订单 | "创建订单" | `stigmergy eb-edu medusa order create` |
| `eb-edu-view-grades` | 查看成绩 | "我的成绩" | `stigmergy eb-edu grade get` |
| `eb-edu-view-notifications` | 查看通知 | "我的通知" | `stigmergy eb-edu notification list` |
| `eb-edu-login` | 登录 | "登录" | `stigmergy eb-edu auth login` |

---

## 五、使用示例

### 5.1 教师示例

#### 示例 1: 创建实训

```
教师： "帮我创建一个商品上架实训，要求学生在 4 月 10 日前完成 10 件商品上架"

AI Agent (LLM 决策):
1. 理解决策：创建实训项目
2. 匹配 Skill: eb-edu-create-project
3. 提取参数:
   - title: "商品上架实训"
   - deadline: "2026-04-10 23:59"
   - description: "完成 10 件商品上架"
   - requirements: "1. 至少 10 件商品; 2. 图片清晰; 3. 描述完整"

调用 Skill:
stigmergy skill call eb-edu-create-project \\
    --title "商品上架实训" \\
    --deadline "2026-04-10 23:59" \\
    --description "完成 10 件商品上架"

返回结果:
✅ 实训项目已创建
- 项目 ID: project_001
- 标题：商品上架实训
- 截止日期：2026-04-10 23:59
```

#### 示例 2: 批改实训

```
教师： "批改商品上架实训的张三作业，给他 95 分"

AI Agent:
1. 理解决策：批改实训
2. 匹配 Skill: eb-edu-grade-project
3. 提取参数:
   - project: "商品上架实训"
   - student: "张三"
   - score: 95

调用 Skill:
stigmergy skill call eb-edu-grade-project \\
    --project-name "商品上架实训" \\
    --student-name "张三" \\
    --score 95 \\
    --comment "优秀！"
```

### 5.2 学生示例

#### 示例 1: 完成实训

```
学生： "我要完成商品上架实训，帮我上架 10 件夏季女装"

AI Agent:
1. 理解决策：执行 Medusa 商品创建
2. 循环 10 次:
   - 调用 Skill: eb-edu-medusa-create-product
   - 生成商品信息 (LLM 自动生成)
   - 执行 CLI 命令

调用 Skill (重复 10 次):
stigmergy skill call eb-edu-medusa-create-product \\
    --title "夏季连衣裙" \\
    --price 199 \\
    --category "女装" \\
    --description "夏季新款..."

完成后提交:
stigmergy skill call eb-edu-submit-project \\
    --project "商品上架实训" \\
    --products 10
```

---

## 六、部署指南

### 6.1 安装 Skills

```bash
# 克隆 Skills 仓库
git clone https://github.com/stigmergy/stigmergy-eb-edu-skills.git \\
    ~/.stigmergy/skills/eb-edu

# 安装依赖
cd ~/.stigmergy/skills/eb-edu
pip install -r requirements.txt

# 验证安装
stigmergy skill list | grep eb-edu

# 输出:
# ✅ eb-edu-create-project - 创建实训项目
# ✅ eb-edu-grade-project - 批改实训
# ✅ ... (20 个 Skills)
```

### 6.2 配置认证

```bash
# 设置默认 Token
stigmergy config set eb-edu.token "eyJhbGciOiJIUzI1NiIs..."

# 设置默认学校 ID
stigmergy config set eb-edu.school-id "school_001"

# 设置默认班级 ID
stigmergy config set eb-edu.class-id "class_001"
```

### 6.3 测试 Skills

```bash
# 测试单个 Skill
stigmergy skill test eb-edu-create-project \\
    --title "测试实训" \\
    --deadline "2026-12-31 23:59"

# 测试所有 Skills
stigmergy skill test-all eb-edu
```

---

## 七、与 AI CLI 集成

### 7.1 Qwen CLI 集成

```json
// ~/.qwen/extensions/eb-edu-skills/package.json
{
  "name": "eb-edu-skills",
  "version": "1.0.0",
  "description": "电商 AI 实训平台 Skills for Qwen",
  "skills": [
    {
      "name": "create-project",
      "triggers": ["创建实训", "布置任务"],
      "action": "stigmergy skill call eb-edu-create-project"
    }
  ]
}
```

### 7.2 Claude CLI 集成

```yaml
# ~/.claude/skills/eb-edu.yaml
name: eb-edu-skills
description: 电商 AI 实训平台技能
skills:
  - name: create-project
    triggers: [创建实训，布置任务]
    command: stigmergy skill call eb-edu-create-project
```

---

**文档版本**: v1.0  
**创建日期**: 2026-03-30  
**部署目标**: Stigmergy 本地 Skills  
**调用方**: qwen, opencode, claude, kilocode, codebuddy, qodercli 等
