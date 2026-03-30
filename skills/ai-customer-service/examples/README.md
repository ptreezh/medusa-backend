# AI客户服务技能示例

本目录包含AI客户服务技能的完整示例代码和使用说明，适用于电商AI实训平台的教学和开发。

## 示例文件说明

### 1. basic_usage.py - 基础使用示例
**文件路径**: `examples/basic_usage.py`

**功能概述**:
- AI客户服务核心类的完整实现
- 意图识别、情感分析、知识检索、回复生成等核心功能
- 对话历史管理和质量评估功能
- 完整的演示代码和测试用例

**核心类**:
- `CustomerServiceAI`: AI客户服务主类
  - `process_query()`: 处理用户查询的完整流程
  - `analyze_intent()`: 分析用户意图
  - `analyze_sentiment()`: 分析用户情感
  - `retrieve_knowledge()`: 检索相关知识
  - `generate_response()`: 生成回复内容
  - `get_conversation_history()`: 获取对话历史
  - `evaluate_conversation()`: 评估对话质量

**使用方法**:
```python
# 导入并初始化
from basic_usage import CustomerServiceAI
ai_service = CustomerServiceAI()

# 处理用户查询
result = ai_service.process_query(
    query="我买的衣服尺寸不合适，可以换货吗？",
    context={"user_id": "user_123", "order_id": "order_456"}
)

# 查看结果
print(f"AI回复：{result['answer']}")
print(f"意图：{result['intent']['primary_intent']}")
print(f"情感：{result['sentiment']['sentiment']}")
```

**运行演示**:
```bash
cd F:\aa\stigmergy-eb-edu\skills\ai-customer-service\examples
python basic_usage.py
```

### 2. 知识库结构
示例中包含的预定义知识库：

| 知识库ID | 标题 | 内容概要 | 适用场景 |
|---------|------|----------|----------|
| return_policy | 退换货政策 | 7天无理由退换货、质量问题处理 | 退货、换货、售后咨询 |
| shipping_policy | 配送政策 | 配送时间、快递公司、运费政策 | 物流查询、配送时间咨询 |
| payment_methods | 支付方式 | 支持支付宝、微信、信用卡等 | 支付问题、付款方式咨询 |

### 3. 意图识别关键词
系统预定义的意图分类和关键词：

| 意图类型 | 关键词 | 示例查询 |
|----------|--------|----------|
| return | 退货、换货、退换、退款、售后 | "我想退货"、"商品可以换吗" |
| shipping | 物流、配送、快递、发货、送达 | "物流怎么这么慢"、"什么时候发货" |
| payment | 支付、付款、钱、费用、价格 | "支持哪些支付方式"、"怎么付款" |
| product | 商品、产品、东西、货、规格 | "这个商品有货吗"、"尺寸是多少" |
| order | 订单、下单、购买、交易、记录 | "我的订单状态"、"查看购买记录" |

### 4. 情感分析能力
系统支持的情感分类：

| 情感类型 | 关键词 | 处理策略 |
|----------|--------|----------|
| positive | 好、不错、满意、喜欢、感谢 | 积极回应，感谢认可 |
| negative | 差、不好、不满意、生气、投诉 | 道歉安抚，优先处理 |
| neutral | 咨询、问、了解、知道、请问 | 标准回复，提供信息 |

## 教学使用指南

### 教学模块设计

#### 模块1：AI客户服务基础（1周）
**学习目标**:
- 理解AI客户服务的基本概念
- 掌握意图识别和情感分析原理
- 了解知识库的设计和构建

**实践任务**:
1. 运行basic_usage.py示例代码
2. 修改测试查询，观察不同意图的识别结果
3. 扩展知识库，增加新的政策内容

#### 模块2：核心算法实现（2周）
**学习目标**:
- 实现基于规则的意图识别
- 实现简单的情感分析算法
- 掌握回复生成策略

**实践任务**:
1. 优化意图识别算法，提高准确率
2. 改进情感分析，增加更多情感类别
3. 设计更智能的回复生成模板

#### 模块3：系统集成与优化（2周）
**学习目标**:
- 集成真实NLP模型（如BERT）
- 实现对话历史管理
- 设计质量评估指标

**实践任务**:
1. 集成预训练语言模型进行意图识别
2. 实现Redis缓存优化对话历史
3. 设计完整的质量评估指标体系

### 评估标准

#### 技术评估（60%）
- **意图识别准确率**（20%）：≥85%得满分
- **情感分析准确率**（20%）：≥80%得满分
- **回复相关性评分**（20%）：≥90%得满分

#### 功能评估（30%）
- **核心功能完整性**（10%）：所有基础功能实现
- **代码质量**（10%）：符合规范，注释完整
- **文档完整性**（10%）：API文档、使用说明齐全

