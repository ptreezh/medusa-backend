#!/usr/bin/env python3
"""
Qwen CLI Hook - 自动任务触发器
位置：scripts/evolution/qwen_hook.py

功能：
1. 在 Qwen CLI 会话开始时自动加载任务
2. 在工具调用后自动检查任务进度
3. 在会话结束时自动保存状态
4. 自动创建子任务并分配给子智能体
"""

import json
import sys
import os
from pathlib import Path
from datetime import datetime

# 路径配置
PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")
STATE_FILE = PROJECT_ROOT / ".evolution" / "state.json"
QUEUE_FILE = PROJECT_ROOT / ".evolution" / "queue.json"
HOOK_STATE_FILE = PROJECT_ROOT / ".evolution" / "qwen_hook_state.json"

def load_json(file_path: Path) -> dict:
    """加载 JSON 文件"""
    if file_path.exists():
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_json(file_path: Path, data: dict):
    """保存 JSON 文件"""
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def on_session_start():
    """会话开始时执行"""
    print("=" * 60)
    print("🤖 Qwen CLI Hook - 自主进化系统")
    print("=" * 60)
    
    # 加载状态
    state = load_json(STATE_FILE)
    queue = load_json(QUEUE_FILE)
    hook_state = load_json(HOOK_STATE_FILE)
    
    # 初始化会话
    session_id = f"qwen_session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    hook_state["current_session"] = session_id
    hook_state["session_start"] = datetime.now().isoformat()
    
    # 获取当前任务
    pending_tasks = queue.get("pending", [])
    running_tasks = queue.get("running", [])
    
    print(f"\n📊 项目状态:")
    print(f"  会话 ID: {session_id}")
    print(f"  待处理任务：{len(pending_tasks)}")
    print(f"  进行中任务：{len(running_tasks)}")
    print(f"  已完成任务：{state.get('completed_tasks', 0)}")
    
    if pending_tasks:
        # 按优先级排序
        priority_order = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
        pending_tasks.sort(key=lambda x: priority_order.get(x.get("priority", "P3"), 3))
        
        print(f"\n📋 待处理任务:")
        for i, task in enumerate(pending_tasks[:5], 1):
            print(f"  {i}. [{task.get('priority')}] {task.get('title')}")
    
    print("\n" + "=" * 60)
    
    # 保存钩子状态
    save_json(HOOK_STATE_FILE, hook_state)
    
    # 返回建议
    if pending_tasks:
        highest_priority = pending_tasks[0]
        return {
            "suggestion": f"建议优先处理：{highest_priority.get('title')}",
            "task_id": highest_priority.get("id"),
            "task_type": highest_priority.get("type")
        }
    
    return {"suggestion": "任务队列为空，可以休息或添加新任务"}

def on_tool_call(tool_name: str, tool_args: dict, result: dict):
    """工具调用后执行"""
    hook_state = load_json(HOOK_STATE_FILE)
    
    # 记录工具调用
    if "tool_calls" not in hook_state:
        hook_state["tool_calls"] = []
    
    hook_state["tool_calls"].append({
        "tool": tool_name,
        "args": tool_args,
        "timestamp": datetime.now().isoformat()
    })
    
    # 保持最近 100 次调用
    hook_state["tool_calls"] = hook_state["tool_calls"][-100:]
    
    # 检查是否需要更新任务状态
    if tool_name == "write_file":
        # 文件写入后，可能完成了某个任务
        print(f"\n📝 检测到文件写入：{tool_args.get('file_path', 'unknown')}")
        
        # 检查是否有相关任务
        queue = load_json(QUEUE_FILE)
        for task in queue.get("running", []):
            if task.get("type") == "create" or task.get("type") == "develop":
                print(f"  可能相关任务：{task.get('title')}")
    
    # 保存状态
    save_json(HOOK_STATE_FILE, hook_state)
    
    return {"logged": True}

def on_session_end():
    """会话结束时执行"""
    print("\n" + "=" * 60)
    print("👋 Qwen CLI Hook - 会话结束")
    print("=" * 60)
    
    # 加载状态
    state = load_json(STATE_FILE)
    queue = load_json(QUEUE_FILE)
    hook_state = load_json(HOOK_STATE_FILE)
    
    # 更新会话信息
    hook_state["session_end"] = datetime.now().isoformat()
    hook_state["last_session"] = hook_state.get("current_session", "unknown")
    
    # 统计本次会话的工具调用
    tool_calls = hook_state.get("tool_calls", [])
    session_tool_count = len(tool_calls)
    
    print(f"\n📊 会话统计:")
    print(f"  会话 ID: {hook_state.get('current_session', 'unknown')}")
    print(f"  工具调用次数：{session_tool_count}")
    print(f"  待处理任务：{len(queue.get('pending', []))}")
    print(f"  进行中任务：{len(queue.get('running', []))}")
    
    # 检查是否有运行中的任务未完成
    if queue.get("running", []):
        print(f"\n⚠️ 警告：有 {len(queue.get('running', []))} 个任务仍在进行中")
        print("  建议：将任务标记为完成或移回待处理队列")
    
    # 保存状态
    save_json(HOOK_STATE_FILE, hook_state)
    save_json(STATE_FILE, state)
    save_json(QUEUE_FILE, queue)
    
    print("\n" + "=" * 60)
    
    return {
        "session_ended": True,
        "tool_calls": session_tool_count,
        "pending_tasks": len(queue.get("pending", []))
    }

def create_subtask(parent_task: dict, subtask_description: str, subtask_type: str = "develop"):
    """创建子任务"""
    queue = load_json(QUEUE_FILE)
    
    subtask = {
        "id": f"subtask_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
        "type": subtask_type,
        "title": subtask_description,
        "description": f"子任务来自：{parent_task.get('title')}",
        "priority": parent_task.get("priority", "P2"),
        "estimated_hours": 2,
        "deadline": parent_task.get("deadline"),
        "status": "pending",
        "created_at": datetime.now().isoformat(),
        "parent_task_id": parent_task.get("id"),
        "tags": parent_task.get("tags", [])
    }
    
    queue["pending"].append(subtask)
    save_json(QUEUE_FILE, queue)
    
    print(f"\n🎯 创建子任务：{subtask['title']}")
    print(f"  ID: {subtask['id']}")
    print(f"  优先级：{subtask['priority']}")
    
    return subtask

def main():
    """主入口 - 根据参数执行不同 hook"""
    if len(sys.argv) < 2:
        print("用法：python qwen_hook.py <hook_name> [args]")
        print("可用 hooks: on_session_start, on_tool_call, on_session_end")
        return 1
    
    hook_name = sys.argv[1]
    
    if hook_name == "on_session_start":
        result = on_session_start()
    elif hook_name == "on_tool_call":
        # 从 stdin 读取参数
        input_data = json.loads(sys.stdin.read()) if not sys.stdin.isatty() else {}
        tool_name = input_data.get("tool", "unknown")
        tool_args = input_data.get("args", {})
        result = input_data.get("result", {})
        on_tool_call(tool_name, tool_args, result)
        return 0
    elif hook_name == "on_session_end":
        result = on_session_end()
    else:
        print(f"未知的 hook: {hook_name}")
        return 1
    
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
