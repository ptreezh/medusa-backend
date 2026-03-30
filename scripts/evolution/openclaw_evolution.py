#!/usr/bin/env python3
"""
OpenCLAW风格进化引擎主程序
位置: scripts/evolution/openclaw_evolution.py
"""

import json
import sys
import time
import random
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Optional, List

# 添加脚本目录到路径
SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")

# 导入模块
sys.path.insert(0, str(SCRIPT_DIR))
from memory_manager import MemoryManager, log_task_execution
from heartbeat import HeartbeatManager
from thinking_breakthrough import ThinkingBreakthrough


class OpenCLAWEvolutionEngine:
    """OpenCLAW风格进化引擎"""
    
    def __init__(self):
        self.mm = MemoryManager()
        self.heartbeat = HeartbeatManager()
        self.tb = ThinkingBreakthrough()
        
        # 加载身份
        self.identity = self.mm.load_identity()
        
        # 初始化状态
        self.state = self.mm.load_state()
        
        # 标记已启动
        self._mark_session_start()
    
    def _mark_session_start(self):
        """标记会话开始"""
        if not self.state.get("session_initialized"):
            self.state["session_start"] = datetime.now().isoformat()
            self.state["session_initialized"] = True
            self.mm.save_state(self.state)
            
            # 记录启动
            self.mm.init_daily_log()
            entry = f"""## 🚀 会话启动
- **时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **引擎版本**: 3.0 (OpenCLAW风格)
- **会话ID**: {self.state.get('session_id', 'unknown')}

---
"""
            self.mm.append_to_daily_log(entry)
    
    def load_context(self) -> Dict[str, Any]:
        """加载完整上下文"""
        # 1. 身份文件
        identity = self.mm.load_identity()
        
        # 2. 长期记忆
        longterm_memory = self.mm.load_longterm_memory()
        
        # 3. 近期日志
        recent_logs = self.mm.load_recent_logs(days=3)
        
        # 4. 经验教训
        lessons = self.mm.load_lessons()
        
        # 5. 突破记录
        breakthroughs = self.mm.load_breakthroughs()
        
        # 6. 当前统计
        stats = self.mm.get_statistics()
        
        # 7. 思维状态
        thinking_state = self.tb.detect_thinking_rut()
        
        return {
            "identity": identity,
            "longterm_memory": longterm_memory,
            "recent_logs": recent_logs,
            "lessons": lessons,
            "breakthroughs": breakthroughs,
            "statistics": stats,
            "thinking_state": thinking_state,
            "loaded_at": datetime.now().isoformat()
        }
    
    def run_heartbeat_cycle(self) -> Dict[str, Any]:
        """执行心跳周期"""
        return self.heartbeat.heartbeat()
    
    def check_and_break_rut(self) -> Dict[str, Any]:
        """检查并突破思维定势"""
        # 检测
        detection = self.tb.detect_thinking_rut()
        
        if detection["in_rut"]:
            # 触发突破
            breakthrough_result = self.tb.break_thinking_rut()
            return {
                "detected": True,
                "breakthrough": breakthrough_result,
                "signals": detection["signals"]
            }
        
        return {
            "detected": False,
            "status": "normal",
            "signals": detection["signals"]
        }
    
    def process_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """处理任务"""
        task_name = task.get("name", "未命名任务")
        task_type = task.get("type", "general")
        
        # 记录开始
        self.mm.init_daily_log()
        
        entry = f"""### ⏳ 开始任务: {task_name}
- **类型**: {task_type}
- **时间**: {datetime.now().strftime('%H:%M:%S')}
- **任务详情**: {task.get('description', '无')}

"""
        self.mm.append_to_daily_log(entry)
        
        # 更新状态
        self.state = self.mm.load_state()
        self.state["current_task"] = task_name
        self.mm.save_state(self.state)
        
        # 模拟任务执行（实际应用中这里会调用iFlow工具）
        result = self._execute_task(task)
        
        # 记录结果
        quality_score = result.get("quality_score", 0)
        
        log_task_execution(
            task=task_name,
            result=result.get("status", "未知"),
            quality_score=quality_score
        )
        
        # 如果失败，记录失败策略
        if result.get("status") == "失败":
            self.tb.record_failed_strategy(
                strategy=task.get("strategy", "unknown"),
                task=task_name,
                reason=result.get("reason", "未知")
            )
        else:
            self.tb.record_success_strategy(
                strategy=task.get("strategy", "unknown")
            )
        
        return result
    
    def _execute_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """执行任务（模拟）"""
        # 这里应该调用iFlow工具执行实际任务
        # 现在模拟执行
        
        # 随机决定成功/失败（用于测试）
        # 实际应用中应该根据真实执行结果
        
        success = random.random() > 0.2  # 80%成功率
        
        if success:
            quality = random.uniform(85, 98)
            return {
                "status": "成功",
                "quality_score": quality,
                "output": f"任务'{task.get('name')}'执行成功"
            }
        else:
            return {
                "status": "失败",
                "quality_score": 0,
                "reason": "模拟失败（测试用）"
            }
    
    def get_status(self) -> Dict[str, Any]:
        """获取引擎状态"""
        stats = self.mm.get_statistics()
        thinking = self.tb.detect_thinking_rut()
        
        return {
            "engine": "OpenCLAW-Evolution-Engine",
            "version": "3.0",
            "status": "running" if stats.get("total_tasks", 0) > 0 else "idle",
            "statistics": stats,
            "thinking_state": thinking,
            "recommendations": self.tb.get_recommendations(),
            "last_update": datetime.now().isoformat()
        }
    
    def run_evolution_cycle(self) -> Dict[str, Any]:
        """执行一个完整的进化周期"""
        results = {
            "timestamp": datetime.now().isoformat(),
            "steps": []
        }
        
        # 步骤1: 心跳检查
        heartbeat_result = self.run_heartbeat_cycle()
        results["steps"].append({
            "step": "heartbeat",
            "result": heartbeat_result
        })
        
        # 步骤2: 思维定势检查
        rut_result = self.check_and_break_rut()
        results["steps"].append({
            "step": "thinking_rut_check",
            "result": rut_result
        })
        
        # 步骤3: 任务队列检查
        queue = self.mm.load_queue()
        pending_tasks = queue.get("pending", [])
        
        if pending_tasks:
            # 处理下一个任务
            next_task = pending_tasks[0]
            task_result = self.process_task(next_task)
            
            # 更新队列
            queue["pending"].pop(0)
            queue["completed"].append({
                **next_task,
                "result": task_result,
                "completed_at": datetime.now().isoformat()
            })
            self.mm.save_queue(queue)
            
            results["steps"].append({
                "step": "task_execution",
                "task": next_task.get("name"),
                "result": task_result
            })
        
        results["status"] = "completed"
        results["statistics"] = self.mm.get_statistics()
        
        return results


