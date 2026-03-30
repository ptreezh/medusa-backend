# iFlow Hooks 持续进化系统设计方案

## 一、系统架构

### 1.1 核心组件

```
┌─────────────────────────────────────────────────────────────────┐
│                    iFlow CLI (宿主环境)                         │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              hooks.json (iFlow系统hooks)                   │  │
│  │   - on_tool_call: 每次工具调用后触发                       │  │
│  │   - on_message: 每次消息后触发                            │  │
│  │   - on_session_start: 会话开始触发                         │  │
│  │   - on_session_end: 会话结束触发                          │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│              电商AI实训平台进化引擎                              │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐   │
│  │  感知器     │  │  决策器     │  │  执行器              │   │
│  │ (Sensor)    │  │ (Brain)     │  │ (Executor)          │   │
│  └─────────────┘  └─────────────┘  └─────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    进化工作队列                                   │
│  ┌────────┬────────┬────────┬────────┬────────┬────────┐      │
│  │任务 #1 │任务 #2 │任务 #3 │任务 #4 │任务 #5 │ ...    │      │
│  └────────┴────────┴────────┴────────┴────────┴────────┘      │
└─────────────────────────────────────────────────────────────────┘
```

### 1.2 iFlow Hooks 机制

iFlow CLI 支持以下 hooks：

| Hook名称 | 触发时机 | 用途 |
|---------|---------|------|
| `on_tool_call` | 每次工具调用后 | 监控执行、收集指标 |
| `on_message` | 每次用户消息后 | 对话分析、意图识别 |
| `on_session_start` | 会话开始 | 加载上下文、初始化状态 |
| `on_session_end` | 会话结束 | 保存状态、生成报告 |
| `on_file_change` | 文件变更 | 触发质量检查 |
| `on_timer` | 定时器 | 周期性任务 |

---

## 二、不眠不休进化方案

### 2.1 方案设计

为实现"不眠不休持续进化"，采用多层次hooks触发机制：

