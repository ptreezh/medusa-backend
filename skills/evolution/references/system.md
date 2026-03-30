# 技能自我进化系统 - 参考资料

## 核心概念

### 进化周期
每个进化周期包含以下阶段:
1. **触发** - 定时/手动/事件触发
2. **分析** - LLM收集并分析状态
3. **决策** - LLM规划改进方案
4. **执行** - 执行具体的改进操作
5. **验证** - 质量门禁检查
6. **记录** - 记录进化日志

### 质量门禁
质量门禁是进化系统的守门人,确保每次进化:
- 准确性 ≥ 90%
- 完整性 ≥ 85%
- 新鲜度 ≥ 80%
- 一致性 ≥ 90%

## 配置文件说明

### hooks_config.yaml
```yaml
evolution:
  enabled: true           # 是否启用进化
  mode: "auto"           # 进化模式
  
scheduling:
  interval_minutes: 30   # 检查间隔(分钟)
  max_duration_seconds: 120  # 最大执行时间
  max_changes_per_cycle: 5   # 每周期最大变更数
  
quality_gates:
  enabled: true          # 启用质量门禁
  min_overall_score: 0.85  # 最低质量分数
```

### skill.json 触发器配置
```json
{
  "triggers": [
    "/evolve",
    "执行进化检查"
  ],
  "auto_trigger": "每30分钟"
}
```

## 命令参考

### 手动触发
```bash
# 基础触发
stigmergy use evolution /evolve

# 指定范围
stigmergy use evolution /evolve --scope=skills

# 紧急模式
stigmergy use evolution /evolve --urgent

# 查看状态
stigmergy use evolution status
```

### 调度管理
```bash
# 查看调度任务
stigmergy use evolution schedule:list

# 暂停调度
stigmergy use evolution schedule:pause

# 恢复调度
stigmergy use evolution schedule:resume
```

### 日志查看
```bash
# 查看最近进化
stigmergy use evolution log --recent=10

# 查看进化统计
stigmergy use evolution stats

# 导出进化报告
stigmergy use evolution report --format=markdown
```

## 最佳实践

### 1. 渐进式进化
- 每次进化只做小幅改进
- 避免大规模重构
- 保持系统稳定性

### 2. 质量优先
- 始终通过质量门禁
- 不要为了速度牺牲质量
- 记录质量问题并改进

### 3. 可追溯性
- 详细记录每次进化
- 保留历史版本
- 便于问题排查

### 4. 资源控制
- 设置合理的超时时间
- 限制单次变更数量
- 监控资源使用

## 故障排除

### 问题: 进化未触发
- 检查定时任务是否配置正确
- 验证hooks_config.yaml语法
- 查看调度日志

### 问题: 质量门禁失败
- 检查阈值设置是否合理
- 分析失败的具体指标
- 调整改进策略

### 问题: 进化后功能异常
- 查看详细日志
- 使用回滚命令恢复
- 修复后重新尝试

### 问题: LLM决策失误
- 调整temperature参数
- 提供更多上下文
- 考虑切换到手动模式
