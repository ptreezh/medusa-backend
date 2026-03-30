# 进化引擎部署指南

## 目录结构

```
.evolution/
├── state.json                 # 进化状态
├── queue.json                 # 任务队列
├── worker.log                 # 工作日志
├── reflections/               # 反思报告
└── soul.md                    # 进化引擎身份定义

.iflow/
└── hooks.json                 # iFlow hooks 配置

scripts/evolution/
├── hook_session_start.py      # 会话开始钩子
├── hook_session_end.py        # 会话结束钩子
├── decision_engine.py         # 决策引擎
└── background_worker.py       # 后台工作进程

run_evolution_background.bat   # Windows 启动脚本
```

## 快速启动

### 方式 1: 手动启动后台进程

```batch
F:\aa\stigmergy-eb-edu\run_evolution_background.bat
```

### 方式 2: 测试运行

```bash
# 测试会话开始钩子
python F:\aa\stigmergy-eb-edu\scripts\evolution\hook_session_start.py

# 测试决策引擎
python F:\aa\stigmergy-eb-edu\scripts\evolution\decision_engine.py

# 测试后台工作进程（运行一次检查）
python F:\aa\stigmergy-eb-edu\scripts\evolution\background_worker.py
```

## 配置文件说明

### .iflow/hooks.json

iFlow 项目级 hooks 配置，定义会话开始/结束时的自动化操作。

### .evolution/state.json

进化状态文件，记录：
- 会话 ID 和起止时间
- 任务统计（总数/完成/失败）
- 质量评分历史
- 失败策略记录
- 最后突破点

### .evolution/queue.json

任务队列文件，包含：
- pending: 待处理任务
- running: 进行中任务
- completed: 已完成任务
- failed: 失败任务

## 监控和日志

### 实时日志

```bash
# 查看实时日志（PowerShell）
Get-Content F:\aa\stigmergy-eb-edu\.evolution\worker.log -Wait -Tail 50

# 查看实时日志（CMD）
type F:\aa\stigmergy-eb-edu\.evolution\worker.log
```

### 状态检查

```bash
# 查看当前状态
cat F:\aa\stigmergy-eb-edu\.evolution\state.json

# 查看任务队列
cat F:\aa\stigmergy-eb-edu\.evolution\queue.json
```

## 工作原理

### 会话钩子流程

```
会话开始
    ↓
hook_session_start.py
    ↓
- 初始化进化引擎
- 加载进度状态
- 同步工作队列
    ↓
用户/AI 开始工作

会话结束
    ↓
hook_session_end.py
    ↓
- 保存进度状态
- 队列待处理任务
- 生成会话报告
```

### 后台工作流程

```
启动 background_worker.py
    ↓
每 5 分钟执行：
    1. 健康检查（文件完整性、状态更新）
    2. 队列维护（清理过期任务）
    3. 死锁检测（连续失败重置）
    4. 进化触发（更新检查时间）
    ↓
循环执行直到 Ctrl+C
```

## 故障排除

### 问题 1: Python 未找到

**解决**: 安装 Python 3.8+ 并添加到 PATH

```bash
# 检查 Python 安装
python --version

# 或使用完整路径
C:\Python39\python.exe --version
```

### 问题 2: 权限错误

**解决**: 以管理员身份运行 CMD/PowerShell

### 问题 3: 文件被占用

**解决**: 关闭正在编辑文件的编辑器，或重启工作进程

### 问题 4: 任务队列不更新

**解决**: 检查 state.json 和 queue.json 格式是否正确

```bash
# 验证 JSON 格式
python -c "import json; json.load(open('.evolution/state.json'))"
```

## 最佳实践

### 1. 定期查看日志

每天至少查看一次 worker.log，了解进化引擎运行状态。

### 2. 及时清理失败任务

如果 queue.json 中 failed 任务过多，分析原因后手动清理。

### 3. 备份状态文件

重要操作前备份 state.json 和 queue.json。

### 4. 合理设置任务优先级

P0 任务应当天完成，P1 任务本周完成，避免队列堆积。

## 下一步

1. ✅ 进化引擎已部署
2. 🔄 启动后台进程
3. 📋 开始执行任务队列中的任务

## 联系支持

如有问题，请查看：
- 项目文档：F:\aa\stigmergy-eb-edu\README.md
- 进度日志：F:\aa\stigmergy-eb-edu\progress.md
- 反思日志：F:\aa\stigmergy-eb-edu\.evolution\reflection_*.md
