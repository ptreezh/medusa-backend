#!/usr/bin/env python3
"""
思维定势检测与突破系统
位置: scripts/evolution/thinking_breakthrough.py
"""

import json
import random
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Optional

PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")
EVOLUTION_DIR = PROJECT_ROOT / ".evolution"


class ThinkingBreakthrough:
    """思维定势检测与突破系统"""
    
    # 突破方法库
    BREAKTHROUGH_METHODS = [
        "完全颠覆现有方案，从零开始",
        "参考最新设计趋势，寻找灵感",
        "从失败案例中反向思考",
        "随机引入新元素打破惯性",
        "采用逆向思维解决问题",
        "借鉴其他领域的解决方案",
        "尝试最简单的实现方式",
        "邀请其他AI系统提供建议",
        "退后一步，重新审视问题",
        "聚焦被忽视的边缘情况"
    ]
    
    def __init__(self):
        self.evolution_dir = EVOLUTION_DIR
        self.state_file = self.evolution_dir / "state.json"
        self.breakthroughs_file = self.evolution_dir / "breakthroughs.md"
        self.lessons_file = self.evolution_dir / "lessons.md"
    
    def _load_state(self) -> Dict:
        """加载状态"""
        if self.state_file.exists():
            with open(self.state_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def _save_state(self, state: Dict):
        """保存状态"""
        self.evolution_dir.mkdir(parents=True, exist_ok=True)
        with open(self.state_file, 'w', encoding='utf-8') as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
    
    def detect_thinking_rut(self) -> Dict[str, Any]:
        """检测思维定势"""
        state = self._load_state()
        
        # 获取检测指标
        consecutive_failures = state.get("consecutive_failures", 0)
        failed_strategies = state.get("failed_strategies", {})
        repeated_actions = state.get("repeated_actions", {})
        
        # 思维定势信号
        signals = []
        
        # 信号1: 连续失败
        if consecutive_failures >= 3:
            signals.append(f"连续失败{consecutive_failures}次")
        
        # 信号2: 相同策略重复失败
        for strategy, count in failed_strategies.items():
            if count >= 2:
                signals.append(f"策略'{strategy}'失败重复{count}次")
        
        # 信号3: 行为模式重复
        if repeated_actions:
            most_repeated = max(repeated_actions.items(), key=lambda x: x[1])
            if most_repeated[1] >= 5:
                signals.append(f"行为'{most_repeated[0]}'重复{most_repeated[1]}次")
        
        # 信号4: 长时间无进展
        last_breakthrough = state.get("last_breakthrough")
        if last_breakthrough:
            try:
                last_time = datetime.fromisoformat(last_breakthrough)
                days_since = (datetime.now() - last_time).days
                if days_since >= 7:
                    signals.append(f"超过{days_since}天无突破")
            except:
                pass
        
        # 判定结果
        in_rut = len(signals) >= 2 or consecutive_failures >= 5
        
        return {
            "in_rut": in_rut,
            "signals": signals,
            "consecutive_failures": consecutive_failures,
            "failed_strategies": failed_strategies,
            "recommendation": "建议突破" if in_rut else "状态正常"
        }
    
    def record_failed_strategy(self, strategy: str, task: str, reason: str):
        """记录失败策略"""
        state = self._load_state()
        
        # 记录失败策略
        if "failed_strategies" not in state:
            state["failed_strategies"] = {}
        
        strategy_key = f"{strategy}:{task}"
        state["failed_strategies"][strategy_key] = state["failed_strategies"].get(strategy_key, 0) + 1
        
        # 记录连续失败
        state["consecutive_failures"] = state.get("consecutive_failures", 0) + 1
        
        # 记录失败动作
        if "repeated_actions" not in state:
            state["repeated_actions"] = {}
        state["repeated_actions"][strategy] = state["repeated_actions"].get(strategy, 0) + 1
        
        self._save_state(state)
        
        # 自动记录教训
        self._auto_record_lesson(task, reason, strategy)
    
    def _auto_record_lesson(self, task: str, reason: str, strategy: str):
        """自动记录教训"""
        from memory_manager import MemoryManager
        mm = MemoryManager()
        
        mm.add_lesson(
            scenario=task,
            reason=reason,
            lesson=f"策略'{strategy}'在当前场景下效果不佳",
            fix="需要尝试新的方法"
        )
    
    def record_success_strategy(self, strategy: str):
        """记录成功策略"""
        state = self._load_state()
        
        # 清除失败记录
        if "failed_strategies" in state:
            # 保留但不清除，供参考
            pass
        
        # 重置连续失败
        state["consecutive_failures"] = 0
        
        self._save_state(state)
    
    def break_thinking_rut(self) -> Dict[str, Any]:
        """突破思维定势"""
        # 检测是否需要突破
        detection = self.detect_thinking_rut()
        
        if not detection["in_rut"]:
            return {
                "breakthrough_triggered": False,
                "reason": "未检测到思维定势",
                "current_state": detection
            }
        
        # 随机选择突破方法
        method = random.choice(self.BREAKTHROUGH_METHODS)
        
        # 记录突破
        state = self._load_state()
        state["last_breakthrough"] = datetime.now().isoformat()
        state["breakthrough_count"] = state.get("breakthrough_count", 0) + 1
        state["in_thinking_rut"] = False
        
        # 重置部分状态
        state["consecutive_failures"] = 0
        
        self._save_state(state)
        
        # 记录突破到文件
        self._record_breakthrough(detection, method)
        
        return {
            "breakthrough_triggered": True,
            "method": method,
            "signals": detection["signals"],
            "timestamp": datetime.now().isoformat()
        }
    
    def _record_breakthrough(self, detection: Dict, method: str):
        """记录突破到文件"""
        from memory_manager import MemoryManager
        mm = MemoryManager()
        
        mm.add_breakthrough(
            trigger=", ".join(detection.get("signals", [])),
            method=method,
            result="待验证",
            reflection="需要验证新方法的有效性"
        )
    
    def force_breakthrough(self) -> Dict[str, Any]:
        """强制突破（不检测状态）"""
        method = random.choice(self.BREAKTHROUGH_METHODS)
        
        state = self._load_state()
        state["last_breakthrough"] = datetime.now().isoformat()
        state["breakthrough_count"] = state.get("breakthrough_count", 0) + 1
        
        self._save_state(state)
        
        # 记录
        from memory_manager import MemoryManager
        mm = MemoryManager()
        mm.add_breakthrough(
            trigger="强制突破（手动触发）",
            method=method,
            result="待验证",
            reflection="主动寻求突破"
        )
        
        return {
            "breakthrough_triggered": True,
            "method": method,
            "forced": True,
            "timestamp": datetime.now().isoformat()
        }
    
    def extract_patterns(self) -> Dict[str, Any]:
        """从历史经验中提取模式"""
        from memory_manager import MemoryManager
        mm = MemoryManager()
        
        # 加载近期日志
        recent_logs = mm.load_recent_logs(days=7)
        
        # 提取模式
        success_patterns = []
        failure_patterns = []
        
        for log in recent_logs:
            content = log["content"]
            
            # 提取成功模式
            if "成功" in content and "🟢" in content:
                # 简化处理
                success_patterns.append(f"{log['date']}: 存在成功记录")
            
            # 提取失败模式
            if "失败" in content and "🔴" in content:
                failure_patterns.append(f"{log['date']}: 存在失败记录")
        
        return {
            "success_patterns": success_patterns,
            "failure_patterns": failure_patterns,
            "summary": {
                "success_count": len(success_patterns),
                "failure_count": len(failure_patterns)
            }
        }
    
    def get_recommendations(self) -> List[str]:
        """获取建议"""
        detection = self.detect_thinking_rut()
        recommendations = []
        
        if detection["in_rut"]:
            recommendations.append("检测到思维定势，建议尝试突破")
            
            for signal in detection["signals"]:
                if "连续失败" in signal:
                    recommendations.append("连续失败可能表明策略根本性错误，建议彻底改变方法")
                if "重复" in signal:
                    recommendations.append("重复行为表明陷入惯性，需要引入新元素")
        else:
            recommendations.append("当前状态正常，可以继续当前策略")
        
        # 添加通用建议
        recommendations.append("定期进行思维突破练习有助于创新")
        
        return recommendations


def detect_rut():
    """检测思维定势（命令行入口）"""
    tb = ThinkingBreakthrough()
    result = tb.detect_thinking_rut()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return result


def trigger_breakthrough():
    """触发突破（命令行入口）"""
    tb = ThinkingBreakthrough()
    result = tb.break_thinking_rut()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return result


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "detect":
            detect_rut()
        elif sys.argv[1] == "break":
            trigger_breakthrough()
        elif sys.argv[1] == "force":
            tb = ThinkingBreakthrough()
            print(json.dumps(tb.force_breakthrough(), ensure_ascii=False, indent=2))
        elif sys.argv[1] == "patterns":
            tb = ThinkingBreakthrough()
            print(json.dumps(tb.extract_patterns(), ensure_ascii=False, indent=2))
        else:
            print("未知命令: detect/break/force/patterns")
    else:
        # 默认检测
        detect_rut()
