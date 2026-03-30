"""
AI客户服务技能 - 基础使用示例
电商AI实训平台 - AI客户服务技能示例代码
"""

import json
from typing import Dict, List, Optional, Any
from datetime import datetime
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CustomerServiceAI:
    """AI客户服务核心类"""
    
    def __init__(self, model_name: str = "bert-base-chinese"):
        """
        初始化AI客户服务
        
        Args:
            model_name: 使用的预训练模型名称
        """
        self.model_name = model_name
        self.knowledge_base = self._load_knowledge_base()
        self.conversation_history = {}
        
        logger.info(f"初始化AI客户服务，使用模型：{model_name}")
    
    def _load_knowledge_base(self) -> Dict:
        """加载知识库"""
        return {
            "return_policy": {
                "title": "退换货政策",
                "content": "1. 商品签收后7天内可无理由退换货\n2. 商品质量问题30天内可退换货\n3. 退换货需保持商品完好、配件齐全\n4. 退货运费由商家承担（质量问题）",
                "tags": ["退货", "换货", "售后", "政策"]
            },
            "shipping_policy": {
                "title": "配送政策",
                "content": "1. 全国包邮（偏远地区除外）\n2. 一般地区2-3天送达\n3. 支持快递公司：顺丰、中通、圆通\n4. 可预约配送时间",
                "tags": ["物流", "配送", "快递", "时间"]
            },
            "payment_methods": {
                "title": "支付方式",
                "content": "1. 支持支付宝、微信支付\n2. 支持信用卡、花呗分期\n3. 支持货到付款（部分地区）\n4. 企业用户支持对公转账",
                "tags": ["支付", "付款", "方式", "分期"]
            }
        }
    
    def analyze_intent(self, query: str) -> Dict:
        """
        分析用户意图
        
        Args:
            query: 用户查询
            
        Returns:
            意图分析结果
        """
        # 简单的关键词匹配（实际应用中应使用NLP模型）
        intent_keywords = {
            "return": ["退货", "换货", "退换", "退款", "售后"],
            "shipping": ["物流", "配送", "快递", "发货", "送达"],
            "payment": ["支付", "付款", "钱", "费用", "价格"],
            "product": ["商品", "产品", "东西", "货", "规格"],
            "order": ["订单", "下单", "购买", "交易", "记录"]
        }
        
        query_lower = query.lower()
        matched_intents = []
        
        for intent, keywords in intent_keywords.items():
            if any(keyword in query_lower for keyword in keywords):
                matched_intents.append(intent)
        
        # 如果没有匹配到意图，使用默认意图
        if not matched_intents:
            matched_intents = ["general_inquiry"]
        
        return {
            "query": query,
            "primary_intent": matched_intents[0],
            "all_intents": matched_intents,
            "confidence": 0.85 if matched_intents else 0.5,
            "timestamp": datetime.now().isoformat()
        }
    
    def analyze_sentiment(self, query: str) -> Dict:
        """
        分析用户情感
        
        Args:
            query: 用户查询
            
        Returns:
            情感分析结果
        """
        # 简单的情感关键词匹配（实际应用中应使用情感分析模型）
        positive_words = ["好", "不错", "满意", "喜欢", "感谢", "谢谢"]
        negative_words = ["差", "不好", "不满意", "生气", "投诉", "垃圾"]
        neutral_words = ["咨询", "问", "了解", "知道", "请问"]
        
        query_lower = query.lower()
        
        # 统计关键词出现次数
        positive_count = sum(1 for word in positive_words if word in query_lower)
        negative_count = sum(1 for word in negative_words if word in query_lower)
        neutral_count = sum(1 for word in neutral_words if word in query_lower)
        
        total = positive_count + negative_count + neutral_count
        
        if total == 0:
            sentiment = "neutral"
            confidence = 0.5
        else:
            if negative_count > positive_count and negative_count > neutral_count:
                sentiment = "negative"
                confidence = negative_count / total
            elif positive_count > negative_count and positive_count > neutral_count:
                sentiment = "positive"
                confidence = positive_count / total
            else:
                sentiment = "neutral"
                confidence = neutral_count / total
        
        return {
            "sentiment": sentiment,
            "confidence": round(confidence, 2),
            "positive_count": positive_count,
            "negative_count": negative_count,
            "neutral_count": neutral_count
        }
    
    def retrieve_knowledge(self, intent: str) -> Optional[Dict]:
        """
        根据意图检索知识库
        
        Args:
            intent: 用户意图
            
        Returns:
            相关知识内容
        """
        intent_to_knowledge = {
            "return": "return_policy",
            "shipping": "shipping_policy",
            "payment": "payment_methods"
        }
        
        knowledge_key = intent_to_knowledge.get(intent)
        if knowledge_key and knowledge_key in self.knowledge_base:
            return self.knowledge_base[knowledge_key]
        
        return None
    
    def generate_response(self, intent: str, sentiment: str, knowledge: Optional[Dict]) -> str:
        """
        生成回复内容
        
        Args:
            intent: 用户意图
            sentiment: 用户情感
            knowledge: 相关知识内容
            
        Returns:
            生成的回复
        """
        # 根据情感调整回复语气
        if sentiment == "negative":
            tone = "非常抱歉给您带来不便，"
        elif sentiment == "positive":
            tone = "感谢您的认可，"
        else:
            tone = "您好，"
        
        # 根据意图生成回复
        if intent == "return" and knowledge:
            response = f"{tone}关于退换货的问题：\n{knowledge['content']}\n\n如果需要进一步帮助，请提供订单号。"
        elif intent == "shipping" and knowledge:
            response = f"{tone}关于配送的问题：\n{knowledge['content']}\n\n您可以在订单详情中查看物流信息。"
        elif intent == "payment" and knowledge:
            response = f"{tone}关于支付的问题：\n{knowledge['content']}\n\n支付过程中遇到问题可以联系客服。"
        else:
            response = f"{tone}我理解您的问题是关于{intent}的。请提供更多详细信息，我会尽力为您解答。"
        
        return response
    
    def process_query(self, query: str, context: Optional[Dict] = None) -> Dict:
        """
        处理用户查询的完整流程
        
        Args:
            query: 用户查询
            context: 上下文信息（用户ID、订单ID等）
            
        Returns:
            完整的处理结果
        """
        # 分析意图
        intent_result = self.analyze_intent(query)
        
        # 分析情感
        sentiment_result = self.analyze_sentiment(query)
        
        # 检索知识
        knowledge = self.retrieve_knowledge(intent_result["primary_intent"])
        
        # 生成回复
        response = self.generate_response(
            intent_result["primary_intent"],
            sentiment_result["sentiment"],
            knowledge
        )
        
        # 记录对话历史
        user_id = context.get("user_id", "anonymous") if context else "anonymous"
        if user_id not in self.conversation_history:
            self.conversation_history[user_id] = []
        
        conversation_entry = {
            "timestamp": datetime.now().isoformat(),
            "query": query,
            "intent": intent_result,
            "sentiment": sentiment_result,
            "response": response,
            "context": context
        }
        
        self.conversation_history[user_id].append(conversation_entry)
        
        # 构建返回结果
        result = {
            "success": True,
            "answer": response,
            "intent": intent_result,
            "sentiment": sentiment_result,
            "knowledge_used": knowledge["title"] if knowledge else None,
            "suggested_action": self._suggest_action(intent_result["primary_intent"], sentiment_result["sentiment"]),
            "conversation_id": f"conv_{user_id}_{len(self.conversation_history[user_id])}",
            "timestamp": datetime.now().isoformat()
        }
        
        logger.info(f"处理查询：'{query}' -> 意图：{intent_result['primary_intent']}, 情感：{sentiment_result['sentiment']}")
        
        return result
    
    def _suggest_action(self, intent: str, sentiment: str) -> str:
        """根据意图和情感建议后续操作"""
        actions = {
            "return": {
                "negative": "建议立即联系售后专员处理",
                "positive": "可引导用户填写退换货申请",
                "neutral": "提供退换货政策说明"
            },
            "shipping": {
                "negative": "建议查询物流异常并安抚用户",
                "positive": "确认物流信息并感谢反馈",
                "neutral": "提供物流查询方法"
            },
            "payment": {
                "negative": "建议联系支付客服处理",
                "positive": "确认支付成功并感谢",
                "neutral": "提供支付方式说明"
            }
        }
        
        default_action = "记录用户咨询并继续跟进"
        return actions.get(intent, {}).get(sentiment, default_action)
    
    def get_conversation_history(self, user_id: str, limit: int = 10) -> List[Dict]:
        """
        获取用户对话历史
        
        Args:
            user_id: 用户ID
            limit: 返回的历史记录数量
            
        Returns:
            对话历史记录
        """
        if user_id in self.conversation_history:
            return self.conversation_history[user_id][-limit:]
        return []
    
    def evaluate_conversation(self, conversation_id: str, feedback: Optional[Dict] = None) -> Dict:
        """
        评估对话质量
        
        Args:
            conversation_id: 对话ID
            feedback: 用户反馈
            
        Returns:
            评估结果
        """
        # 解析对话ID获取用户和对话索引
        parts = conversation_id.split("_")
        if len(parts) != 3:
            return {"success": False, "error": "无效的对话ID"}
        
        user_id = parts[1]
        conv_index = int(parts[2]) - 1
        
        if user_id not in self.conversation_history or conv_index < 0 or conv_index >= len(self.conversation_history[user_id]):
            return {"success": False, "error": "对话记录不存在"}
        
        conversation = self.conversation_history[user_id][conv_index]
        
        # 基础评估指标
        evaluation = {
            "conversation_id": conversation_id,
            "response_relevance": 0.85,  # 回复相关性
            "problem_solved": 0.75,      # 问题解决率
            "sentiment_handling": 0.80,  # 情感处理能力
            "response_time": 0.95,       # 响应时间得分
            "overall_score": 0.84,       # 综合得分
            "improvement_suggestions": [
                "可以增加更多个性化回复",
                "情感分析可以更细致",
                "建议增加多轮对话支持"
            ]
        }
        
        # 如果有用户反馈，更新评估
        if feedback:
            if "rating" in feedback:
                evaluation["user_rating"] = feedback["rating"]
            if "comments" in feedback:
                evaluation["user_comments"] = feedback["comments"]
        
        return evaluation


