# 技能自我进化系统 - 使用示例

## 示例1: 自动触发进化检查

```yaml
# evolution_trigger.yaml
triggers:
  # 定时触发 - 每30分钟检查
  schedule:
    enabled: true
    interval: 30  # 分钟
    action: /evolve
    
  # 事件触发 - 代码变更时
  on_commit:
    enabled: true
    branches: ['main', 'develop']
    action: /evolve --scope=changed
    
  # 手动触发
  manual:
    trigger: "/evolve"
    aliases: ["/优化", "/self-improve"]
    
  # 阈值触发 - 质量下降时
  quality_threshold:
    enabled: true
    min_score: 0.85
    action: /evolve --urgent
```

## 示例2: 进化决策流程

```python
# LLM驱动的进化决策
class EvolutionDecisionMaker:
    """进化决策器"""
    
    def analyze_and_decide(self):
        """LLM分析并决策"""
        
        # 1. 收集当前状态
        status = self._gather_status()
        
        # 2. LLM分析
        analysis = self.llm.analyze(f"""
            项目当前状态:
            - 技能数量: {status['skill_count']}
            - 技能示例覆盖率: {status['example_coverage']}%
            - 质量分数: {status['quality_score']}
            - 最近活动: {status['recent_activity']}
            
            请分析:
            1. 当前最需要改进的方面
            2. 改进的优先级
            3. 具体的改进措施
        """)
        
        # 3. LLM决策
        decision = self.llm.decide(f"""
            分析结果: {analysis}
            
            当前可用资源:
            - 时间预算: 60秒
            - 可创建文件数: 5个
            
            请决定:
            1. 是否进行进化?
            2. 进化的具体内容?
            3. 预期效果?
        """)
        
        return {
            'analysis': analysis,
            'decision': decision,
            'confidence': self._calculate_confidence(analysis, decision)
        }
```

## 示例3: 质量门禁检查

```python
# 质量门禁
class QualityGate:
    """质量门禁"""
    
    THRESHOLDS = {
        'accuracy': 0.90,    # 准确率 ≥90%
        'completeness': 0.85, # 完整度 ≥85%
        'freshness': 0.80,   # 新鲜度 ≥80%
        'consistency': 0.90   # 一致性 ≥90%
    }
    
    def check_quality(self, changes):
        """检查质量"""
        
        results = {}
        
        # 准确性检查
        results['accuracy'] = self._check_accuracy(changes)
        
        # 完整性检查
        results['completeness'] = self._check_completeness(changes)
        
        # 新鲜度检查
        results['freshness'] = self._check_freshness(changes)
        
        # 一致性检查
        results['consistency'] = self._check_consistency(changes)
        
        # 总体评分
        overall_score = sum(
            results[k] * self._get_weight(k) 
            for k in results
        )
        
        return {
            'scores': results,
            'overall': overall_score,
            'passed': overall_score >= 0.85,
            'details': self._generate_report(results)
        }
    
    def enforce_gate(self, quality_result):
        """执行质量门禁"""
        if not quality_result['passed']:
            # 回滚或警告
            self._notify_failure(quality_result)
            return False
        else:
            # 允许通过
            self._log_success(quality_result)
            return True
```

## 示例4: 进化日志记录

```python
# 进化日志
class EvolutionLogger:
    """进化日志"""
    
    def log_evolution(self, cycle_id, data):
        """记录进化"""
        
        log_entry = {
            'cycle_id': cycle_id,
            'timestamp': datetime.now().isoformat(),
            'trigger': data['trigger'],
            'analysis': data['analysis'],
            'changes': data['changes'],
            'quality_scores': data['quality'],
            'status': data['status'],
            'duration': data.get('duration', 0)
        }
        
        # 写入进度日志
        self._append_to_progress_log(log_entry)
        
        # 写入详细日志
        self._write_detailed_log(log_entry)
        
        # 更新统计
        self._update_statistics(log_entry)
        
        return log_entry
    
    def generate_evolution_report(self, time_range='7d'):
        """生成进化报告"""
        
        logs = self._get_logs(time_range)
        
        report = {
            'period': time_range,
            'total_cycles': len(logs),
            'success_rate': self._calc_success_rate(logs),
            'avg_quality': self._calc_avg_quality(logs),
            'common_improvements': self._find_common_changes(logs),
            'trends': self._analyze_trends(logs)
        }
        
        return report
```

## 示例5: 技能自检流程

```python
# 技能自检
class SkillSelfCheck:
    """技能自检"""
    
    def check_skill_health(self, skill_name):
        """检查技能健康度"""
        
        skill_path = f"skills/{skill_name}"
        
        checks = {
            'structure': self._check_structure(skill_path),
            'documentation': self._check_documentation(skill_path),
            'examples': self._check_examples(skill_path),
            'tests': self._check_tests(skill_path),
            'config': self._check_config(skill_path)
        }
        
        health_score = sum(
            checks[k]['score'] * self._get_weight(k)
            for k in checks
        )
        
        return {
            'skill': skill_name,
            'health_score': health_score,
            'checks': checks,
            'issues': self._collect_issues(checks),
            'recommendations': self._generate_recommendations(checks)
        }
    
    def auto_fix_common_issues(self):
        """自动修复常见问题"""
        
        issues = self._scan_all_skills()
        
        fixed = []
        for issue in issues:
            if self._can_auto_fix(issue):
                self._apply_fix(issue)
                fixed.append(issue)
        
        return {
            'scanned': len(issues),
            'fixed': len(fixed),
            'details': fixed
        }
```

## 示例6: 进化配置管理

```yaml
# hooks_config.yaml - 进化系统配置
evolution:
  enabled: true
  mode: "auto"  # auto | manual | hybrid
  
  scheduling:
    interval_minutes: 30
    max_duration_seconds: 120
    max_changes_per_cycle: 5
    
  quality_gates:
    enabled: true
    min_overall_score: 0.85
    thresholds:
      accuracy: 0.90
      completeness: 0.85
      freshness: 0.80
      consistency: 0.90
      
  decision_making:
    llm_provider: "qwen"
    model: "qwen-max"
    temperature: 0.7
    
  notifications:
    on_success: true
    on_failure: true
    on_threshold_breach: true
    
  logging:
    level: "info"
    retention_days: 30
    detailed_logging: true
```
