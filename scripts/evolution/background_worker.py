#!/usr/bin/env python3
"""
后台持续工作进程 - 每 5 分钟执行健康检查和进化决策
位置：scripts/evolution/background_worker.py
"""

import json
import sys
import time
from pathlib import Path
from datetime import datetime, timedelta

PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")
STATE_FILE = PROJECT_ROOT / ".evolution" / "state.json"
QUEUE_FILE = PROJECT_ROOT / ".evolution" / "queue.json"
LOG_FILE = PROJECT_ROOT / ".evolution" / "worker.log"

def log(message):
    """记录日志"""
    timestamp = datetime.now().isoformat()
    log_entry = f"[{timestamp}] {message}\n"
    print(log_entry, end='')
    
    # 追加到日志文件
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(log_entry)

def health_check():
    """系统健康检查"""
    issues = []

    # 检查关键文件
    critical_files = [
        PROJECT_ROOT / "progress.md",
        PROJECT_ROOT / "feature_list.json",
    ]

    for f in critical_files:
        if not f.exists():
            issues.append(f"missing: {f.name}")

    # 检查状态文件
    if STATE_FILE.exists():
        with open(STATE_FILE, 'r', encoding='utf-8') as f:
            state = json.load(f)

        last_update = state.get("last_update")
        if last_update:
            last_time = datetime.fromisoformat(last_update)
            elapsed = (datetime.now() - last_time).total_seconds()

            if elapsed > 3600:  # 1 小时无更新
                issues.append("stale_state")
    else:
        issues.append("no_state_file")

    return {"healthy": len(issues) == 0, "issues": issues}

def queue_maintenance():
    """队列维护"""
    if not QUEUE_FILE.exists():
        return {"maintained": True, "reason": "no_queue"}

    with open(QUEUE_FILE, 'r', encoding='utf-8') as f:
        queue = json.load(f)

    # 清理过期任务
    now = datetime.now()
    cleaned = 0

    # 移动超时任务到失败
    for task in list(queue.get("running", [])):
        start_time = datetime.fromisoformat(task.get("start_time", now.isoformat()))
        if (now - start_time).total_seconds() > 600:
            task["status"] = "timeout"
            queue["failed"].append(task)
            queue["running"].remove(task)
            cleaned += 1

    # 清理太旧的成功任务
    cutoff = now - timedelta(days=7)
    original_completed = queue.get("completed", [])
    queue["completed"] = [
        t for t in original_completed
        if datetime.fromisoformat(t.get("completed_at", now.isoformat())) > cutoff
    ]
    cleaned += len(original_completed) - len(queue["completed"])

    with open(QUEUE_FILE, 'w', encoding='utf-8') as f:
        json.dump(queue, f, ensure_ascii=False, indent=2)

    return {"cleaned": cleaned, "remaining": len(queue.get("pending", []))}

def deadlock_detection():
    """死锁检测"""
    state = {}
    if STATE_FILE.exists():
        with open(STATE_FILE, 'r', encoding='utf-8') as f:
            state = json.load(f)

    # 检查连续失败
    consecutive_fail = state.get("consecutive_failures", 0)
    if consecutive_fail > 5:
        # 重置状态
        state["consecutive_failures"] = 0
        state["last_error"] = "deadlock_detected_and_reset"

        with open(STATE_FILE, 'w', encoding='utf-8') as f:
            json.dump(state, f, ensure_ascii=False, indent=2)

        return {"deadlock": True, "action": "reset"}

    return {"deadlock": False}

def trigger_background_evolution():
    """触发后台进化"""
    state = {}
    if STATE_FILE.exists():
        with open(STATE_FILE, 'r', encoding='utf-8') as f:
            state = json.load(f)

    # 更新检查时间
    state["last_evolution_check"] = datetime.now().isoformat()

    with open(STATE_FILE, 'w', encoding='utf-8') as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

    return {"triggered": True, "pending_tasks": len(state.get("pending_tasks", []))}

def main_loop():
    """主循环"""
    log("=" * 50)
    log("进化引擎后台工作进程已启动")
    log("检查间隔：300 秒 (5 分钟)")
    log("按 Ctrl+C 停止")
    log("=" * 50)

    iteration = 0
    while True:
        try:
            iteration += 1
            log(f"\n--- 第 {iteration} 次检查 ---")

            # 健康检查
            health = health_check()
            log(f"健康状态：{'✅ 正常' if health['healthy'] else '❌ 异常'}")
            if health['issues']:
                log(f"问题：{', '.join(health['issues'])}")

            # 队列维护
            queue = queue_maintenance()
            log(f"队列维护：清理 {queue['cleaned']} 个任务，剩余 {queue['remaining']} 个待处理")

            # 死锁检测
            deadlock = deadlock_detection()
            if deadlock.get("deadlock"):
                log(f"⚠️ 检测到死锁，已执行重置：{deadlock.get('action')}")

            # 触发进化检查
            evolution = trigger_background_evolution()
            log(f"进化检查：已触发，{evolution.get('pending_tasks', 0)} 个待处理任务")

            log("-" * 30)

        except Exception as e:
            log(f"❌ 错误：{e}")

        # 等待 5 分钟
        time.sleep(300)

def main():
    """主入口"""
    try:
        main_loop()
        return 0
    except KeyboardInterrupt:
        log("\n👋 工作进程已停止")
        return 0
    except Exception as e:
        log(f"❌ 工作进程异常退出：{e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
