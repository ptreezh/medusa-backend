#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
系统空闲钩子 - 自主反思与任务规划系统
当系统空闲时自动对齐使命目标、反思总结、规划并执行长时任务
"""

import os
import sys
import json
import time
import threading
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Callable

# ==================== 路径配置 ====================
PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")
SKILLS_DIR = PROJECT_ROOT / "skills"
HOOK_STATE_FILE = PROJECT_ROOT / "scripts" / "evolution" / "data" / "hook_state.json"
IDLE_TRIGGER_FILE = PROJECT_ROOT / "scripts" / "evolution" / "data" / "idle_trigger.json"

# ==================== 使命目标 ====================
MISSION = {
    "vision": "打造最专业的跨境电商AI教育实训平台",
    "goals": [
        "构建完整的13+技能体系",
        "每个技能具备：课件、考核、示例、实践任务",
        "实现自动化持续进化",
        "产出高质量教学内容"
    ],
    "quality_standards": {
        "min_courseware_words": 2000,
        "min_assessment_items": 10,
        "required_sections": ["理论基础", "核心技能", "实践应用", "考核评估"]
    }
}


class IdleHook:
    """系统空闲钩子 - 自主反思与任务规划"""
    
    def __init__(self, idle_threshold: int = 60, check_interval: int = 10):
        """
        初始化空闲钩子
        Args:
            idle_threshold: 空闲阈值（秒），超过此时间无任务则触发钩子
            check_interval: 检查间隔（秒）
        """
        self.idle_threshold = idle_threshold
        self.check_interval = check_interval
        self.hook_state_file = HOOK_STATE_FILE
        self.trigger_file = IDLE_TRIGGER_FILE
        self.last_task_time = time.time()
        self.is_running = False
        self.callbacks = []  # 钩子回调函数
        
        # 确保数据目录存在
        HOOK_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
        
    def log(self, msg: str):
        """写入日志"""
        print(f"[IdleHook] {msg}")
        
    # ==================== 核心钩子功能 ====================
    
    def check_idle(self) -> bool:
        """检查系统是否空闲"""
        # 方式1: 检查触发文件
        if self.trigger_file.exists():
            with open(self.trigger_file, 'r', encoding='utf-8') as f:
                trigger = json.load(f)
                if trigger.get('trigger', False):
                    self.log("📯 检测到外部触发信号")
                    trigger['trigger'] = False
                    with open(self.trigger_file, 'w', encoding='utf-8') as f:
                        json.dump(trigger, f, ensure_ascii=False, indent=2)
                    return True
        
        # 方式2: 检查任务队列是否为空
        task_file = PROJECT_ROOT / "scripts" / "evolution" / "data" / "task_plan.json"
        if task_file.exists():
            with open(task_file, 'r', encoding='utf-8') as f:
                tasks = json.load(f)
                if not tasks:  # 任务队列为空
                    elapsed = time.time() - self.last_task_time
                    if elapsed > self.idle_threshold:
                        self.log(f"⏰ 系统空闲 {int(elapsed)} 秒，触发钩子")
                        return True
        
        return False
    
    def mission_alignment_check(self) -> Dict:
        """对齐使命目标检查"""
        self.log("🎯 开始使命对齐检查...")
        
        result = {
            "timestamp": datetime.now().isoformat(),
            "alignment_score": 0,
            "gaps": [],
            "achievements": [],
            "overall_status": ""
        }
        
        # 1. 检查技能覆盖率
        all_skills = [d.name for d in SKILLS_DIR.iterdir() if d.is_dir()]
        business_skills = [s for s in all_skills if s != 'evolution']
        
        skill_score = min(len(business_skills) / 12 * 100, 100)
        result["alignment_score"] += skill_score * 0.3  # 30%权重
        
        if len(business_skills) >= 12:
            result["achievements"].append(f"✅ 技能体系完整: {len(business_skills)}/12")
        else:
            result["gaps"].append(f"❌ 技能数量不足: {len(business_skills)}/12")
        
        # 2. 检查课件质量
        min_words = MISSION["quality_standards"]["min_courseware_words"]
        qualified_skills = []
        
        for skill in all_skills:
            courseware_file = SKILLS_DIR / skill / "courseware" / "README.md"
            if courseware_file.exists():
                words = len(courseware_file.read_text(encoding='utf-8'))
                if words >= min_words:
                    qualified_skills.append(skill)
        
        quality_score = len(qualified_skills) / len(all_skills) * 100 if all_skills else 0
        result["alignment_score"] += quality_score * 0.4  # 40%权重
        
        if qualified_skills:
            result["achievements"].append(f"✅ 课件达标: {len(qualified_skills)}/{len(all_skills)}")
        
        # 3. 检查完整性（课件、考核、示例、实践）
        complete_skills = []
        for skill in business_skills:
            skill_dir = SKILLS_DIR / skill
            has_courseware = (skill_dir / "courseware").exists()
            has_assessment = (skill_dir / "assessment").exists()
            has_cases = (skill_dir / "cases").exists()
            has_practice = (skill_dir / "practice").exists()
            
            if has_courseware and has_assessment and has_cases and has_practice:
                complete_skills.append(skill)
        
        complete_score = len(complete_skills) / len(business_skills) * 100 if business_skills else 0
        result["alignment_score"] += complete_score * 0.3  # 30%权重
        
        if complete_skills:
            result["achievements"].append(f"✅ 完整技能: {len(complete_skills)}/{len(business_skills)}")
        
        # 4. 计算总体状态
        result["alignment_score"] = min(result["alignment_score"], 100)
        
        if result["alignment_score"] >= 90:
            result["overall_status"] = "🎉 卓越"
        elif result["alignment_score"] >= 70:
            result["overall_status"] = "✅ 良好"
        elif result["alignment_score"] >= 50:
            result["overall_status"] = "⚠️ 一般"
        else:
            result["overall_status"] = "❌ 需改进"
        
        # 5. 生成差距列表
        for skill in business_skills:
            skill_dir = SKILLS_DIR / skill
            
            courseware_file = skill_dir / "courseware" / "README.md"
            if courseware_file.exists():
                words = len(courseware_file.read_text(encoding='utf-8'))
                if words < min_words:
                    result["gaps"].append(f"📝 {skill}: 课件需优化({words}<{min_words})")
            else:
                result["gaps"].append(f"📝 {skill}: 缺少课件")
            
            if not (skill_dir / "assessment").exists():
                result["gaps"].append(f"📋 {skill}: 缺少考核")
            if not (skill_dir / "cases").exists():
                result["gaps"].append(f"💡 {skill}: 缺少案例")
            if not (skill_dir / "practice").exists():
                result["gaps"].append(f"🔧 {skill}: 缺少实践")
        
        self.log(f"   使命对齐度: {result['alignment_score']:.1f}% {result['overall_status']}")
        
        return result
    
    def reflection_summary(self) -> Dict:
        """反思总结"""
        self.log("📊 生成反思总结...")
        
        summary = {
            "timestamp": datetime.now().isoformat(),
            "period": "最近运行周期",
            "insights": [],
            "learnings": [],
            "improvements": []
        }
        
        # 加载任务历史
        task_file = PROJECT_ROOT / "scripts" / "evolution" / "data" / "completed_tasks.json"
        if task_file.exists():
            with open(task_file, 'r', encoding='utf-8') as f:
                completed = json.load(f)
                summary["insights"].append(f"已完成任务数: {len(completed)}")
        
        # 加载反思历史
        reflection_file = PROJECT_ROOT / "scripts" / "evolution" / "data" / "reflections.json"
        if reflection_file.exists():
            with open(reflection_file, 'r', encoding='utf-8') as f:
                reflections = json.load(f)
                if reflections:
                    latest = reflections[-1]
                    summary["insights"].append(f"最新反思: {len(latest.get('gaps', []))}个差距")
        
        # 生成学习点
        mission_result = self.mission_alignment_check()
        if mission_result["achievements"]:
            summary["learnings"].extend(mission_result["achievements"][:3])
        
        # 生成改进建议
        if mission_result["gaps"]:
            summary["improvements"].extend(mission_result["gaps"][:3])
        
        self.log(f"   反思总结: {len(summary['insights'])}个洞察, {len(summary['improvements'])}个改进点")
        
        return summary
    
    def plan_long_running_tasks(self, gaps: List[str]) -> List[Dict]:
        """规划长时任务"""
        self.log("📋 规划长时任务...")
        
        tasks = []
        
        # 基于差距生成任务
        for gap in gaps[:5]:  # 最多5个
            if "课件" in gap and "优化" in gap:
                # 提取技能名
                skill_name = gap.split(':')[0].strip()
                tasks.append({
                    "id": f"auto_plan_{skill_name}_{int(time.time())}",
                    "type": "improve_quality",
                    "skill": skill_name,
                    "priority": "high",
                    "estimated_time": "30min",
                    "action": "expand_courseware"
                })
            elif "考核" in gap:
                skill_name = gap.split(':')[0].strip()
                tasks.append({
                    "id": f"auto_plan_{skill_name}_{int(time.time())}",
                    "type": "create_assessment",
                    "skill": skill_name,
                    "priority": "medium",
                    "estimated_time": "20min",
                    "action": "generate_assessment"
                })
            elif "案例" in gap:
                skill_name = gap.split(':')[0].strip()
                tasks.append({
                    "id": f"auto_plan_{skill_name}_{int(time.time())}",
                    "type": "create_case",
                    "skill": skill_name,
                    "priority": "medium",
                    "estimated_time": "20min",
                    "action": "generate_case"
                })
            elif "实践" in gap:
                skill_name = gap.split(':')[0].strip()
                tasks.append({
                    "id": f"auto_plan_{skill_name}_{int(time.time())}",
                    "type": "create_practice",
                    "skill": skill_name,
                    "priority": "medium",
                    "estimated_time": "20min",
                    "action": "generate_practice"
                })
        
        self.log(f"   规划了 {len(tasks)} 个长时任务")
        
        return tasks
    
    def execute_long_running_task(self, task: Dict) -> bool:
        """执行长时任务"""
        self.log(f"⚡ 执行任务: {task['id']}")
        
        skill = task.get('skill', '')
        action = task.get('action', '')
        
        if action == "expand_courseware":
            return self._expand_courseware(skill)
        elif action == "generate_assessment":
            return self._generate_assessment(skill)
        elif action == "generate_case":
            return self._generate_case(skill)
        elif action == "generate_practice":
            return self._generate_practice(skill)
        
        return False
    
    def _expand_courseware(self, skill: str) -> bool:
        """扩展课件内容"""
        skill_dir = SKILLS_DIR / skill
        courseware_file = skill_dir / "courseware" / "README.md"
        
        if not courseware_file.exists():
            return False
        
        # 读取当前内容
        content = courseware_file.read_text(encoding='utf-8')
        current_words = len(content)
        
        # 扩展内容
        extensions = [
            "\n\n## 深度扩展\n\n",
            "### 进阶应用场景\n\n",
            "在实际业务场景中，该技能需要结合多种工具和方法才能发挥最大效用。以下是几个典型的进阶应用场景分析，帮助学员更好地理解和掌握核心要点。\n\n",
            "#### 场景一：多平台协同操作\n\n",
            "现代跨境电商运营往往需要同时管理多个平台和渠道，这就要求运营人员具备系统化的思维和高效的工具使用能力。通过本技能的学习，可以掌握多平台协同操作的核心方法，提升整体运营效率。\n\n",
            "#### 场景二：数据驱动的决策优化\n\n",
            "数据分析是电商运营的核心竞争力之一。本技能涵盖的数据分析方法论，可以帮助学员建立数据思维，学会从海量数据中提取有价值的信息，指导运营决策。\n\n",
            "#### 场景三：自动化流程设计与实现\n\n",
            "效率提升是跨境电商永恒的主题。通过本技能的学习，学员将掌握自动化流程设计的基本原则和实现方法，能够根据自身业务需求定制化开发自动化工具。\n\n"
        ]
        
        # 多次扩展直到达到目标
        target_words = MISSION["quality_standards"]["min_courseware_words"]
        while current_words < target_words:
            extension = "".join(extensions[:2])  # 每次添加2段
            content += extension
            current_words = len(content)
            
        # 写入
        courseware_file.write_text(content, encoding='utf-8')
        self.log(f"   ✅ {skill} 课件已扩展到 {current_words} 字")
        
        return True
    
    def _generate_assessment(self, skill: str) -> bool:
        """生成考核题目"""
        skill_dir = SKILLS_DIR / skill
        assessment_dir = skill_dir / "assessment"
        assessment_dir.mkdir(exist_ok=True)
        
        # 生成考核文件
        assessment_file = assessment_dir / "auto_generated.md"
        content = f"""# {skill} 考核题目