# 使用示例
def demo_basic_usage():
    """基础使用演示"""
    print("=== AI客户服务技能演示 ===\n")
    
    # 初始化AI客户服务
    ai_service = CustomerServiceAI()
    
    # 示例查询列表
    test_queries = [
        "我买的衣服尺寸不合适，可以换货吗？",
        "物流怎么这么慢，都三天了还没到",
        "支持哪些支付方式？",
        "商品质量有问题，我要投诉",
        "谢谢你们的服务，很满意"
    ]
    
    # 处理每个查询
    for i, query in enumerate(test_queries, 1):
        print(f"\n--- 查询 {i}: '{query}' ---")
        
        # 模拟上下文信息
        context = {
            "user_id": f"user_{i}",
            "order_id": f"order_{i*1000}",
            "product_id": f"product_{i*100}"
        }
        
        # 处理查询
        result = ai_service.process_query(query, context)
        
        # 显示结果
        print(f"AI回复：{result['answer']}")
        print(f"识别意图：{result['intent']['primary_intent']} (置信度：{result['intent']['confidence']})")
        print(f"情感分析：{result['sentiment']['sentiment']} (置信度：{result['sentiment']['confidence']})")
        print(f"建议操作：{result['suggested_action']}")
        print(f"对话ID：{result['conversation_id']}")
    
    print("\n=== 演示结束 ===")


