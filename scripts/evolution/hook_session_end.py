#!/usr/bin/env python3
"""
会话结束钩子 - 保存状态，生成报告
位置：scripts/evolution/hook_session_end.py
"""

import json
import sys
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")
STATE_FILE = PROJECT_ROOT / ".evolution" / "state.json"
QUEUE_FILE = PROJECT_ROOT / ".evolution" / "queue.json"
REFLECTION_DIR = PROJECT_ROOT / ".evolution" / "reflections"

def save_progress_state():
    """保存进度状态"""
    if not STATE_FILE.exists():
        return {"saved": False, "reason": "no_state_file"}

    with open(STATE_FILE, 'r', encoding='utf-8') as f:
        state = json.load(f)

    state["last_update"] = datetime.now().isoformat()
    state["session_end"] = datetime.now().isoformat()

    with open(STATE_FILE, 'w', encoding='utf-8') as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

    return {"saved": True, "session_id": state.get("session_id")}

def queue_pending_tasks():
    """队列待处理任务"""
    if not QUEUE_FILE.exists():
        return {"queued": 0, "reason": "no_queue"}

    with open(QUEUE_FILE, 'r', encoding='utf-8') as f:
        queue = json.load(f)

    pending_count = len(queue.get("pending", []))

    return {"queued": pending_count}

def generate_session_report():
    """生成会话报告"""
    if not STATE_FILE.exists():
        return {"report": None, "reason": "no_state_file"}

    with open(STATE_FILE, 'r', encoding='utf-8') as f:
        state = json.load(f)

    report = {
        "session_id": state.get("session_id"),
        "start_time": state.get("session_start"),
        "end_time": datetime.now().isoformat(),
        "tasks_completed": state.get("completed_tasks", 0),
        "tasks_failed": state.get("failed_tasks", 0),
        "quality_scores": state.get("quality_scores", []),
        "last_breakthrough": state.get("last_breakthrough"),
    }

    # 保存报告
    REFLECTION_DIR.mkdir(parents=True, exist_ok=True)
    report_file = REFLECTION_DIR / f"report_{state.get('session_id', 'unknown')}.json"

    with open(report_file, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    return {"report": report, "report_file": str(report_file)}

def main():
    """主入口"""
    try:
        # 保存状态
        save_result = save_progress_state()

        # 队列任务
        queue_result = queue_pending_tasks()

        # 生成报告
        report_result = generate_session_report()

        result = {
            "completed": True,
            "save_result": save_result,
            "queue_result": queue_result,
            "report_result": report_result,
            "timestamp": datetime.now().isoformat()
        }

        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except Exception as e:
        error_result = {
            "completed": False,
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }
        print(json.dumps(error_result, ensure_ascii=False, indent=2))
        return 1

if __name__ == "__main__":
    sys.exit(main())
