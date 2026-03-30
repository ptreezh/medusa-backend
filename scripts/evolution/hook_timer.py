#!/usr/bin/env python3
"""
定时任务钩子 - 后台持续执行的健康检查和队列维护
位置: scripts/evolution/hook_timer.py
功能: 每5分钟运行一次，实现不眠不休持续进化
"""

import json
import sys
import os
from pathlib import Path
from datetime import datetime, timedelta
import random

# 项目根目录
PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")
STATE_FILE = PROJECT_ROOT / ".evolution" / "state.json"
QUEUE_FILE = PROJECT_ROOT / ".evolution" / "queue.json"
LOG_FILE = PROJECT_ROOT / ".evolution" / "logs" / "timer.log"

def ensure_dirs():
    """确保必要的目录存在"""
    (PROJECT_ROOT / ".evolution" / "logs").mkdir(parents=True, exist_ok=True)
    (PROJECT_ROOT / ".evolution" / "snapshots").mkdir(parents=True, exist_ok=True)

def log(message):
    """记录日志"""
    ensure_dirs()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f"[{timestamp}] {message}\n")

def load_state():
    """加载进化状态"""
    if STATE_FILE.exists():
        with open(STATE_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {
        "last_evolution": None,
        "last_health_check": None,
        "consecutive_success": 0,
        "consecutive_fail": 0,
        "context": {},
        "pending_evolution": False
    }

def save_state(state):
    """保存进化状态"""
    ensure_dirs()
    with open(STATE_FILE, 'w', encoding='utf-8') as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

def load_queue():
    """加载任务队列"""
    if QUEUE_FILE.exists():
        with open(QUEUE_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"pending": [], "running": [], "completed": [], "failed": []}

def save_queue(queue):
    """保存任务队列"""
    ensure_dirs()
    with open(QUEUE_FILE, 'w', encoding='utf-8') as f:
        json.dump(queue, f, ensure_ascii=False, indent=2)

def health_check():
    """系统健康检查"""
    issues = []
    
    # 检查关键文件
    critical_files = [
        PROJECT_ROOT / "progress_log.md",
        PROJECT_ROOT / "feature_list.json",
    ]
    
    for f in critical_files:
        if not f.exists():
            issues.append(f"missing: {f.name}")
    
    # 检查状态文件
    state = load_state()
    last_update = state.get("last_health_check")
    if last_update:
        last_time = datetime.fromisoformat(last_update)
        elapsed = (datetime.now() - last_time).total_seconds()
        
        if elapsed > 3600:  # 1小时无健康检查更新
            issues.append("stale_health_check")
    
    # 更新状态
    state["last_health_check"] = datetime.now().isoformat()
    state["health_issues"] = issues
    save_state(state)
    
    return {"healthy": len(issues) == 0, "issues": issues}

def queue_maintenance():
    """队列维护"""
    queue = load_queue()
    now = datetime.now()
    cleaned = 0
    
    # 移动超时任务到失败
    for task in list(queue.get("running", [])):
        start_time = datetime.fromisoformat(task.get("start_time", now.isoformat()))
        if (now - start_time).total_seconds() > 600:  # 10分钟超时
            task["status"] = "timeout"
            task["end_time"] = now.isoformat()
            queue["failed"].append(task)
            queue["running"].remove(task)
            cleaned += 1
            log(f"任务超时: {task.get('id', 'unknown')}")
    
    # 清理太旧的成功任务
    cutoff = now - timedelta(days=7)
    original_completed = queue.get("completed", [])
    queue["completed"] = [
        t for t in original_completed
        if datetime.fromisoformat(t.get("completed_at", now.isoformat())) > cutoff
    ]
    cleaned += len(original_completed) - len(queue["completed"])
    
    # 清理失败任务
    original_failed = queue.get("failed", [])
    queue["failed"] = [
        t for t in original_failed
        if datetime.fromisoformat(t.get("end_time", now.isoformat())) > cutoff
    ]
    
    save_queue(queue)
    
    return {"cleaned": cleaned, "pending": len(queue.get("pending", [])), "running": len(queue.get("running", []))}

def deadlock_detection():
    """死锁检测与恢复"""
    state = load_state()
    
    # 检查连续失败
    consecutive_fail = state.get("consecutive_fail", 0)
    if consecutive_fail > 5:
        log(f"检测到死锁！连续失败{consecutive_fail}次，正在重置...")
        
        # 重置状态
        state["consecutive_fail"] = 0
        state["last_error"] = f"deadlock_detected_at_{datetime.now().isoformat()}"
        
        # 清空运行中的任务
        queue = load_queue()
        queue["running"] = []
        save_queue(queue)
        
        save_state(state)
        
        return {"deadlock": True, "action": "reset", "consecutive_fail": consecutive_fail}
    
    return {"deadlock": False, "consecutive_fail": consecutive_fail}

def decision_evolution():
    """触发AI决策是否需要进化"""
    state = load_state()
    
    # 随机触发进化检查（避免过于频繁，5分钟一次，所以用30%概率）
    # 或者当有明确任务时
    should_check = (
        random.random() < 0.3 or 
        len(load_queue().get("pending", [])) > 0
    )
    
    if should_check:
        state["pending_evolution"] = True
        state["last_evolution_check"] = datetime.now().isoformat()
        save_state(state)
        
        log("触发进化决策检查")
        return {"triggered": True, "reason": "routine_check"}
    
    return {"triggered": False, "reason": "no_need"}

def process_queue():
    """处理任务队列中的任务"""
    queue = load_queue()
    state = load_state()
    
    pending = queue.get("pending", [])
    running = queue.get("running", [])
    
    # 最多同时运行3个任务
    max_concurrent = 3
    available_slots = max_concurrent - len(running)
    
    if available_slots <= 0 or not pending:
        return {"processed": 0, "remaining": len(pending)}
    
    # 取优先级最高的任务
    processed = 0
    for i in range(min(available_slots, len(pending))):
        task = pending.pop(0)
        task["status"] = "running"
        task["start_time"] = datetime.now().isoformat()
        running.append(task)
        processed += 1
        log(f"开始执行任务: {task.get('id', 'unknown')}")
    
    queue["pending"] = pending
    queue["running"] = running
    save_queue(queue)
    
    return {"processed": processed, "remaining": len(pending)}

def main():
    """主入口"""
    ensure_dirs()
    
    try:
        # 1. 健康检查
        health = health_check()
        
        # 2. 队列维护
        queue_status = queue_maintenance()
        
        # 3. 死锁检测
        deadlock = deadlock_detection()
        
        # 4. 决策是否进化
        decision = decision_evolution()
        
        # 5. 处理队列
        queue_process = process_queue()
        
        results = {
            "timestamp": datetime.now().isoformat(),
            "status": "ok" if health["healthy"] else "warning",
            "health": health,
            "queue": queue_status,
            "deadlock": deadlock,
            "decision": decision,
            "queue_process": queue_process
        }
        
        print(json.dumps(results, ensure_ascii=False, indent=2))
        log(f"定时检查完成: health={health['healthy']}, queue_pending={queue_status['pending']}")
        
    except Exception as e:
        error_result = {
            "timestamp": datetime.now().isoformat(),
            "status": "error",
            "error": str(e)
        }
        print(json.dumps(error_result, ensure_ascii=False, indent=2))
        log(f"定时检查出错: {str(e)}")

if __name__ == "__main__":
    main()