def demo_advanced_features():
    """高级功能演示"""
    print("\n=== 高级功能演示 ===\n")
    
    # 初始化AI客户服务
    ai_service = CustomerServiceAI()
    
    # 模拟多轮对话
    user_id = "test_user_123"
    context = {"user_id": user_id, "order_id": "order_2026001"}
    
    print("模拟多轮对话：")
    
    # 第一轮
    query1 = "我想退货"
    result1 = ai_service.process_query(query1, context)
    print(f"用户：{query1}")
    print(f"AI：{result1['answer']}")
    
    # 第二轮
    query2 = "已经收到货7天了"
    result2 = ai_service.process_query(query2, context)
    print(f"用户：{query2}")
    print(f"AI：{result2['answer']}")
    
    # 第三轮
    query3 = "商品包装完好"
    result3 = ai_service.process_query(query3, context)
    print(f"用户：{query3}")
    print(f"AI：{result3['answer']}")
    
    # 获取对话历史
    print(f"\n获取用户'{user_id}'的对话历史：")
    history = ai_service.get_conversation_history(user_id)
    for i, conv in enumerate(history, 1):
        print(f"{i}. [{conv['timestamp']}] {conv['query']} -> {conv['response'][:50]}...")
    
    # 评估对话质量
    if history:
        last_conv_id = history[-1]["conversation_id"]
        evaluation = ai_service.evaluate_conversation(last_conv_id)
        print(f"\n对话评估结果：")
        print(f"综合得分：{evaluation['overall_score']:.2%}")
        print(f"问题解决率：{evaluation['problem_solved']:.2%}")
        print(f"改进建议：{', '.join(evaluation['improvement_suggestions'])}")


if __name__ == "__main__":
    """主函数"""
    print("AI客户服务技能示例代码")
    print("=" * 50)
    
    # 运行基础演示
    demo_basic_usage()
    
    # 运行高级演示
    demo_advanced_features()
    
    print("\n" + "=" * 50)
    print("示例代码运行完成")
    print("这个示例展示了AI客户服务技能的核心功能：")
    print("1. 意图识别 - 理解用户咨询目的")
    print("2. 情感分析 - 识别用户情绪状态")
    print("3. 知识检索 - 从知识库获取相关信息")
    print("4. 回复生成 - 生成自然流畅的回复")
    print("5. 对话管理 - 维护对话历史和上下文")
    print("6. 质量评估 - 评估对话效果并提出改进建议")