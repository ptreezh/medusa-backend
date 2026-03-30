#!/usr/bin/env python3
"""
子智能体任务分解器 - 将大任务自动分解为可执行的小任务
位置：scripts/evolution/subtask_decomposer.py

功能：
1. 接收宏观任务描述
2. 自动分解为具体的子任务
3. 为每个子任务分配执行策略
4. 创建子任务到任务队列
5. 支持递归分解
"""

import json
import sys
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Any

# 路径配置
PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")
QUEUE_FILE = PROJECT_ROOT / ".evolution" / "queue.json"
STATE_FILE = PROJECT_ROOT / ".evolution" / "state.json"

# 任务分解模板库
TASK_TEMPLATES = {
    "develop": {
        "user_auth": [
            {"name": "创建用户模型", "type": "create", "estimated_hours": 2},
            {"name": "实现注册 API", "type": "develop", "estimated_hours": 3},
            {"name": "实现登录 API", "type": "develop", "estimated_hours": 3},
            {"name": "实现 JWT 认证", "type": "develop", "estimated_hours": 4},
            {"name": "实现权限中间件", "type": "develop", "estimated_hours": 3},
            {"name": "编写认证测试", "type": "create", "estimated_hours": 2},
            {"name": "API 文档编写", "type": "create", "estimated_hours": 1}
        ],
        "tenant_management": [
            {"name": "创建租户模型", "type": "create", "estimated_hours": 2},
            {"name": "实现租户 CRUD API", "type": "develop", "estimated_hours": 4},
            {"name": "实现主题配置系统", "type": "develop", "estimated_hours": 3},
            {"name": "实现学生批量导入", "type": "develop", "estimated_hours": 4},
            {"name": "实现教师管理", "type": "develop", "estimated_hours": 3},
            {"name": "租户数据隔离", "type": "develop", "estimated_hours": 4},
            {"name": "编写租户管理测试", "type": "create", "estimated_hours": 2}
        ],
        "class_management": [
            {"name": "创建班级模型", "type": "create", "estimated_hours": 2},
            {"name": "实现班级 CRUD API", "type": "develop", "estimated_hours": 4},
            {"name": "实现班级 - 学生关联", "type": "develop", "estimated_hours": 3},
            {"name": "实现班级统计", "type": "develop", "estimated_hours": 2},
            {"name": "编写班级管理测试", "type": "create", "estimated_hours": 2}
        ]
    },
    "fix": {
        "test_failure": [
            {"name": "分析测试失败日志", "type": "check", "estimated_hours": 1},
            {"name": "定位失败原因", "type": "check", "estimated_hours": 1},
            {"name": "修复代码问题", "type": "fix", "estimated_hours": 2},
            {"name": "运行测试验证", "type": "check", "estimated_hours": 1},
            {"name": "更新测试用例", "type": "create", "estimated_hours": 1}
        ],
        "bug_fix": [
            {"name": "复现 bug", "type": "check", "estimated_hours": 1},
            {"name": "分析根本原因", "type": "check", "estimated_hours": 2},
            {"name": "制定修复方案", "type": "create", "estimated_hours": 1},
            {"name": "实施修复", "type": "fix", "estimated_hours": 3},
            {"name": "测试验证", "type": "check", "estimated_hours": 2},
            {"name": "回归测试", "type": "check", "estimated_hours": 1}
        ]
    },
    "deploy": {
        "evolution_engine": [
            {"name": "创建 hooks 配置", "type": "create", "estimated_hours": 1},
            {"name": "实现会话开始钩子", "type": "develop", "estimated_hours": 2},
            {"name": "实现会话结束钩子", "type": "develop", "estimated_hours": 2},
            {"name": "实现后台工作进程", "type": "develop", "estimated_hours": 3},
            {"name": "实现任务执行器", "type": "develop", "estimated_hours": 3},
            {"name": "创建启动脚本", "type": "create", "estimated_hours": 1},
            {"name": "编写部署文档", "type": "create", "estimated_hours": 2},
            {"name": "测试验证", "type": "check", "estimated_hours": 2}
        ]
    }
}

