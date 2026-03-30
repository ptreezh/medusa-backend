#!/usr/bin/env python3
"""
会话开始钩子 - 初始化进化引擎，加载状态
位置：scripts/evolution/hook_session_start.py
"""

import json
import sys
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")
STATE_FILE = PROJECT_ROOT / ".evolution" / "state.json"
QUEUE_FILE = PROJECT_ROOT / ".evolution" / "queue.json"

def init_evolution_engine():
    """初始化进化引擎"""
    # 加载状态
    state = {}
    if STATE_FILE.exists():
        with open(STATE_FILE, 'r', encoding='utf-8') as f:
            state = json.load(f)

    # 恢复或初始化
    state["session_start"] = datetime.now().isoformat()
    state["session_id"] = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    state["tasks_processed"] = 0

    # 确保目录存在
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    QUEUE_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(STATE_FILE, 'w', encoding='utf-8') as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

    return state

def load_progress_state():
    """加载进度状态"""
    progress_file = PROJECT_ROOT / "progress.md"
    if progress_file.exists():
        with open(progress_file, 'r', encoding='utf-8') as f:
            content = f.read()
        return {"loaded": True, "size": len(content)}
    return {"loaded": False}

def sync_work_queue():
    """同步工作队列"""
    queue = {"pending": [], "running": [], "completed": [], "failed": []}

    if QUEUE_FILE.exists():
        with open(QUEUE_FILE, 'r', encoding='utf-8') as f:
            queue = json.load(f)

    # 检查超时任务
    now = datetime.now()
    for task in queue.get("running", []):
        task_start = datetime.fromisoformat(task.get("start_time", now.isoformat()))
        elapsed = (now - task_start).total_seconds()

        if elapsed > 600:  # 10 分钟超时
            task["status"] = "timeout"
            queue["failed"].append(task)
            queue["running"].remove(task)

    with open(QUEUE_FILE, 'w', encoding='utf-8') as f:
        json.dump(queue, f, ensure_ascii=False, indent=2)

    return {"queue_size": len(queue.get("pending", [])), "running": len(queue.get("running", []))}

def main():
    """主入口"""
    try:
        # 初始化进化引擎
        state = init_evolution_engine()

        # 加载进度
        progress = load_progress_state()

        # 同步队列
        queue_status = sync_work_queue()

        result = {
            "initialized": True,
            "session_id": state["session_id"],
            "progress_loaded": progress["loaded"],
            "queue_status": queue_status,
            "timestamp": datetime.now().isoformat()
        }

        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except Exception as e:
        error_result = {
            "initialized": False,
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }
        print(json.dumps(error_result, ensure_ascii=False, indent=2))
        return 1

if __name__ == "__main__":
    sys.exit(main())