```
┌─────────────────────────────────────────────────────────────────┐
│                    进化触发层级                                  │
├─────────────────────────────────────────────────────────────────┤
│  Level 1: 即时响应层 (on_tool_call)                            │
│    → 每次工具调用后立即检查是否需要进化                          │
│    → 响应延迟: < 1秒                                           │
│                                                                 │
│  Level 2: 会话维持层 (on_message)                              │
│    → 用户消息后检查任务队列                                      │
│    → 响应延迟: < 5秒                                           │
│                                                                 │
│  Level 3: 持续工作层 (Background Process)                      │
│    → 后台进程持续执行任务                                       │
│    → 响应延迟: 无                                               │
│                                                                 │
│  Level 4: 定时检查层 (on_timer)                                │
│    → 定期全系统健康检查                                         │
│    → 响应延迟: 按配置间隔                                       │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 hooks.json 配置

在项目根目录创建 `.iflow/hooks.json`：

```json
{
  "version": "2.0",
  "name": "stigmergy-eb-edu-evolution",
  "description": "电商AI实训平台持续进化系统",
  
  "hooks": {
    "on_tool_call": {
      "enabled": true,
      "priority": 100,
      "script": "F:/aa/stigmergy-eb-edu/scripts/evolution/hook_tool_call.py",
      "conditions": [
        {
          "tool": "write_file",
          "action": "check_evolution_need"
        },
        {
          "tool": "read_file", 
          "action": "update_context_cache"
        }
      ],
      "timeout": 5000,
      "retry": 2
    },
    
    "on_message": {
      "enabled": true,
      "priority": 90,
      "script": "F:/aa/stigmergy-eb-edu/scripts/evolution/hook_message.py",
      "triggers": [
        "evolution_check",
        "task_queue_process",
        "context_sync"
      ],
      "timeout": 10000,
      "async": true
    },
    
    "on_session_start": {
      "enabled": true,
      "priority": 50,
      "script": "F:/aa/stigmergy-eb-edu/scripts/evolution/hook_session_start.py",
      "actions": [
        "load_progress_state",
        "init_evolution_engine",
        "sync_work_queue"
      ],
      "timeout": 30000
    },
    
    "on_session_end": {
      "enabled": true,
      "priority": 30,
      "script": "F:/aa/stigmergy-eb-edu/scripts/evolution/hook_session_end.py",
      "actions": [
        "save_progress_state",
        "queue_pending_tasks",
        "generate_session_report"
      ],
      "timeout": 30000
    },
    
    "on_timer": {
      "enabled": true,
      "interval": 300,
      "script": "F:/aa/stigmergy-eb-edu/scripts/evolution/hook_timer.py",
      "tasks": [
        "health_check",
        "queue_maintenance",
        "deadlock_detection"
      ]
    },
    
    "on_file_change": {
      "enabled": true,
      "watch_paths": [
        "F:/aa/stigmergy-eb-edu/skills",
        "F:/aa/stigmergy-eb-edu/courseware",
        "F:/aa/stigmergy-eb-edu/progress_log.md"
      ],
      "script": "F:/aa/stigmergy-eb-edu/scripts/evolution/hook_file_change.py",
      "debounce": 2000,
      "actions": [
        "quality_verify",
        "consistency_check",
        "update_index"
      ]
    }
  },
  
  "evolution_engine": {
    "always_on": true,
    "max_concurrent_tasks": 3,
    "task_timeout": 600,
    "retry_policy": {
      "max_retries": 3,
      "backoff_multiplier": 2,
      "initial_delay": 5
    },
    "quality_gate": {
      "min_score": 0.85,
      "auto_rollback": true
    }
  },
  
  "work_queue": {
    "backend": "file",
    "persist_path": "F:/aa/stigmergy-eb-edu/.evolution/queue.json",
    "max_size": 1000,
    "ttl": 86400
  },
  
  "state_management": {
    "persist_path": "F:/aa/stigmergy-eb-edu/.evolution/state.json",
    "sync_interval": 60,
    "checkpoint_interval": 300
  }
}
```

---

## 三、核心执行脚本

### 3.1 hook_tool_call.py - 工具调用钩子

```python
#!/usr/bin/env python3
"""
工具调用钩子 - 每次工具执行后检查进化需求
位置: scripts/evolution/hook_tool_call.py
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

def load_state():
    """加载进化状态"""
    if STATE_FILE.exists():
        with open(STATE_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"last_evolution": None, "consecutive_success": 0, "context": {}}

def save_state(state):
    """保存进化状态"""
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(STATE_FILE, 'w', encoding='utf-8') as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

def check_tool_result(tool_name, result):
    """检查工具执行结果，判断是否需要触发进化"""
    state = load_state()
    
    # 检查文件写入结果
    if tool_name == "write_file":
        if result.get("success"):
            state["last_file_write"] = datetime.now().isoformat()
            state["context"]["pending_review"] = state["context"].get("pending_review", 0) + 1
    
    # 检查读取结果 - 更新上下文缓存
    elif tool_name == "read_file":
        if result.get("content"):
            state["context"]["cache"] = result["content"][:1000]
    
    save_state(state)
    return {"trigger_evolution": False, "reason": None}

def main():
    """主入口 - 接收iFlow传递的工具调用信息"""
    input_data = json.loads(sys.stdin.read())
    
    tool_name = input_data.get("tool", "")
    tool_args = input_data.get("args", {})
    result = input_data.get("result", {})
    
    # 分析工具调用结果
    decision = check_tool_result(tool_name, result)
    
    # 输出决策结果
    print(json.dumps(decision))

if __name__ == "__main__":
    main()
```

### 3.2 hook_message.py - 消息钩子

```python
#!/usr/bin/env python3
"""
消息钩子 - 每次用户消息后处理进化任务
位置: scripts/evolution/hook_message.py
"""

import json
import sys
import os
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")
QUEUE_FILE = PROJECT_ROOT / ".evolution" / "queue.json"
STATE_FILE = PROJECT_ROOT / ".evolution" / "state.json"

def load_queue():
    """加载任务队列"""
    if QUEUE_FILE.exists():
        with open(QUEUE_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"pending": [], "running": [], "completed": [], "failed": []}

def save_queue(queue):
    """保存任务队列"""
    QUEUE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(QUEUE_FILE, 'w', encoding='utf-8') as f:
        json.dump(queue, f, ensure_ascii=False, indent=2)

def process_message(message):
    """处理用户消息，提取进化任务"""
    queue = load_queue()
    
    # 检查是否有待处理任务
    pending_count = len(queue.get("pending", []))
    
    # 解析消息中的隐含任务
    tasks_to_add = []
    
    # 关键词触发
    keywords = {
        "完善": "enhance",
        "检查": "check", 
        "优化": "optimize",
        "创建": "create",
        "修复": "fix",
        "更新": "update"
    }
    
    for keyword, task_type in keywords.items():
        if keyword in message:
            tasks_to_add.append({
                "type": task_type,
                "source": "message",
                "timestamp": datetime.now().isoformat(),
                "message": message[:200]
            })
    
    # 添加任务到队列
    if tasks_to_add:
        queue["pending"].extend(tasks_to_add)
        save_queue(queue)
    
    return {
        "tasks_added": len(tasks_to_add),
        "pending_count": pending_count + len(tasks_to_add),
        "should_continue": pending_count > 0
    }

def main():
    """主入口"""
    input_data = json.loads(sys.stdin.read())
    message = input_data.get("message", "")
    
    result = process_message(message)
    print(json.dumps(result))

if __name__ == "__main__":
    main()
```

### 3.3 hook_session_start.py - 会话开始钩子

```python
#!/usr/bin/env python3
"""
会话开始钩子 - 初始化进化引擎，加载状态
位置: scripts/evolution/hook_session_start.py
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
    progress_file = PROJECT_ROOT / "progress_log.md"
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
        
        if elapsed > 600:  # 10分钟超时
            task["status"] = "timeout"
            queue["failed"].append(task)
            queue["running"].remove(task)
    
    with open(QUEUE_FILE, 'w', encoding='utf-8') as f:
        json.dump(queue, f, ensure_ascii=False, indent=2)
    
    return {"queue_size": len(queue.get("pending", [])), "running": len(queue.get("running", []))}

