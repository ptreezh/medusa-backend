#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
智能任务规划引擎 v1.0
真正的计划任务系统：规划 → 执行 → 标记完成 → 追踪进度
"""

import os
import sys
import json
import time
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
from collections import defaultdict

# ==================== 路径配置 ====================
PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")
SKILLS_DIR = PROJECT_ROOT / "skills"
TASK_PLAN_FILE = PROJECT_ROOT / "scripts" / "evolution" / "data" / "task_plan.json"

# ==================== 任务规划器 ====================
class TaskPlanner:
    """智能任务规划器"""
    
    def __init__(self):
        self.tasks = self.load_tasks()
        self.completed_tasks = self.load_completed()
        
    def load_tasks(self) -> Dict:
        """加载任务计划"""
        if TASK_PLAN_FILE.exists():
            with open(TASK_PLAN_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        # 创建并保存默认计划
        default_plan = self._create_default_plan()
        self.save_to_file(default_plan)
        return default_plan
    
    def save_to_file(self, tasks: Dict):
        """保存任务计划到文件"""
        TASK_PLAN_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(TASK_PLAN_FILE, 'w', encoding='utf-8') as f:
            json.dump(tasks, f, ensure_ascii=False, indent=2)
    
    def load_completed(self) -> List[str]:
        """加载已完成任务"""
        completed_file = TASK_PLAN_FILE.parent / "completed_tasks.json"
        if completed_file.exists():
            with open(completed_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def save_completed(self):
        """保存已完成任务"""
        completed_file = TASK_PLAN_FILE.parent / "completed_tasks.json"
        with open(completed_file, 'w', encoding='utf-8') as f:
            json.dump(self.completed_tasks, f, ensure_ascii=False, indent=2)
    
    def _create_default_plan(self) -> Dict:
        """创建默认任务计划"""
        # 扫描技能目录
        skill_dirs = [d for d in SKILLS_DIR.iterdir() if d.is_dir() and d.name != 'evolution']
        
        tasks = {
            "version": "1.0",
            "created": datetime.now().isoformat(),
            "phases": [
                {
                    "name": "第一阶段：基础文件检查",
                    "tasks": [],
                    "status": "pending"
                },
                {
                    "name": "第二阶段：课程内容完善",
                    "tasks": [],
                    "status": "pending"
                },
                {
                    "name": "第三阶段：质量提升",
                    "tasks": [],
                    "status": "pending"
                }
            ]
        }
        
        # 为每个技能创建任务
        for skill_dir in skill_dirs:
            skill_name = skill_dir.name
            
            # 第一阶段：检查文件
            tasks["phases"][0]["tasks"].append({
                "id": f"check_{skill_name}",
                "name": f"检查 {skill_name} 基础文件",
                "skill": skill_name,
                "action": "check_files",
                "status": "pending"
            })
            
            # 第二阶段：课件
            courseware_dir = skill_dir / "courseware"
            if not courseware_dir.exists() or not list(courseware_dir.glob("*.md")):
                tasks["phases"][1]["tasks"].append({
                    "id": f"courseware_{skill_name}",
                    "name": f"创建 {skill_name} 课程课件",
                    "skill": skill_name,
                    "action": "create_courseware",
                    "status": "pending"
                })
            
            # 第二阶段：考核
            assessment_dir = skill_dir / "assessment"
            if not assessment_dir.exists() or not list(assessment_dir.glob("*.md")):
                tasks["phases"][1]["tasks"].append({
                    "id": f"assessment_{skill_name}",
                    "name": f"创建 {skill_name} 考核标准",
                    "skill": skill_name,
                    "action": "create_assessment",
                    "status": "pending"
                })
            
            # 第二阶段：示例
            examples_dir = PROJECT_ROOT / "examples"
            if examples_dir.exists():
                example_file = examples_dir / f"{skill_name}_example.py"
                if not example_file.exists():
                    tasks["phases"][1]["tasks"].append({
                        "id": f"example_{skill_name}",
                        "name": f"创建 {skill_name} 示例代码",
                        "skill": skill_name,
                        "action": "create_example",
                        "status": "pending"
                    })
        
        # 第三阶段：质量提升
        tasks["phases"][2]["tasks"].append({
            "id": "quality_review",
            "name": "代码质量审查",
            "skill": "all",
            "action": "quality_review",
            "status": "pending"
        })
        
        tasks["phases"][2]["tasks"].append({
            "id": "docs_improve",
            "name": "文档改进",
            "skill": "all",
            "action": "improve_docs",
            "status": "pending"
        })
        
        return tasks
    
    def save(self):
        """保存任务计划"""
        with open(TASK_PLAN_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=2)
    
    def get_next_task(self) -> Optional[Dict]:
        """获取下一个待执行任务"""
        for phase in self.tasks["phases"]:
            if phase["status"] == "completed":
                continue
            for task in phase["tasks"]:
                if task["status"] == "pending" and task["id"] not in self.completed_tasks:
                    return task
        return None
    
    def mark_complete(self, task_id: str):
        """标记任务完成"""
        for phase in self.tasks["phases"]:
            for task in phase["tasks"]:
                if task["id"] == task_id:
                    task["status"] = "completed"
                    self.completed_tasks.append(task_id)
                    break
        self.save()
        self.save_completed()
    
    def get_progress(self) -> Dict:
        """获取进度"""
        total = 0
        completed = 0
        for phase in self.tasks["phases"]:
            for task in phase["tasks"]:
                total += 1
                if task["status"] == "completed" or task["id"] in self.completed_tasks:
                    completed += 1
        return {
            "total": total,
            "completed": completed,
            "progress": round(completed / total * 100, 1) if total > 0 else 0
        }
    
    def print_plan(self):
        """打印任务计划"""
        print("\n" + "="*60)
        print("📋 智能任务规划系统")
        print("="*60)
        
        progress = self.get_progress()
        print(f"\n📊 总体进度: {progress['completed']}/{progress['total']} ({progress['progress']}%)")
        
        for phase in self.tasks["phases"]:
            print(f"\n🔹 {phase['name']}")
            print("-" * 40)
            
            phase_completed = sum(1 for t in phase["tasks"] if t["status"] == "completed" or t["id"] in self.completed_tasks)
            phase_total = len(phase["tasks"])
            print(f"   进度: {phase_completed}/{phase_total}")
            
            for task in phase["tasks"]:
                status_icon = "✅" if (task["status"] == "completed" or task["id"] in self.completed_tasks) else "⏳"
                print(f"   {status_icon} {task['name']}")
        
        print("\n" + "="*60)

# ==================== 主程序 ====================
def main():
    planner = TaskPlanner()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "--plan":
            planner.print_plan()
        elif sys.argv[1] == "--progress":
            progress = planner.get_progress()
            print(f"进度: {progress['completed']}/{progress['total']} ({progress['progress']}%)")
        elif sys.argv[1] == "--next":
            task = planner.get_next_task()
            if task:
                print(json.dumps(task, ensure_ascii=False, indent=2))
            else:
                print("所有任务已完成！")
        elif sys.argv[1] == "--complete":
            if len(sys.argv) > 2:
                planner.mark_complete(sys.argv[2])
                print(f"任务 {sys.argv[2]} 已标记完成")
                planner.print_plan()
    else:
        planner.print_plan()

if __name__ == "__main__":
    main()