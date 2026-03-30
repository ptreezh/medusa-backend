#!/usr/bin/env python3
"""
OpenCLAW风格心跳机制
位置: scripts/evolution/heartbeat.py
"""

import json
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Any
import sys

PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")
EVOLUTION_DIR = PROJECT_ROOT / ".evolution"
HEARTBEAT_STATE = EVOLUTION_DIR / "heartbeat-state.json"

# 心跳间隔配置（秒）
INTERVALS = {
    "health": 1800,      # 健康检查: 30分钟
    "tasks": 300,        # 任务检查: 5分钟
    "memory": 3600,     # 记忆同步: 1小时
    "reflection": 7200,  # 自我反思: 2小时
    "consolidation": 86400  # 记忆整合: 24小时
}


class HeartbeatManager:
    """心跳管理器 - 批次执行检查任务，避免重复"""
    
    def __init__(self):
        self.state_file = HEARTBEAT_STATE
        self.evolution_dir = EVOLUTION_DIR
        self._ensure_state_file()
    
    def _ensure_state_file(self):
        """确保状态文件存在"""
        if not self.state_file.exists():
            self._init_state()
    
    def _init_state(self):
        """初始化状态"""
        self.evolution_dir.mkdir(parents=True, exist_ok=True)
        state = {
            "last_heartbeat": None,
            "checks": {
                "health": {"last_run": None, "count": 0},
                "tasks": {"last_run": None, "count": 0},
                "memory": {"last_run": None, "count": 0},
                "reflection": {"last_run": None, "count": 0},
                "consolidation": {"last_run": None, "count": 0}
            },
            "pending_alerts": [],
            "errors": []
        }
        self._save_state(state)
    
    def _load_state(self) -> Dict:
        """加载状态"""
        if self.state_file.exists():
            with open(self.state_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return self._init_state()
    
    def _save_state(self, state: Dict):
        """保存状态"""
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.state_file, 'w', encoding='utf-8') as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
    
    def should_run(self, check_name: str) -> bool:
        """判断是否应该执行检查"""
        state = self._load_state()
        
        if check_name not in state["checks"]:
            return True
        
        last_run = state["checks"][check_name].get("last_run")
        if not last_run:
            return True
        
        try:
            last_time = datetime.fromisoformat(last_run)
            elapsed = (datetime.now() - last_time).total_seconds()
            return elapsed >= INTERVALS.get(check_name, 1800)
        except:
            return True
    
    def run_check(self, check_name: str, check_func) -> Dict[str, Any]:
        """运行检查"""
        state = self._load_state()
        now = datetime.now().isoformat()
        
        # 检查是否应该运行
        if not self.should_run(check_name):
            return {
                "skipped": True,
                "reason": "未到执行时间",
                "next_run": self._next_run_time(check_name, state)
            }
        
        # 执行检查
        try:
            result = check_func()
            
            # 更新状态
            state["checks"][check_name] = {
                "last_run": now,
                "count": state["checks"][check_name].get("count", 0) + 1,
                "last_result": "success"
            }
            self._save_state(state)
            
            return {
                "skipped": False,
                "executed": True,
                "result": result,
                "timestamp": now
            }
        except Exception as e:
            # 记录错误
            state["errors"].append({
                "check": check_name,
                "error": str(e),
                "timestamp": now
            })
            # 保留最近10个错误
            if len(state["errors"]) > 10:
                state["errors"] = state["errors"][-10:]
            self._save_state(state)
            
            return {
                "skipped": False,
                "executed": False,
                "error": str(e),
                "timestamp": now
            }
    
    def _next_run_time(self, check_name: str, state: Dict) -> str:
        """计算下次运行时间"""
        last_run = state["checks"][check_name].get("last_run")
        if not last_run:
            return "立即"
        
        try:
            last_time = datetime.fromisoformat(last_run)
            next_time = last_time + timedelta(seconds=INTERVALS.get(check_name, 1800))
            delta = next_time - datetime.now()
            
            if delta.total_seconds() <= 0:
                return "立即"
            
            hours = int(delta.total_seconds() // 3600)
            minutes = int((delta.total_seconds() % 3600) // 60)
            
            return f"{hours}小时{minutes}分钟"
        except:
            return "未知"
    
    def heartbeat(self) -> Dict[str, Any]:
        """执行完整心跳"""
        state = self._load_state()
        now = datetime.now().isoformat()
        
        results = {
            "timestamp": now,
            "checks_performed": [],
            "checks_skipped": [],
            "alerts": []
        }
        
        # 定义检查函数
        from memory_manager import MemoryManager
        mm = MemoryManager()
        
        def check_health():
            """健康检查"""
            issues = []
            
            # 检查关键文件
            critical_files = [
                PROJECT_ROOT / "progress_log.md",
                PROJECT_ROOT / "feature_list.json",
                self.evolution_dir / "soul.md"
            ]
            
            for f in critical_files:
                if not f.exists():
                    issues.append(f"缺失文件: {f.name}")
            
            # 检查状态文件
            state_file = self.evolution_dir / "state.json"
            if state_file.exists():
                with open(state_file, 'r', encoding='utf-8') as f:
                    evol_state = json.load(f)
                
                last_update = evol_state.get("last_update")
                if last_update:
                    try:
                        last_time = datetime.fromisoformat(last_update)
                        elapsed = (datetime.now() - last_time).total_seconds()
                        if elapsed > 7200:  # 2小时无更新
                            issues.append("状态文件超过2小时无更新")
                    except:
                        pass
            
            return {
                "healthy": len(issues) == 0,
                "issues": issues
            }
        
        def check_tasks():
            """任务队列检查"""
            queue = mm.load_queue()
            
            # 检查超时任务
            now_dt = datetime.now()
            for task in list(queue.get("running", [])):
                start_time = datetime.fromisoformat(task.get("start_time", now_dt.isoformat()))
                if (now_dt - start_time).total_seconds() > 600:  # 10分钟超时
                    task["status"] = "timeout"
                    queue["failed"].append(task)
                    queue["running"].remove(task)
            
            mm.save_queue(queue)
            
            return {
                "pending": len(queue.get("pending", [])),
                "running": len(queue.get("running", [])),
                "failed": len(queue.get("failed", []))
            }
        
        def check_memory():
            """记忆同步检查"""
            # 检查今日日志是否存在
            mm.init_daily_log()
            
            # 获取统计
            stats = mm.get_statistics()
            
            return {
                "memory_ok": True,
                "session_duration": stats.get("session_duration"),
                "tasks_processed": stats.get("total_tasks")
            }
        
        def check_reflection():
            """自我反思检查"""
            state = mm.load_state()
            
            # 检查连续失败
            consecutive_fail = state.get("consecutive_failures", 0)
            
            return {
                "consecutive_failures": consecutive_fail,
                "needs_reflection": consecutive_fail >= 3,
                "in_thinking_rut": state.get("in_thinking_rut", False)
            }
        
        # 执行各项检查
        checks = [
            ("health", check_health),
            ("tasks", check_tasks),
            ("memory", check_memory),
            ("reflection", check_reflection)
        ]
        
        for check_name, check_func in checks:
            result = self.run_check(check_name, check_func)
            
            if result.get("skipped"):
                results["checks_skipped"].append({
                    "name": check_name,
                    "reason": result.get("reason")
                })
            else:
                results["checks_performed"].append({
                    "name": check_name,
                    "result": result.get("result"),
                    "executed": result.get("executed", False)
                })
                
                # 检查是否有警报
                if check_name == "health" and not result.get("result", {}).get("healthy"):
                    results["alerts"].append({
                        "type": "health",
                        "message": "系统健康检查发现问题"
                    })
                
                if check_name == "reflection" and result.get("result", {}).get("needs_reflection"):
                    results["alerts"].append({
                        "type": "reflection",
                        "message": "建议进行自我反思"
                    })
        
        # 更新最后心跳时间
        state = self._load_state()
        state["last_heartbeat"] = now
        self._save_state(state)
        
        results["status"] = "healthy" if not results["alerts"] else "attention_needed"
        
        return results


def run_heartbeat():
    """运行心跳（命令行入口）"""
    manager = HeartbeatManager()
    result = manager.heartbeat()
    
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    return result


if __name__ == "__main__":
    run_heartbeat()