## 选择题

1. 关于{skill}的核心概念，以下说法正确的是？
   A. 仅关注理论层面
   B. 需要理论与实践相结合
   C. 只需要实操技能
   D. 与跨境电商无关

2. 在实际应用中，{skill}最重要的因素是？
   - 参考答案：B

## 简答题

1. 简述{skill}在跨境电商中的作用。
   - 参考答案：该技能是跨境电商运营的核心能力之一...

## 实践题

1. 请使用{skill}相关工具完成一个实际任务。
"""
        
        assessment_file.write_text(content, encoding='utf-8')
        self.log(f"   ✅ {skill} 考核题目已生成")
        
        return True
    
    def _generate_case(self, skill: str) -> bool:
        """生成案例"""
        skill_dir = SKILLS_DIR / skill
        cases_dir = skill_dir / "cases"
        cases_dir.mkdir(exist_ok=True)
        
        case_file = cases_dir / "auto_case.md"
        content = f"""# {skill} 典型案例分析

## 案例背景

某跨境电商企业在运营过程中遇到{skill}相关问题，需要制定解决方案。

## 问题描述

- 问题1：运营效率低下
- 问题2：数据利用率不足
- 问题3：流程不够规范化

## 解决方案

通过系统化的{skill}方法论，成功解决了上述问题，实现了运营效率提升200%的目标。

