# AI智能营销技能 - 使用示例

## 示例1: AI文案生成 (ChatGPT)

```python
# 使用GPT生成产品文案
prompt = """
你是一位资深电商营销专家。请为以下产品生成3条不同风格的营销文案：

产品信息：
- 名称：智能手表Pro
- 特点：心率监测、睡眠分析、7天续航、防水50米
- 目标人群：25-40岁健身爱好者
- 价格：1299元

要求：
1. 第一条：突出健康科技感
2. 第二条：强调生活方式
3. 第三条：促单紧迫感
"""

response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "user", "content": prompt}]
)
```

## 示例2: AI图像生成 (Midjourney)

```bash
# Midjourney提示词生成电商主图

# 场景1：产品展示
/product-imaging: ultra-detailed smartwatch on marble pedestal, soft studio lighting, minimalist lifestyle context, 8k resolution, commercial photography --ar 4:5 --v 6

# 场景2：使用场景
/fitness tracker being worn during morning run, golden hour lighting, dynamic action shot, sweat-resistant technology visible, premium sports lifestyle --ar 9:16 --v 6
```

## 示例3: AI数据分析

```python
# 使用AI分析销售数据
import pandas as pd

data = pd.read_csv('sales_data.csv')

# AI分析查询
queries = [
    "分析上月销售额变化趋势",
    "找出转化率最低的产品类别",
    "预测下月流量走势",
    "识别高价值客户特征"
]

for query in queries:
    result = ai.analytics.query(data, query)
    print(f"问题: {query}")
    print(f"答案: {result['answer']}")
```

## 示例4: AI个性化推荐

```python
# 构建智能推荐系统
recommendation_config = {
    "algorithm": "hybrid",  # 协同过滤 + 内容推荐
    "user_features": ["浏览历史", "购买记录", "搜索词"],
    "item_features": ["类别", "价格", "标签"],
    "cold_start": "popularity_based",
    "refresh_interval": "1h"
}

recommender = AIC Recommender(config=recommendation_config)
recommendations = recommender.get_recommendations(user_id="user_123", n=10)
```

## 示例5: AI客服配置

```python
# 配置AI智能客服
from medusa_ai import CustomerService

客服配置 = {
    "model": "gpt-4",
    "知识库": "product_faq.md",
    "temperature": 0.7,
    "max_tokens": 500,
    "system_prompt": """你是一位专业、友好的电商客服。
    - 熟悉产品信息
    - 耐心解答问题
    - 适度推荐产品"""
}

客服 = CustomerService(客服配置)
response = 客服.chat("这款手表防水吗？")
```

## 示例6: AI自动化营销

```python
# 设置AI驱动的自动化营销工作流
from medusa_ai import Automation

自动化流程 = {
    "trigger": "用户注册",
    "actions": [
        {"action": "send_welcome_email"},
        {"action": "add_tag", "tag": "新用户"},
        {"action": "wait", "duration": "1天"},
        {"action": "ai_generate", "content": "首单推荐"},
        {"action": "send_coupon", "discount": "10%"}
    ]
}

automation = Automation(自动化流程)
automation.activate()
```