class SubtaskDecomposer:
    """子任务分解器"""
    
    def __init__(self):
        self.queue = self.load_queue()
        self.state = self.load_state()
    
    def load_queue(self) -> Dict:
        """加载任务队列"""
        if QUEUE_FILE.exists():
            with open(QUEUE_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"pending": [], "running": [], "completed": [], "failed": []}
    
    def save_queue(self):
        """保存任务队列"""
        with open(QUEUE_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.queue, f, ensure_ascii=False, indent=2)
    
    def load_state(self) -> Dict:
        """加载状态"""
        if STATE_FILE.exists():
            with open(STATE_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def save_state(self):
        """保存状态"""
        with open(STATE_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.state, f, ensure_ascii=False, indent=2)
    
    def decompose_task(self, task: Dict) -> List[Dict]:
        """分解任务为子任务"""
        task_type = task.get("type", "unknown")
        task_title = task.get("title", "")
        task_description = task.get("description", "")
        task_priority = task.get("priority", "P2")
        task_deadline = task.get("deadline")
        
        # 匹配模板
        template = self.match_template(task_type, task_title, task_description)
        
        if not template:
            # 没有匹配模板，创建通用子任务
            return self.create_generic_subtasks(task)
        
        # 根据模板创建子任务
        subtasks = []
        for i, subtask_def in enumerate(template):
            subtask = {
                "id": f"subtask_{task.get('id')}_{i+1:02d}",
                "type": subtask_def["type"],
                "title": subtask_def["name"],
                "description": f"父任务：{task_title}",
                "priority": task_priority,
                "estimated_hours": subtask_def.get("estimated_hours", 2),
                "deadline": task_deadline,
                "status": "pending",
                "created_at": datetime.now().isoformat(),
                "parent_task_id": task.get("id"),
                "sequence": i + 1,
                "total_subtasks": len(template),
                "tags": task.get("tags", [])
            }
            subtasks.append(subtask)
        
        return subtasks
    
    def match_template(self, task_type: str, title: str, description: str) -> List:
        """匹配任务模板"""
        # 检查类型
        if task_type not in TASK_TEMPLATES:
            return None
        
        type_templates = TASK_TEMPLATES[task_type]
        
        # 关键词匹配
        title_lower = title.lower()
        desc_lower = description.lower()
        combined = title_lower + " " + desc_lower
        
        if "auth" in combined or "认证" in combined or "登录" in combined or "注册" in combined:
            return type_templates.get("user_auth", [])
        
        if "tenant" in combined or "租户" in combined or "学校" in combined:
            return type_templates.get("tenant_management", [])
        
        if "class" in combined or "班级" in combined:
            return type_templates.get("class_management", [])
        
        if "test" in combined and ("fail" in combined or "失败" in combined):
            return type_templates.get("test_failure", [])
        
        if "bug" in combined or "缺陷" in combined or "错误" in combined:
            return type_templates.get("bug_fix", [])
        
        if "evolution" in combined or "进化" in combined or "deploy" in combined:
            return type_templates.get("evolution_engine", [])
        
        return None
    
    def create_generic_subtasks(self, task: Dict) -> List[Dict]:
        """创建通用子任务"""
        # 通用 5 步子任务
        return [
            {
                "id": f"subtask_{task.get('id')}_01",
                "type": "check",
                "title": "分析任务需求",
                "description": f"父任务：{task.get('title')}",
                "priority": task.get("priority"),
                "estimated_hours": 1,
                "deadline": task.get("deadline"),
                "status": "pending",
                "created_at": datetime.now().isoformat(),
                "parent_task_id": task.get("id"),
                "sequence": 1,
                "tags": task.get("tags", [])
            },
            {
                "id": f"subtask_{task.get('id')}_02",
                "type": "create",
                "title": "制定实施方案",
                "description": f"父任务：{task.get('title')}",
                "priority": task.get("priority"),
                "estimated_hours": 2,
                "deadline": task.get("deadline"),
                "status": "pending",
                "created_at": datetime.now().isoformat(),
                "parent_task_id": task.get("id"),
                "sequence": 2,
                "tags": task.get("tags", [])
            },
            {
                "id": f"subtask_{task.get('id')}_03",
                "type": "develop",
                "title": "实施开发",
                "description": f"父任务：{task.get('title')}",
                "priority": task.get("priority"),
                "estimated_hours": 4,
                "deadline": task.get("deadline"),
                "status": "pending",
                "created_at": datetime.now().isoformat(),
                "parent_task_id": task.get("id"),
                "sequence": 3,
                "tags": task.get("tags", [])
            },
            {
                "id": f"subtask_{task.get('id')}_04",
                "type": "check",
                "title": "测试验证",
                "description": f"父任务：{task.get('title')}",
                "priority": task.get("priority"),
                "estimated_hours": 2,
                "deadline": task.get("deadline"),
                "status": "pending",
                "created_at": datetime.now().isoformat(),
                "parent_task_id": task.get("id"),
                "sequence": 4,
                "tags": task.get("tags", [])
            },
            {
                "id": f"subtask_{task.get('id')}_05",
                "type": "create",
                "title": "文档更新",
                "description": f"父任务：{task.get('title')}",
                "priority": task.get("priority"),
                "estimated_hours": 1,
                "deadline": task.get("deadline"),
                "status": "pending",
                "created_at": datetime.now().isoformat(),
                "parent_task_id": task.get("id"),
                "sequence": 5,
                "tags": task.get("tags", [])
            }
        ]
    
    def add_subtasks_to_queue(self, subtasks: List[Dict]):
        """将子任务添加到队列"""
        self.queue["pending"].extend(subtasks)
        self.save_queue()
        
        print(f"✅ 已添加 {len(subtasks)} 个子任务到队列")
        for subtask in subtasks:
            print(f"  - [{subtask['sequence']}/{subtask['total_subtasks']}] {subtask['title']}")
    
    def process_pending_tasks(self):
        """处理待处理任务，分解宏观任务"""
        pending = self.queue.get("pending", [])
        
        tasks_to_decompose = []
        tasks_to_keep = []
        
        for task in pending:
            # 检查是否是宏观任务（没有子任务标记）
            if "parent_task_id" not in task and "sequence" not in task:
                # 检查是否需要分解
                if task.get("estimated_hours", 0) > 4:  # 超过 4 小时的任务需要分解
                    tasks_to_decompose.append(task)
                else:
                    tasks_to_keep.append(task)
            else:
                tasks_to_keep.append(task)
        
        # 分解宏观任务
        for task in tasks_to_decompose:
            print(f"\n🔪 分解任务：{task['title']} (预计 {task.get('estimated_hours')} 小时)")
            subtasks = self.decompose_task(task)
            
            if subtasks:
                # 将宏观任务标记为已分解
                task["status"] = "decomposed"
                task["subtasks_created"] = len(subtasks)
                
                # 添加到已完成（因为已分解为子任务）
                self.queue["completed"].append(task)
                
                # 添加子任务到队列
                self.add_subtasks_to_queue(subtasks)
        
        # 恢复未分解的任务
        self.queue["pending"] = tasks_to_keep + self.queue["pending"]
        self.save_queue()
        
        return len(tasks_to_decompose)


def main():
    """主入口"""
    print("=" * 60)
    print("🔪 子智能体任务分解器")
    print("=" * 60)
    
    decomposer = SubtaskDecomposer()
    
    # 处理待处理任务
    decomposed_count = decomposer.process_pending_tasks()
    
    print(f"\n📊 统计:")
    print(f"  分解任务数：{decomposed_count}")
    print(f"  待处理任务：{len(decomposer.queue.get('pending', []))}")
    print(f"  运行中任务：{len(decomposer.queue.get('running', []))}")
    print(f"  已完成任务：{len(decomposer.queue.get('completed', []))}")
    
    print("\n" + "=" * 60)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
