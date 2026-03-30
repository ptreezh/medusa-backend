# Soul 反思进化 - Skills 架构重构

**日期**: 2026-03-30  
**反思者**: Soul Agent  
**主题**: 能力本位的 Skills 架构重构

---

## 一、深度反思：当前设计的问题

### 1.1 核心问题

```
❌ 问题 1: 学生可以直接操作基础 Skills
   后果：学生只学会操作，没有培养能力
   
❌ 问题 2: 引导型 Skills 只有 1 个
   后果：大部分实训任务没有能力培养
   
❌ 问题 3: 基础 Skills 和引导型 Skills 并存
   后果：学生可能选择"捷径"，逃避思考
```

### 1.2 根本原因

**设计思维错误**:
- 把"快速操作"和"能力培养"混为一谈
- 没有明确"教学场景"和"业务场景"的边界
- 低估了学生走捷径的可能性

**正确认知**:
- 教学场景：**只允许**引导型 Skills
- 业务场景：教师/管理员使用基础 Skills
- 学生**永远不应该**直接接触基础 Skills

---

## 二、架构重构设计

### 2.1 双层架构

```
┌─────────────────────────────────────────────────────────────────┐
│  学生层（面向能力培养）                                         │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  引导型 Skills（全部实训任务）                           │   │
│  │  - eb-edu-create-product-guided (商品上架)              │   │
│  │  - eb-edu-create-order-guided (订单处理)                │   │
│  │  - eb-edu-analyze-competitors-guided (竞品分析)         │   │
│  │  - eb-edu-design-marketing-guided (营销策划)            │   │
│  │  - ... (所有实训任务)                                    │   │
│  └─────────────────────────────────────────────────────────┘   │
│                          ↓ 调用                                │
├─────────────────────────────────────────────────────────────────┤
│  基础层（面向业务执行）- 不对外公开                             │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  基础 Skills（仅内部调用）                               │   │
│  │  - eb-edu-medusa-create-product (内部)                 │   │
│  │  - eb-edu-medusa-create-order (内部)                   │   │
│  │  - eb-edu-submit-project (内部)                        │   │
│  │  - ... (仅被引导型 Skills 调用)                          │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 核心原则

| 原则 | 说明 |
|------|------|
| **学生只能看到引导型 Skills** | 基础 Skills 对学生隐藏 |
| **引导型 Skills 必须调用基础 Skills** | 决策后真正执行 |
| **每个实训任务都是引导型** | 无例外 |
| **LLM 个性化引导** | 不是硬编码问答 |

---

## 三、Skills 重构清单

### 3.1 需要改造的实训任务

| 原 Skill | 改造后 | 培养能力 |
|---------|--------|---------|
| `eb-edu-medusa-create-product` | `eb-edu-create-product-guided` ✅ | 标题优化 + 定价 + 卖点 |
| `eb-edu-medusa-create-order` | `eb-edu-create-order-guided` 📋 | 需求分析 + 配置 + 计算 |
| `eb-edu-submit-project` | `eb-edu-submit-project-guided` 📋 | 成果整理 + 自我展示 |
| `eb-edu-join-class` | `eb-edu-join-class-guided` 📋 | 团队融入 + 规则理解 |
| `eb-edu-view-grades` | `eb-edu-analyze-grades-guided` 📋 | 数据分析 + 自我反思 |
| `eb-edu-medusa-batch-products` | `eb-edu-batch-products-guided` 📋 | 批量策略 + 效率优化 |

### 3.2 新增实训任务

| Skill | 培养能力 | 状态 |
|-------|---------|------|
| `eb-edu-analyze-competitors-guided` | 市场洞察 + 数据解读 | 📋 待实现 |
| `eb-edu-design-marketing-guided` | 营销策划 + 创意能力 | 📋 待实现 |
| `eb-edu-optimize-ctr-guided` | 主图优化 + 数据分析 | 📋 待实现 |
| `eb-edu-customer-service-guided` | 客服沟通 + 问题解决 | 📋 待实现 |
| `eb-edu-inventory-management-guided` | 库存管理 + 预测能力 | 📋 待实现 |

---

## 四、引导型 Skill 标准模板

### 4.1 标准流程

```
┌─────────────────────────────────────────────────────────────────┐
│  引导型 Skill 标准流程（所有实训任务统一）                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  阶段 1: 情境导入 (2 分钟)                                       │
│  - 创设真实业务场景                                             │
│  - 明确任务目标                                                 │
│                                                                 │
│  阶段 2: LLM 引导 - 分析/思考 (5-10 分钟)                        │
│  - 学生分析/思考                                                │
│  - 🤖 LLM 评估（个性化反馈）                                    │
│  - LLM 生成追问（引导深度思考）                                 │
│  - 学生补充/修改                                                │
│                                                                 │
│  阶段 3: LLM 引导 - 决策 (5-10 分钟)                             │
│  - 学生制定方案                                                 │
│  - 说明决策依据                                                 │
│  - 🤖 LLM 评估（指出遗漏因素）                                  │
│  - 学生完善方案                                                 │
│                                                                 │
│  阶段 4: 决策确认 (1 分钟)                                       │
│  - 完整方案展示                                                 │
│  - 学生确认是否执行                                             │
│                                                                 │
│  阶段 5: 调用基础 Skill 执行 (1 分钟)                            │
│  - 学生决策 → 调用基础 Skill → 真正执行                         │
│  - 显示执行结果                                                 │
│                                                                 │
│  阶段 6: 复盘总结 (5 分钟)                                       │
│  - 🤖 LLM 综合点评                                              │
│  - 能力收获                                                     │
│  - 改进建议                                                     │
│  - 行业最佳实践对比                                             │
│                                                                 │
│  总耗时：20-30 分钟                                             │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### 4.2 LLM 提示词模板