def main():
    """主入口"""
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
        "queue_status": queue_status
    }
    
    print(json.dumps(result))

if __name__ == "__main__":
    main()
```

### 3.4 hook_timer.py - 定时任务钩子

```python
#!/usr/bin/env python3
"""
定时任务钩子 - 后台持续执行的健康检查和队列维护
位置: scripts/evolution/hook_timer.py
"""

import json
import sys
from pathlib import Path
from datetime import datetime, timedelta
import random

PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")
STATE_FILE = PROJECT_ROOT / ".evolution" / "state.json"
QUEUE_FILE = PROJECT_ROOT / ".evolution" / "queue.json"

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
    if STATE_FILE.exists():
        with open(STATE_FILE, 'r', encoding='utf-8') as f:
            state = json.load(f)
        
        last_update = state.get("last_update")
        if last_update:
            last_time = datetime.fromisoformat(last_update)
            elapsed = (datetime.now() - last_time).total_seconds()
            
            if elapsed > 3600:  # 1小时无更新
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
    consecutive_fail = state.get("consecutive_fail", 0)
    if consecutive_fail > 5:
        # 重置状态
        state["consecutive_fail"] = 0
        state["last_error"] = "deadlock_detected_and_reset"
        
        with open(STATE_FILE, 'w', encoding='utf-8') as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
        
        return {"deadlock": True, "action": "reset"}
    
    return {"deadlock": False}

def trigger_background_evolution():
    """触发后台进化"""
    # 模拟AI自动决策
    state = {}
    if STATE_FILE.exists():
        with open(STATE_FILE, 'r', encoding='utf-8') as f:
            state = json.load(f)
    
    # 随机触发进化检查（避免过于频繁）
    if random.random() < 0.3:  # 30%概率
        state["pending_evolution"] = True
        state["last_evolution_check"] = datetime.now().isoformat()
        
        with open(STATE_FILE, 'w', encoding='utf-8') as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
        
        return {"triggered": True}
    
    return {"triggered": False}

def main():
    """主入口"""
    results = {
        "timestamp": datetime.now().isoformat(),
        "health": health_check(),
        "queue": queue_maintenance(),
        "deadlock": deadlock_detection(),
        "evolution": trigger_background_evolution()
    }
    
    print(json.dumps(results))

if __name__ == "__main__":
    main()
```

---

## 四、后台持续工作模式

### 4.1 后台进程配置

创建 `run_evolution_background.bat`：

```batch
@echo off
echo ========================================
echo 电商AI实训平台 - 不眠不休进化系统
echo ========================================
echo.

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