#### 创新评估（10%）
- **算法优化**（5%）：提出并实现改进方案
- **功能扩展**（5%）：增加新功能或优化用户体验

### 项目实训建议

#### 基础项目：电商客服问答系统
**项目要求**:
- 实现完整的AI客服问答系统
- 支持常见电商场景（退货、物流、支付等）
- 提供Web界面或API接口
- 包含基础的情感分析和意图识别

**技术栈建议**:
- 后端：Python + FastAPI
- 前端：Vue.js或React
- 数据库：SQLite或PostgreSQL
- NLP：Transformers库 + 预训练模型

#### 进阶项目：智能客服优化系统
**项目要求**:
- 集成多轮对话管理
- 实现个性化推荐
- 增加语音识别和合成
- 设计实时监控和预警系统

**技术栈建议**:
- 对话管理：Rasa或Dialogflow
- 语音处理：SpeechRecognition + pyttsx3
- 监控预警：Prometheus + Grafana
- 部署：Docker + Kubernetes

## 扩展与定制

### 1. 知识库扩展
```python
# 添加新的知识库条目
new_knowledge = {
    "warranty_policy": {
        "title": "保修政策",
        "content": "1. 电子产品保修1年\n2. 家电产品保修3年\n3. 保修期内免费维修\n4. 需提供购买凭证",
        "tags": ["保修", "维修", "售后", "政策"]
    }
}

# 在初始化时加载
ai_service.knowledge_base.update(new_knowledge)
```

### 2. 意图识别优化
```python
# 添加新的意图分类
new_intent_keywords = {
    "warranty": ["保修", "维修", "坏了", "故障", "修"],
    "promotion": ["优惠", "促销", "活动", "打折", "券"]
}

# 集成到分析函数中
def analyze_intent_enhanced(self, query: str) -> Dict:
    # 原有逻辑...
    # 添加新意图的识别
    for intent, keywords in new_intent_keywords.items():
        if any(keyword in query_lower for keyword in keywords):
            matched_intents.append(intent)
    # 返回结果...
```

### 3. 情感分析增强
```python
# 使用情感分析模型
from transformers import pipeline

class EnhancedSentimentAnalyzer:
    def __init__(self):
        self.sentiment_pipeline = pipeline("sentiment-analysis")
    
    def analyze(self, text: str) -> Dict:
        result = self.sentiment_pipeline(text)[0]
        return {
            "sentiment": result["label"],
            "confidence": result["score"],
            "model": "transformers-sentiment"
        }
```

## 故障排除

### 常见问题

#### 问题1：意图识别不准确
**可能原因**:
- 关键词覆盖不全
- 查询语句复杂度过高
- 上下文信息不足

**解决方案**:
1. 扩展关键词库，增加同义词和变体
2. 使用NLP模型替代关键词匹配
3. 增加上下文理解能力

#### 问题2：情感分析偏差
**可能原因**:
- 情感词典覆盖不全
- 语境理解不足
- 文化差异影响

**解决方案**:
1. 使用预训练的情感分析模型
2. 增加语境分析模块
3. 针对特定领域调整模型

#### 问题3：回复生成不自然
**可能原因**:
- 回复模板过于死板
- 缺乏个性化元素
- 语气调整不当

**解决方案**:
1. 使用模板+变量方式生成回复
2. 根据用户历史行为个性化回复
3. 基于情感分析调整回复语气

### 性能优化建议

#### 响应时间优化
1. **缓存策略**: 对常见查询结果进行缓存
2. **异步处理**: 使用异步IO处理多个查询
3. **模型优化**: 使用轻量级模型或模型蒸馏

#### 准确率优化
1. **数据增强**: 收集更多训练数据
2. **模型融合**: 结合多个模型的预测结果
3. **反馈学习**: 根据用户反馈调整模型

#### 可扩展性优化
1. **微服务架构**: 将不同功能拆分为独立服务
2. **负载均衡**: 支持多实例部署
3. **监控告警**: 实时监控系统性能

## 版本更新记录

### v1.0.0 (2026-03-01)
- 初始版本发布
- 基础意图识别和情感分析
- 预定义知识库和回复模板
- 完整的示例代码和文档

### 后续计划
- v1.1.0: 集成真实NLP模型
- v1.2.0: 增加多轮对话支持
- v1.3.0: 支持语音输入输出
- v1.4.0: 增加实时监控和预警

---

**维护团队**: 电商AI实训平台开发团队  
**技术支持**: 通过GitHub Issues提交问题  
**文档更新**: 定期更新示例和文档  
**技能状态**: ✅ 可用，持续优化中