```python
LLM_PROMPTS = {
    "analysis": """
你是一位{domain}专家，正在指导学生进行{task}分析。

背景信息:
{context}

学生分析:
{student_analysis}

请评估:
1. 学生是否准确理解了问题？
2. 学生分析了哪些关键因素？
3. 学生遗漏了什么重要点？

要求:
- 先肯定学生的正确分析
- 指出遗漏的关键点（不要直接给答案）
- 提出 1-2 个追问，引导学生深入思考
- 语气鼓励性
""",

    "decision": """
你是一位{domain}专家，正在指导学生制定{task}方案。

背景信息:
{context}

学生方案:
{student_plan}
决策依据:
{student_reasoning}

请评估:
1. 方案是否合理？
2. 决策依据是否充分？
3. 学生考虑了哪些因素，遗漏了哪些？

要求:
- 先肯定合理部分
- 指出遗漏的考虑因素
- 提出 1 个追问，引导学生完善方案
- 不要直接告诉"正确答案"
""",

    "review": """
你是一位{domain}专家，正在给学生实训做最终点评。

学生完整方案:
{student_plan}

决策过程记录:
{decision_reasoning}

执行结果:
{execution_result}

请给出最终点评:
1. 综合评分（0-100）
2. 方案亮点（2-3 点）
3. 改进建议（1-2 点）
4. 行业最佳实践对比

要求:
- 评分要有依据
- 建议要具体可执行
- 语气鼓励性
"""
}
```

### 4.3 调用基础 Skill

```python
def call_base_skill(skill_name, **kwargs):
    """
    调用基础 Skill 执行
    
    参数:
    - skill_name: 基础 Skill 名称
    - kwargs: 参数
    """
    cmd = f'stigmergy skill call {skill_name}'
    
    for key, value in kwargs.items():
        cmd += f' --{key} "{value}"'
    
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
    
    if result.returncode == 0:
        return True, result.stdout
    else:
        return False, result.stderr
```

---

## 五、实施计划