REM 创建必要的目录
if not exist "F:\aa\stigmergy-eb-edu\.evolution" mkdir "F:\aa\stigmergy-eb-edu\.evolution"

echo [启动] 进化引擎已启动
echo [模式] 不眠不休持续工作
echo [间隔] 每5分钟健康检查
echo.
echo 按 Ctrl+C 停止
echo.

REM 持续运行定时检查
:loop
python "F:\aa\stigmergy-eb-edu\scripts\evolution\hook_timer.py"
timeout /t 300 /nobreak >nul
goto loop
```

### 4.2 Windows服务模式（可选）

创建 `install_evolution_service.ps1`：

```powershell
# 安装为Windows服务
$serviceName = "StigmergyEBEduEvolution"
$scriptPath = "F:\aa\stigmergy-eb-edu\scripts\evolution\background_worker.py"

$service = Get-Service -Name $serviceName -ErrorAction SilentlyContinue

if ($service) {
    Write-Host "服务已存在，正在重启..."
    Restart-Service -Name $serviceName
} else {
    Write-Host "正在安装服务..."
    
    $nssm = "nssm.exe"
    
    # 使用nssm创建服务
    & $nssm install $serviceName "python" "$scriptPath"
    & $nssm set $serviceName AppDirectory "F:\aa\stigmergy-eb-edu"
    & $nssm set $serviceName DisplayName "电商AI实训平台进化引擎"
    & $nssm set $serviceName Description "不眠不休持续优化电商AI实训平台"
    & $nssm set $serviceName Start SERVICE_AUTO_START
    
    Write-Host "服务安装完成，正在启动..."
    Start-Service -Name $serviceName
}

Write-Host "进化引擎已作为Windows服务运行"
```

---

## 五、进化决策引擎

### 5.1 AI决策逻辑

创建 `scripts/evolution/decision_engine.py`：

```python
#!/usr/bin/env python3
"""
进化决策引擎 - 智能判断需要做什么
"""

import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path("F:/aa/stigmergy-eb-edu")

def analyze_project_state():
    """分析项目当前状态"""
    
    # 读取feature_list.json
    feature_file = PROJECT_ROOT / "feature_list.json"
    features = {}
    if feature_file.exists():
        with open(feature_file, 'r', encoding='utf-8') as f:
            features = json.load(f)
    
    # 统计完成情况
    total = len(features.get("features", []))
    completed = sum(1 for f in features.get("features", []) 
                   if f.get("status") == "completed")
    
    # 读取进度日志
    progress_file = PROJECT_ROOT / "progress_log.md"
    last_update = None
    if progress_file.exists():
        content = progress_file.read_text(encoding='utf-8')
        # 提取最后更新时间
        for line in content.split('\n'):
            if '更新日期' in line or '## 当前焦点' in line:
                last_update = line
    
    return {
        "total_features": total,
        "completed": completed,
        "completion_rate": completed / total if total > 0 else 0,
        "last_update": last_update
    }

def decide_evolution_action(state):
    """决定进化动作"""
    
    completion_rate = state["completion_rate"]
    
    if completion_rate >= 0.95:
        return {
            "action": "polish",
            "priority": "low",
            "description": "打磨细节，提升质量"
        }
    elif completion_rate >= 0.7:
        return {
            "action": "complete",
            "priority": "high", 
            "description": "完成剩余功能"
        }
    elif completion_rate >= 0.3:
        return {
            "action": "accelerate",
            "priority": "high",
            "description": "加速开发进度"
        }
    else:
        return {
            "action": "bootstrap",
            "priority": "critical",
            "description": "启动基础架构"
        }

def generate_task_list(action, state):
    """生成具体任务列表"""
    
    tasks = []
    
    if action == "polish":
        tasks = [
            {"task": "检查并修复文档格式", "priority": 1},
            {"task": "优化代码注释", "priority": 2},
            {"task": "完善示例代码", "priority": 3}
        ]
    elif action == "complete":
        tasks = [
            {"task": "检查未完成的功能", "priority": 1},
            {"task": "补充测试用例", "priority": 2},
            {"task": "更新文档", "priority": 3}
        ]
    elif action == "accelerate":
        tasks = [
            {"task": "创建基础文件结构", "priority": 1},
            {"task": "实现核心功能", "priority": 2},
            {"task": "添加示例", "priority": 3}
        ]
    else:
        tasks = [
            {"task": "初始化项目结构", "priority": 1},
            {"task": "配置开发环境", "priority": 2},
            {"task": "创建基础文档", "priority": 3}
        ]
    
    return tasks