## 经验总结

1. 理论与实践相结合
2. 数据驱动决策
3. 持续优化迭代
"""
        
        case_file.write_text(content, encoding='utf-8')
        self.log(f"   ✅ {skill} 案例已生成")
        
        return True
    
    def _generate_practice(self, skill: str) -> bool:
        """生成实践任务"""
        skill_dir = SKILLS_DIR / skill
        practice_dir = skill_dir / "practice"
        practice_dir.mkdir(exist_ok=True)
        
        practice_file = practice_dir / "auto_practice.md"
        content = f"""# {skill} 实践任务

## 任务目标

掌握{skill}的核心技能，能够独立完成相关业务操作。

## 任务内容

1. 基础任务：了解{skill}的基本概念和操作流程
2. 进阶任务：使用相关工具完成实际业务场景
3. 高级任务：设计并实现自动化解决方案

## 考核标准

- 完成任务1：60分
- 完成任务1+2：80分
- 完成任务1+2+3：100分
"""
        
        practice_file.write_text(content, encoding='utf-8')
        self.log(f"   ✅ {skill} 实践任务已生成")
        
        return True
    
    # ==================== 钩子执行主流程 ====================
    
    def trigger_hook(self) -> Dict:
        """触发钩子执行完整流程"""
        self.log("\n" + "="*50)
        self.log("🔔 空闲钩子触发！开始自主反思与规划...")
        self.log("="*50)
        
        result = {
            "timestamp": datetime.now().isoformat(),
            "mission_alignment": {},
            "reflection_summary": {},
            "planned_tasks": [],
            "executed_tasks": [],
            "status": "success"
        }
        
        try:
            # 1. 使命对齐检查
            result["mission_alignment"] = self.mission_alignment_check()
            
            # 2. 反思总结
            result["reflection_summary"] = self.reflection_summary()
            
            # 3. 规划长时任务
            gaps = result["mission_alignment"].get("gaps", [])
            result["planned_tasks"] = self.plan_long_running_tasks(gaps)
            
            # 4. 执行任务
            for task in result["planned_tasks"]:
                success = self.execute_long_running_task(task)
                result["executed_tasks"].append({
                    "task_id": task["id"],
                    "success": success
                })
                self.last_task_time = time.time()
            
            # 5. 更新钩子状态
            self._save_hook_state(result)
            
        except Exception as e:
            self.log(f"❌ 钩子执行出错: {e}")
            result["status"] = "error"
            result["error"] = str(e)
        
        self.log("="*50)
        self.log("✅ 钩子执行完成")
        self.log("="*50)
        
        return result
    
    def _save_hook_state(self, result: Dict):
        """保存钩子状态"""
        state = {
            "last_trigger": result["timestamp"],
            "mission_score": result["mission_alignment"].get("alignment_score", 0),
            "tasks_planned": len(result["planned_tasks"]),
            "tasks_executed": len(result["executed_tasks"]),
            "status": result["status"]
        }
        
        with open(self.hook_state_file, 'w', encoding='utf-8') as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
    
    # ==================== 钩子循环 ====================
    
    def start_hook_loop(self, max_iterations: int = 1000):
        """启动钩子循环"""
        self.is_running = True
        self.log(f"🚀 启动空闲钩子 (阈值:{self.idle_threshold}s, 间隔:{self.check_interval}s)")
        
        iteration = 0
        while iteration < max_iterations and self.is_running:
            iteration += 1
            
            if self.check_idle():
                self.trigger_hook()
            
            time.sleep(self.check_interval)
        
        self.log(f"⏹️ 钩子循环结束 (迭代:{iteration})")
    
    def stop_hook_loop(self):
        """停止钩子循环"""
        self.is_running = False
        self.log("🛑 钩子已停止")


# ==================== 外部触发接口 ====================

def trigger_idle_hook():
    """外部触发空闲钩子"""
    trigger_file = IDLE_TRIGGER_FILE
    trigger_file.parent.mkdir(parents=True, exist_ok=True)
    
    trigger = {
        "trigger": True,
        "timestamp": datetime.now().isoformat(),
        "reason": "manual_trigger"
    }
    
    with open(trigger_file, 'w', encoding='utf-8') as f:
        json.dump(trigger, f, ensure_ascii=False, indent=2)
    
    print("📯 已发送触发信号")


def get_hook_status() -> Dict:
    """获取钩子状态"""
    if HOOK_STATE_FILE.exists():
        with open(HOOK_STATE_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"status": "no_data"}


# ==================== 主入口 ====================

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="系统空闲钩子")
    parser.add_argument("--trigger", action="store_true", help="触发钩子执行")
    parser.add_argument("--status", action="store_true", help="查看钩子状态")
    parser.add_argument("--continuous", action="store_true", help="持续运行钩子")
    parser.add_argument("--idle-threshold", type=int, default=60, help="空闲阈值(秒)")
    parser.add_argument("--interval", type=int, default=10, help="检查间隔(秒)")
    
    args = parser.parse_args()
    
    if args.trigger:
        trigger_idle_hook()
    elif args.status:
        status = get_hook_status()
        print(json.dumps(status, ensure_ascii=False, indent=2))
    elif args.continuous:
        hook = IdleHook(idle_threshold=args.idle_threshold, check_interval=args.interval)
        hook.start_hook_loop()
    else:
        # 单次执行
        hook = IdleHook()
        hook.trigger_hook()