def initialize():
    """初始化引擎"""
    engine = OpenCLAWEvolutionEngine()
    context = engine.load_context()
    
    print("=" * 60)
    print("OpenCLAW风格进化引擎 v3.0")
    print("=" * 60)
    print(f"\n✅ 引擎初始化完成")
    print(f"   - 身份文件加载: {len(context['identity'])} 个")
    print(f"   - 近期日志: {len(context['recent_logs'])} 天")
    print(f"   - 统计: {context['statistics'].get('total_tasks', 0)} 个任务")
    print(f"   - 思维状态: {context['thinking_state'].get('recommendation')}")
    print()
    
    return engine


def run_once():
    """运行一次进化周期"""
    engine = initialize()
    
    print("\n🔄 执行进化周期...")
    result = engine.run_evolution_cycle()
    
    print(f"\n📊 进化周期完成:")
    print(f"   - 心跳: {'✅' if result['steps'][0]['result'].get('status') != 'attention_needed' else '⚠️'}")
    print(f"   - 思维: {'✅ 正常' if not result['steps'][1]['result'].get('detected') else '🔄 已触发突破'}")
    print(f"   - 任务: {len(result['steps']) - 2 + 1} 个步骤")
    
    return result


def run_continuously(interval: int = 300):
    """持续运行"""
    engine = initialize()
    
    print(f"\n🚀 开始持续进化模式 (间隔: {interval}秒)")
    print("   按 Ctrl+C 停止")
    print()
    
    cycle_count = 0
    
    try:
        while True:
            cycle_count += 1
            print(f"\n[{datetime.now().strftime('%H:%M:%S')}] 进化周期 #{cycle_count}")
            
            result = engine.run_evolution_cycle()
            
            # 输出简要状态
            stats = result.get("statistics", {})
            print(f"   任务: {stats.get('completed_tasks', 0)}/{stats.get('total_tasks', 0)} | "
                  f"成功率: {stats.get('success_rate', 0)*100:.1f}% | "
                  f"质量: {stats.get('avg_quality_score', 0):.1f}%")
            
            # 检查警报
            heartbeat = result['steps'][0]['result']
            if heartbeat.get('alerts'):
                for alert in heartbeat['alerts']:
                    print(f"   ⚠️  {alert.get('message')}")
            
            # 等待
            time.sleep(interval)
            
    except KeyboardInterrupt:
        print("\n\n🛑 进化引擎已停止")
        
        # 记录停止
        entry = f"""
---

## 🛑 会话结束
- **结束时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **运行周期**: {cycle_count} 个

"""
        engine.mm.append_to_daily_log(entry)


def main():
    """主入口"""
    import argparse
    
    parser = argparse.ArgumentParser(description="OpenCLAW风格进化引擎")
    parser.add_argument("--init", action="store_true", help="仅初始化并显示状态")
    parser.add_argument("--once", action="store_true", help="运行一次进化周期")
    parser.add_argument("--continuous", action="store_true", help="持续运行")
    parser.add_argument("--interval", type=int, default=300, help="持续运行间隔（秒）")
    parser.add_argument("--status", action="store_true", help="显示状态")
    
    args = parser.parse_args()
    
    if args.init:
        engine = initialize()
        print(json.dumps(engine.get_status(), ensure_ascii=False, indent=2))
    elif args.status:
        engine = OpenCLAWEvolutionEngine()
        print(json.dumps(engine.get_status(), ensure_ascii=False, indent=2))
    elif args.once:
        run_once()
    elif args.continuous:
        run_continuously(args.interval)
    else:
        # 默认运行一次
        run_once()


if __name__ == "__main__":
    main()
