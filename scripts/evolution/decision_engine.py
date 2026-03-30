#!/usr/bin/env python3
"""
进化决策引擎 - 智能判断需要做什么
位置：scripts/evolution/decision_engine.py
"""

import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")

def analyze_project_state():
    """分析项目当前状态"""

    # 读取 feature_list.json
    feature_file = PROJECT_ROOT / "feature_list.json"
    features = {}
    if feature_file.exists():
        with open(feature_file, 'r', encoding='utf-8') as f:
            features = json.load(f)

    # 统计完成情况
    total = len(features.get("features", []))
    completed = sum(1 for f in features.get("features", [])
                   if f.get("status") == "completed")

    # 读取进度日志
    progress_file = PROJECT_ROOT / "progress.md"
    last_update = None
    if progress_file.exists():
        content = progress_file.read_text(encoding='utf-8')
        # 提取最后更新时间
        for line in content.split('\n'):
            if '更新日期' in line or '## 当前焦点' in line:
                last_update = line

    return {
        "total_features": total,
        "completed": completed,
        "completion_rate": completed / total if total > 0 else 0,
        "last_update": last_update
    }

def decide_evolution_action(state):
    """决定进化动作"""

    completion_rate = state["completion_rate"]

    if completion_rate >= 0.95:
        return {
            "action": "polish",
            "priority": "low",
            "description": "打磨细节，提升质量"
        }
    elif completion_rate >= 0.7:
        return {
            "action": "complete",
            "priority": "high",
            "description": "完成剩余功能"
        }
    elif completion_rate >= 0.3:
        return {
            "action": "accelerate",
            "priority": "high",
            "description": "加速开发进度"
        }
    else:
        return {
            "action": "bootstrap",
            "priority": "critical",
            "description": "启动基础架构"
        }

def generate_task_list(action, state):
    """生成具体任务列表"""

    tasks = []

    if action == "polish":
        tasks = [
            {"task": "检查并修复文档格式", "priority": 1},
            {"task": "优化代码注释", "priority": 2},
            {"task": "完善示例代码", "priority": 3}
        ]
    elif action == "complete":
        tasks = [
            {"task": "检查未完成的功能", "priority": 1},
            {"task": "补充测试用例", "priority": 2},
            {"task": "更新文档", "priority": 3}
        ]
    elif action == "accelerate":
        tasks = [
            {"task": "创建基础文件结构", "priority": 1},
            {"task": "实现核心功能", "priority": 2},
            {"task": "添加示例", "priority": 3}
        ]
    else:
        tasks = [
            {"task": "初始化项目结构", "priority": 1},
            {"task": "配置开发环境", "priority": 2},
            {"task": "创建基础文档", "priority": 3}
        ]

    return tasks

def main():
    """主入口"""
    state = analyze_project_state()
    decision = decide_evolution_action(state)
    tasks = generate_task_list(decision["action"], state)

    result = {
        "timestamp": datetime.now().isoformat(),
        "project_state": state,
        "decision": decision,
        "tasks": tasks
    }

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return result

if __name__ == "__main__":
    main()
