# 自主进化系统使用指南

**版本**: v1.0  
**创建日期**: 2026 年 3 月 30 日  
**状态**: ✅ 已部署并运行

---

## 一、系统概述

### 1.1 核心组件

```
自主进化系统
├── 后台工作进程 (background_worker.py)
│   ├── 健康检查
│   ├── 队列维护
│   ├── 死锁检测
│   └── 进化触发
│
├── 任务执行器 (auto_task_executor.py)
│   ├── 自动获取任务
│   ├── 按类型执行
│   ├── 自动验证
│   └── 状态更新
│
├── 子任务分解器 (subtask_decomposer.py)
│   ├── 宏观任务分解
│   ├── 模板匹配
│   ├── 子任务创建
│   └── 队列添加
│
├── Qwen Hook (qwen_hook.py)
│   ├── 会话开始钩子
│   ├── 工具调用钩子
│   ├── 会话结束钩子
│   └── 子任务创建
│
└── 决策引擎 (decision_engine.py)
    ├── 项目状态分析
    ├── 进化动作决策
    └── 任务列表生成
```

### 1.2 工作机制

```
┌─────────────────────────────────────────────────────────────────┐
│                    自主进化循环                                  │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  1. 后台工作进程 (每 5 分钟)                                    │
│     → 健康检查 → 队列维护 → 死锁检测 → 进化触发                │
│                                                                 │
│  2. 任务执行器 (持续运行)                                       │
│     → 获取任务 → 执行任务 → 验证结果 → 更新状态                │
│                                                                 │
│  3. 子任务分解器 (按需触发)                                     │
│     → 检测宏观任务 → 匹配模板 → 分解子任务 → 添加队列          │
│                                                                 │
│  4. Qwen Hook (会话触发)                                        │
│     → 会话开始 → 工具调用 → 会话结束 → 状态同步                │
│                                                                 │
│  5. 决策引擎 (按需调用)                                         │
│     → 分析状态 → 决策动作 → 生成任务 → 优化策略                │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 二、快速启动

### 2.1 一键启动（推荐）

```batch
# 全自动持续进化模式
F:\aa\stigmergy-eb-edu\start_auto_evolution.bat
```

**功能**:
- ✅ 启动后台工作进程
- ✅ 启动任务执行器
- ✅ 每 5 分钟自动循环
- ✅ 自动记录日志

### 2.2 分组件启动

```batch
# 方式 1: 仅后台工作进程
F:\aa\stigmergy-eb-edu\run_evolution_background.bat

# 方式 2: 仅任务执行器（单次）
python F:\aa\stigmergy-eb-edu\scripts\evolution\auto_task_executor.py --max-iterations 1

# 方式 3: 仅任务执行器（持续）
python F:\aa\stigmergy-eb-edu\scripts\evolution\auto_task_executor.py --continuous

# 方式 4: 仅子任务分解器
python F:\aa\stigmergy-eb-edu\scripts\evolution\subtask_decomposer.py
```

### 2.3 Qwen CLI 集成

在 Qwen CLI 中自动触发（需要配置 iFlow hooks）：

```json
{
  "project_hooks": {
    "enabled": true,
    "on_session_start": "python scripts/evolution/qwen_hook.py on_session_start",
    "on_tool_call": "python scripts/evolution/qwen_hook.py on_tool_call",
    "on_session_end": "python scripts/evolution/qwen_hook.py on_session_end"
  }
}
```

---

## 三、任务执行流程

### 3.1 任务获取

```python
# 自动从队列获取最高优先级任务
优先级顺序：P0 > P1 > P2 > P3

# 任务类型识别
- fix: 修复类任务
- develop: 开发类任务
- deploy: 部署类任务
- enhance: 增强类任务
- check: 检查类任务
- create: 创建类任务
- optimize: 优化类任务
```

### 3.2 任务分解

**宏观任务自动分解**:

```
输入：实现用户认证系统 (8 小时)
    ↓
输出：
  1. 创建用户模型 (2 小时)
  2. 实现注册 API (3 小时)
  3. 实现登录 API (3 小时)
  4. 实现 JWT 认证 (4 小时)
  5. 实现权限中间件 (3 小时)
  6. 编写认证测试 (2 小时)
  7. API 文档编写 (1 小时)
```

### 3.3 任务执行

```python
# 执行策略
if task_type == "fix":
    # 运行测试 → 分析失败 → 修复代码 → 验证
elif task_type == "develop":
    # 分析需求 → 设计方案 → 编码实现 → 测试
elif task_type == "deploy":
    # 准备环境 → 部署文件 → 配置 → 验证
elif task_type == "create":
    # 创建文件 → 填充内容 → 格式化 → 验证
```

### 3.4 结果验证

```python
# 验证标准
- 文件创建 → 检查文件存在性
- 代码修改 → 运行 lsp_diagnostics
- 功能开发 → 运行相关测试
- 文档更新 → 检查内容完整性
```

---

## 四、监控和管理

### 4.1 查看状态

```bash
# 查看进化状态
cat .evolution/state.json

# 查看任务队列
cat .evolution/queue.json

# 查看 Qwen Hook 状态
cat .evolution/qwen_hook_state.json
```

### 4.2 查看日志

```bash
# 实时日志（PowerShell）
Get-Content .evolution\auto_evolution.log -Wait -Tail 50

# 实时日志（CMD）
type .evolution\auto_evolution.log

# 查看最新 100 行
Get-Content .evolution\auto_evolution.log -Tail 100
```

### 4.3 管理任务队列

```bash
# 添加紧急任务
# 编辑 .evolution/queue.json，添加到 pending 数组

# 暂停任务执行
# Ctrl+C 停止自动循环

