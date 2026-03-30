#!/usr/bin/env python3
"""
OpenCLAW风格记忆管理系统
位置: scripts/evolution/memory_manager.py
"""

import json
import os
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any

PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")
EVOLUTION_DIR = PROJECT_ROOT / ".evolution"
MEMORY_DIR = EVOLUTION_DIR / "memory"


class MemoryManager:
    """记忆管理器 - 负责所有记忆的读写操作"""
    
    def __init__(self):
        self.evolution_dir = EVOLUTION_DIR
        self.memory_dir = MEMORY_DIR
        self._ensure_directories()
    
    def _ensure_directories(self):
        """确保必要目录存在"""
        self.memory_dir.mkdir(parents=True, exist_ok=True)
    
    # ==================== 身份文件操作 ====================
    
    def load_identity(self) -> Dict[str, str]:
        """加载身份文件"""
        files = {
            "soul": self.evolution_dir / "soul.md",
            "user": self.evolution_dir / "user.md",
            "agents": self.evolution_dir / "agents.md"
        }
        
        identity = {}
        for key, path in files.items():
            if path.exists():
                with open(path, 'r', encoding='utf-8') as f:
                    identity[key] = f.read()
            else:
                identity[key] = f"# {key.upper()}\n\n未找到定义文件"
        
        return identity
    
    def load_soul(self) -> str:
        """加载SOUL.md"""
        soul_path = self.evolution_dir / "soul.md"
        if soul_path.exists():
            with open(soul_path, 'r', encoding='utf-8') as f:
                return f.read()
        return ""
    
    # ==================== 记忆文件操作 ====================
    
    def get_today_log_path(self) -> Path:
        """获取今日日志文件路径"""
        today = datetime.now().strftime("%Y-%m-%d")
        return self.memory_dir / f"{today}.md"
    
    def init_daily_log(self):
        """初始化今日日志"""
        log_path = self.get_today_log_path()
        if not log_path.exists():
            header = f"""# {datetime.now().strftime('%Y-%m-%d')} 工作日志

## 概述
- **日期**: {datetime.now().strftime('%Y-%m-%d')}
- **进化引擎**: StigmergyEBEdu-Evolution-Engine v3.0

---

"""
            with open(log_path, 'w', encoding='utf-8') as f:
                f.write(header)
    
    def append_to_daily_log(self, entry: str):
        """追加内容到今日日志"""
        log_path = self.get_today_log_path()
        if not log_path.exists():
            self.init_daily_log()
        
        with open(log_path, 'a', encoding='utf-8') as f:
            f.write(entry)
    
    def load_recent_logs(self, days: int = 7) -> List[Dict[str, Any]]:
        """加载近期日志"""
        logs = []
        cutoff = datetime.now() - timedelta(days=days)
        
        for log_file in self.memory_dir.glob("*.md"):
            if log_file.name == "memory.md" or log_file.name == "lessons.md":
                continue
            
            try:
                file_date = datetime.strptime(log_file.stem, "%Y-%m-%d")
                if file_date >= cutoff:
                    with open(log_file, 'r', encoding='utf-8') as f:
                        logs.append({
                            "date": log_file.stem,
                            "content": f.read(),
                            "path": str(log_file)
                        })
            except ValueError:
                continue
        
        return sorted(logs, key=lambda x: x["date"])
    
    # ==================== 长期记忆操作 ====================
    
    def load_longterm_memory(self) -> str:
        """加载长期记忆"""
        memory_path = self.evolution_dir / "memory.md"
        if memory_path.exists():
            with open(memory_path, 'r', encoding='utf-8') as f:
                return f.read()
        return ""
    
    def append_to_memory(self, content: str):
        """追加到长期记忆"""
        memory_path = self.evolution_dir / "memory.md"
        with open(memory_path, 'a', encoding='utf-8') as f:
            f.write(content)
    
    # ==================== 经验教训操作 ====================
    
    def load_lessons(self) -> str:
        """加载经验教训"""
        lessons_path = self.evolution_dir / "lessons.md"
        if lessons_path.exists():
            with open(lessons_path, 'r', encoding='utf-8') as f:
                return f.read()
        return ""
    
    def add_lesson(self, scenario: str, reason: str, lesson: str, fix: str):
        """添加经验教训"""
        lessons_path = self.evolution_dir / "lessons.md"
        
        entry = f"""
### {datetime.now().strftime('%Y-%m-%d %H:%M')}
- **场景**: {scenario}
- **原因**: {reason}
- **教训**: {lesson}
- **改进**: {fix}

---
"""
        
        with open(lessons_path, 'a', encoding='utf-8') as f:
            f.write(entry)
    
    # ==================== 突破记录操作 ====================
    
    def load_breakthroughs(self) -> str:
        """加载突破记录"""
        breakthroughs_path = self.evolution_dir / "breakthroughs.md"
        if breakthroughs_path.exists():
            with open(breakthroughs_path, 'r', encoding='utf-8') as f:
                return f.read()
        return ""
    
    def add_breakthrough(self, trigger: str, method: str, result: str, reflection: str = ""):
        """添加突破记录"""
        breakthroughs_path = self.evolution_dir / "breakthroughs.md"
        
        entry = f"""
### {datetime.now().strftime('%Y-%m-%d %H:%M')}
- **触发**: {trigger}
- **方法**: {method}
- **结果**: {result}
- **反思**: {reflection}

"""
        
        with open(breakthroughs_path, 'a', encoding='utf-8') as f:
            f.write(entry)
    
    # ==================== 状态操作 ====================
    
    def load_state(self) -> Dict:
        """加载进化状态"""
        state_path = self.evolution_dir / "state.json"
        if state_path.exists():
            with open(state_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return self._default_state()
    
    def save_state(self, state: Dict):
        """保存进化状态"""
        state_path = self.evolution_dir / "state.json"
        state_path.parent.mkdir(parents=True, exist_ok=True)
        
        state["last_update"] = datetime.now().isoformat()
        
        with open(state_path, 'w', encoding='utf-8') as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
    
    def _default_state(self) -> Dict:
        """默认状态"""
        return {
            "version": "3.0",
            "session_start": datetime.now().isoformat(),
            "consecutive_failures": 0,
            "total_tasks": 0,
            "completed_tasks": 0,
            "failed_tasks": 0,
            "quality_scores": [],
            "failed_strategies": {},
            "repeated_actions": {},
            "in_thinking_rut": False,
            "last_breakthrough": None,
            "memory_consolidated": False
        }
    
    # ==================== 队列操作 ====================
    
    def load_queue(self) -> Dict:
        """加载任务队列"""
        queue_path = self.evolution_dir / "queue.json"
        if queue_path.exists():
            with open(queue_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"pending": [], "running": [], "completed": [], "failed": []}
    
    def save_queue(self, queue: Dict):
        """保存任务队列"""
        queue_path = self.evolution_dir / "queue.json"
        queue_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(queue_path, 'w', encoding='utf-8') as f:
            json.dump(queue, f, ensure_ascii=False, indent=2)
    
    # ==================== 统计操作 ====================
    
    def get_statistics(self) -> Dict:
        """获取进化统计"""
        state = self.load_state()
        queue = self.load_queue()
        
        return {
            "session_duration": self._calculate_duration(state.get("session_start")),
            "total_tasks": state.get("total_tasks", 0),
            "completed_tasks": state.get("completed_tasks", 0),
            "failed_tasks": state.get("failed_tasks", 0),
            "success_rate": self._calculate_success_rate(state),
            "avg_quality_score": self._calculate_avg_quality(state),
            "consecutive_failures": state.get("consecutive_failures", 0),
            "in_thinking_rut": state.get("in_thinking_rut", False),
            "pending_tasks": len(queue.get("pending", [])),
            "running_tasks": len(queue.get("running", []))
        }
    
    def _calculate_duration(self, start_iso: str) -> str:
        """计算运行时长"""
        if not start_iso:
            return "未知"
        
        try:
            start = datetime.fromisoformat(start_iso)
            delta = datetime.now() - start
            hours = int(delta.total_seconds() // 3600)
            minutes = int((delta.total_seconds() % 3600) // 60)
            return f"{hours}小时{minutes}分钟"
        except:
            return "未知"
    
    def _calculate_success_rate(self, state: Dict) -> float:
        """计算成功率"""
        total = state.get("completed_tasks", 0) + state.get("failed_tasks", 0)
        if total == 0:
            return 0.0
        return state.get("completed_tasks", 0) / total
    
    def _calculate_avg_quality(self, state: Dict) -> float:
        """计算平均质量分数"""
        scores = state.get("quality_scores", [])
        if not scores:
            return 0.0
        return sum(scores) / len(scores)


# 便捷函数
def log_task_execution(task: str, result: str, quality_score: float = 0.0):
    """记录任务执行（便捷函数）"""
    manager = MemoryManager()
    manager.init_daily_log()
    
    quality_emoji = "🟢" if quality_score >= 90 else ("🟡" if quality_score >= 85 else "🔴")
    
    entry = f"""### {datetime.now().strftime('%H:%M')} - {task}
- **结果**: {result} {quality_emoji}
- **质量分数**: {quality_score}%
- **时间戳**: {datetime.now().isoformat()}

"""
    
    manager.append_to_daily_log(entry)
    
    # 更新状态
    state = manager.load_state()
    state["total_tasks"] = state.get("total_tasks", 0) + 1
    
    if "成功" in result:
        state["completed_tasks"] = state.get("completed_tasks", 0) + 1
        state["consecutive_failures"] = 0
    else:
        state["failed_tasks"] = state.get("failed_tasks", 0) + 1
        state["consecutive_failures"] = state.get("consecutive_failures", 0) + 1
    
    if quality_score > 0:
        state["quality_scores"] = state.get("quality_scores", []) + [quality_score]
        # 保持最近20个分数
        if len(state["quality_scores"]) > 20:
            state["quality_scores"] = state["quality_scores"][-20:]
    
    manager.save_state(state)


if __name__ == "__main__":
    # 测试
    manager = MemoryManager()
    
    print("=== 记忆管理系统测试 ===")
    print(f"1. 加载身份文件: {list(manager.load_identity().keys())}")
    print(f"2. 初始化今日日志: {manager.get_today_log_path().name}")
    print(f"3. 加载状态: {manager.load_state().get('version')}")
    print(f"4. 获取统计: {manager.get_statistics()}")
    print("\n测试完成!")