def main():
    """主入口"""
    state = analyze_project_state()
    decision = decide_evolution_action(state)
    tasks = generate_task_list(decision["action"], state)
    
    result = {
        "timestamp": datetime.now().isoformat(),
        "project_state": state,
        "decision": decision,
        "tasks": tasks
    }
    
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
```

---

## 六、启动与配置

### 6.1 快速启动

```batch
REM 方式1: 直接运行后台进程
F:\aa\stigmergy-eb-edu\run_evolution_background.bat

REM 方式2: 安装为Windows服务（需要管理员权限）
powershell -ExecutionPolicy Bypass -File F:\aa\stigmergy-eb-edu\install_evolution_service.ps1
```

### 6.2 iFlow集成

在用户的 iFlow 配置中添加项目级别的hooks：

```json
{
  "project_hooks": {
    "enabled": true,
    "project_path": "F:/aa/stigmergy-eb-edu",
    "hooks_file": "F:/aa/stigmergy-eb-edu/.iflow/hooks.json"
  }
}
```

### 6.3 监控面板

创建 `.evolution/dashboard.html` 用于查看进化状态：

```html
<!DOCTYPE html>
<html>
<head>
    <title>进化系统监控面板</title>
    <meta charset="UTF-8">
    <meta http-equiv="refresh" content="30">
    <style>
        body { font-family: 'Microsoft YaHei', sans-serif; 
               background: #1a1a2e; color: #eee; padding: 20px; }
        .status { display: flex; gap: 20px; flex-wrap: wrap; }
        .card { background: #16213e; padding: 20px; border-radius: 8px; 
                min-width: 200px; }
        .card h3 { color: #0f3460; margin-top: 0; }
        .running { color: #00ff88; }
        .stopped { color: #ff4444; }
    </style>
</head>
<body>
    <h1>🧬 电商AI实训平台 - 进化监控</h1>
    <p>最后更新: <span id="timestamp"></span></p>
    
    <div class="status">
        <div class="card">
            <h3>引擎状态</h3>
            <p class="running">● 运行中</p>
        </div>
        <div class="card">
            <h3>待处理任务</h3>
            <p id="pending">-</p>
        </div>
        <div class="card">
            <h3>进行中</h3>
            <p id="running">-</p>
        </div>
        <div class="card">
            <h3>已完成</h3>
            <p id="completed">-</p>
        </div>
    </div>
    
    <script>
        async function updateStatus() {
            const response = await fetch('../.evolution/state.json');
            const state = await response.json();
            
            document.getElementById('timestamp').textContent = new Date().toLocaleString();
        }
        
        updateStatus();
        setInterval(updateStatus, 30000);
    </script>
</body>
</html>
```

---

## 七、工作流程

```
┌─────────────────────────────────────────────────────────────────┐
│                     不眠不休进化流程                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  1. [启动] 后台进程或iFlow hooks 激活                           │
│       ↓                                                         │
│  2. [检测] hook_timer.py 每5分钟健康检查                         │
│       ↓                                                         │
│  3. [分析] decision_engine.py 分析项目状态                     │
│       ↓                                                         │
│  4. [决策] 判断需要执行的动作 (polish/complete/accelerate)      │
│       ↓                                                         │
│  5. [生成] 生成具体任务列表                                      │
│       ↓                                                         │
│  6. [执行] 调用iFlow工具执行任务                                 │
│       ↓                                                         │
│  7. [验证] quality_gate 检查质量                                 │
│       ↓                                                         │
│  8. [记录] 更新progress_log.md                                  │
│       ↓                                                         │
│  9. [循环] 返回步骤2继续                                        │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 八、预期效果

| 指标 | 目标值 | 说明 |
|------|--------|------|
| 运行时间 | 7×24小时 | 不眠不休持续工作 |
| 任务处理延迟 | < 10秒 | 消息触发响应时间 |
| 质量分数 | ≥ 85% | 自动质量门禁 |
| 自动完成率 | ≥ 80% | 无需人工干预的任务 |
| 故障恢复 | < 5分钟 | 死锁自动检测恢复 |