# 清空失败队列
# 编辑 .evolution/queue.json，清空 failed 数组
```

---

## 五、任务模板系统

### 5.1 内置模板

**开发类模板**:
- `user_auth`: 用户认证系统（7 个子任务）
- `tenant_management`: 租户管理系统（7 个子任务）
- `class_management`: 班级管理系统（5 个子任务）

**修复类模板**:
- `test_failure`: 测试失败修复（5 个子任务）
- `bug_fix`: Bug 修复（6 个子任务）

**部署类模板**:
- `evolution_engine`: 进化引擎部署（8 个子任务）

### 5.2 模板匹配

```python
# 关键词匹配
"auth" or "认证" or "登录" or "注册" → user_auth 模板
"tenant" or "租户" or "学校" → tenant_management 模板
"class" or "班级" → class_management 模板
"test" and "失败" → test_failure 模板
"bug" or "缺陷" → bug_fix 模板
"evolution" or "进化" → evolution_engine 模板
```

### 5.3 自定义模板

在 `subtask_decomposer.py` 的 `TASK_TEMPLATES` 字典中添加：

```python
TASK_TEMPLATES = {
    "develop": {
        "your_feature": [
            {"name": "子任务 1", "type": "create", "estimated_hours": 2},
            {"name": "子任务 2", "type": "develop", "estimated_hours": 3},
            # ...
        ]
    }
}
```

---

## 六、高级配置

### 6.1 环境变量

```bash
# 设置最大并发任务数
set EVOLUTION_MAX_CONCURRENT=3

# 设置任务超时时间（秒）
set EVOLUTION_TASK_TIMEOUT=600

# 设置检查间隔（秒）
set EVOLUTION_CHECK_INTERVAL=300
```

### 6.2 质量门控

```python
# 在 auto_task_executor.py 中配置
quality_gate = {
    "min_score": 0.85,  # 最低质量分数
    "auto_rollback": True,  # 自动回滚
    "require_tests": True,  # 需要测试
    "require_docs": True  # 需要文档
}
```

### 6.3 通知配置

```python
# 任务完成通知
notification_config = {
    "enabled": True,
    "on_task_complete": True,
    "on_task_failed": True,
    "on_queue_empty": False
}
```

---

## 七、故障排除

### 7.1 常见问题

**问题 1: Python 未找到**

```bash
# 解决：安装 Python 3.8+ 并添加到 PATH
python --version
```

**问题 2: 任务队列不更新**

```bash
# 解决：检查 JSON 格式
python -c "import json; json.load(open('.evolution/queue.json'))"
```

**问题 3: 任务执行卡住**

```bash
# 解决：检查超时任务
# 编辑 .evolution/queue.json，将 running 中的任务移回 pending
```

**问题 4: 日志文件过大**

```bash
# 解决：定期清理日志
# 保留最近 1000 行
Get-Content .evolution\auto_evolution.log -Tail 1000 | Set-Content .evolution\auto_evolution.log.tmp
move /Y .evolution\auto_evolution.log.tmp .evolution\auto_evolution.log
```

### 7.2 调试模式

```bash
# 启用详细日志
python scripts/evolution/auto_task_executor.py --verbose

# 单次迭代调试
python scripts/evolution/auto_task_executor.py --max-iterations 1
```

---

## 八、最佳实践

### 8.1 任务设计

✅ **好的任务**:
- 具体明确（可执行）
- 时间估算合理（2-8 小时）
- 有明确的验收标准
- 优先级清晰

❌ **不好的任务**:
- 模糊抽象（"优化系统"）
- 时间估算过大（>20 小时）
- 没有验收标准
- 优先级混乱

### 8.2 任务分解

**原则**:
1. 每个子任务 ≤ 4 小时
2. 子任务之间有明确顺序
3. 每个子任务可独立验证
4. 子任务总数 ≤ 10 个

### 8.3 执行策略

1. **优先处理 P0 任务**
2. **批量处理同类型任务**
3. **定期清理失败队列**
4. **保持队列大小合理（<50）**

---

## 九、性能优化

### 9.1 并发执行

```python
# 未来支持
max_concurrent_tasks = 3  # 最多同时执行 3 个任务
```

### 9.2 任务缓存

```python
# 缓存已执行任务结果
# 避免重复执行相同任务
```

### 9.3 智能调度

```python
# 根据任务依赖关系调度
# 优先执行阻塞其他任务的任务
```

---

## 十、未来规划

### 10.1 短期（v1.1）

- [ ] 支持任务依赖关系
- [ ] 支持任务优先级动态调整
- [ ] 支持任务执行历史记录

### 10.2 中期（v1.2）

- [ ] 支持并发任务执行
- [ ] 支持任务执行策略学习
- [ ] 支持任务执行质量评估

### 10.3 长期（v2.0）

- [ ] 支持多智能体协作
- [ ] 支持任务自动发现
- [ ] 支持进化策略自主优化

---

## 十一、总结

### 11.1 核心优势

1. **全自动**: 无需人工干预，持续运行
2. **智能化**: 自动分解任务，自动决策
3. **可扩展**: 支持自定义模板和策略
4. **可观测**: 完整的日志和状态追踪

### 11.2 使用建议

1. **启动后无需频繁干预**
2. **定期检查任务队列**
3. **及时添加新任务**
4. **关注日志中的异常**

### 11.3 联系方式

- 项目文档：F:\aa\stigmergy-eb-edu\README.md
- 进度日志：F:\aa\stigmergy-eb-edu\progress.md
- 进化文档：F:\aa\stigmergy-eb-edu\EVOLUTION_ENGINE_DEPLOYMENT_SUMMARY.md

---

**文档版本**: v1.0  
**创建日期**: 2026-03-30  
**维护者**: Soul Agent  
**更新周期**: 每月更新