### 5.1 第一阶段：核心实训（已完成）

- [x] `eb-edu-create-product-guided` - 商品上架
- [x] `eb-edu-product-listing-ai-training` - 商品上架实训
- [x] `eb-edu-competitor-analysis-training` - 竞品分析

### 5.2 第二阶段：订单与客服（待实施）

- [ ] `eb-edu-create-order-guided` - 订单处理
- [ ] `eb-edu-customer-service-guided` - 客服沟通
- [ ] `eb-edu-handle-complaint-guided` - 投诉处理

### 5.3 第三阶段：营销与推广（待实施）

- [ ] `eb-edu-design-marketing-guided` - 营销策划
- [ ] `eb-edu-optimize-ctr-guided` - 主图优化
- [ ] `eb-edu-seo-optimization-guided` - SEO 优化

### 5.4 第四阶段：数据与运营（待实施）

- [ ] `eb-edu-analyze-data-guided` - 数据分析
- [ ] `eb-edu-inventory-management-guided` - 库存管理
- [ ] `eb-edu-forecast-sales-guided` - 销售预测

### 5.5 第五阶段：批量操作（待实施）

- [ ] `eb-edu-batch-products-guided` - 批量上架
- [ ] `eb-edu-batch-orders-guided` - 批量订单处理
- [ ] `eb-edu-export-analysis-guided` - 导出分析

---

## 六、权限控制

### 6.1 学生权限

```json
{
  "role": "STUDENT",
  "allowed_skills": [
    "eb-edu-create-product-guided",
    "eb-edu-create-order-guided",
    "eb-edu-analyze-competitors-guided",
    "... (所有引导型 Skills)"
  ],
  "denied_skills": [
    "eb-edu-medusa-create-product",
    "eb-edu-medusa-create-order",
    "... (所有基础 Skills)"
  ]
}
```

### 6.2 教师权限

```json
{
  "role": "TEACHER",
  "allowed_skills": [
    "eb-edu-create-product-guided",
    "eb-edu-medusa-create-product",  // 教师可以使用基础 Skills（用于演示）
    "... (全部 Skills)"
  ]
}
```

### 6.3 实现方式

**方案 1: Stigmergy 权限控制**
```json
// skill.json
{
  "permissions": {
    "roles": ["STUDENT", "TEACHER"],
    "visibility": "public"  // 或 "internal"（基础 Skills）
  }
}
```

**方案 2: Skill 目录隔离**
```
~/.stigmergy/skills/eb-edu/
├── student/       # 学生可见（引导型）
├── teacher/       # 教师可见
└── internal/      # 内部调用（基础型，隐藏）
```

---

## 七、总结

### 7.1 核心变革

| 维度 | 之前 | 重构后 |
|------|------|-------|
| **架构** | 混合 | 双层（引导型 + 基础型） |
| **学生访问** | 全部 Skills | 仅引导型 Skills |
| **实训任务** | 部分引导 | 全部引导 |
| **基础 Skills** | 公开 | 内部调用（隐藏） |
| **LLM 引导** | 部分 | 全部实训任务 |

### 7.2 预期效果

| 效果 | 说明 |
|------|------|
| **能力培养** | 所有实训都培养专业思维 |
| **避免捷径** | 学生无法直接操作基础 Skills |
| **个性化学习** | LLM 根据学生水平调整引导 |
| **真正决策** | 学生决策后调用基础 Skill 执行 |

### 7.3 实施优先级

1. **P0**: 核心实训（商品上架、订单处理）- ✅ 已完成
2. **P1**: 数据分析、竞品分析 - 📋 待实施
3. **P2**: 营销策划、客服沟通 - 📋 待实施
4. **P3**: 批量操作、库存管理 - 📋 待实施

---

**反思者**: Soul Agent  
**反思时间**: 2026-03-30  
**状态**: 架构设计完成，开始实施  
**下次反思**: 完成 P1 优先级后
