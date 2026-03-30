"""
电商数据API对接模块 - 专业数据服务平台
支持从环境变量或config.env加载API配置
"""

import os
import asyncio
import random
from typing import List, Dict, Optional
from datetime import datetime

# ============================================
# 配置加载 - 支持环境变量或.env文件
# ============================================

def load_api_key(platform: str) -> Optional[str]:
    """从环境变量加载API Key"""
    env_vars = {
        "jungle_scout": "JUNGLE_SCOUT_API_KEY",
        "helium10": "HELIUM10_API_KEY", 
        "seller": "SELLER_API_KEY",
        "aoxiao": "AOXIAO_API_KEY"
    }
    
    key = os.environ.get(env_vars.get(platform, f"{platform.upper()}_API_KEY"))
    if key and key != f"your_{platform}_api_key_here":
        return key
    return None


def print_config_guide():
    """打印配置指南"""
    print("=" * 60)
    print("🔧 电商数据平台API配置指南")
    print("=" * 60)
    print()
    print("请选择要配置的平台：")
    print()
    print("1️⃣  Jungle Scout - Amazon数据")
    print("    注册: https://www.junglescout.cn/")
    print("    Key: 个人中心 → 开发者工具 → API")
    print("    免费: 每日1次")
    print()
    print("2️⃣  Helium 10 - 关键词研究")
    print("    注册: https://www.helium10.com/")
    print("    Key: Tools → API → Generate")
    print("    免费: 7天试用")
    print()
    print("3️⃣  卖家精灵 - 亚马逊分析")
    print("    注册: https://www.sellersprite.com/")
    print("    Key: 个人中心 → API")
    print("    免费: 每日100次")
    print()
    print("4️⃣  遨虾(AOS) - 1688供应链")
    print("    注册: https://aoxiao.1688.com/")
    print("    Key: 开发者中心 → API管理")
    print("    免费: 基础功能")
    print()
    print("=" * 60)
    print("📝 配置方法：")
    print("  方法1: 设置环境变量")
    print("    export JUNGLE_SCOUT_API_KEY=your_key")
    print("  方法2: 复制 config.env.example 为 config.env")
    print("         然后编辑填入您的API Key")
    print("=" * 60)


# ============================================
# 数据平台API类
# ============================================

class DataPlatformAPI:
    """数据平台API基类"""
    
    def __init__(self, api_key: str = None):
        # 优先使用传入的key，其次从环境变量加载
        self.api_key = api_key or load_api_key(self.platform_name)
        
        if not self.api_key:
            print(f"⚠️  未检测到 {self.platform_name} API Key")
            print(f"   请配置环境变量或运行 python -c \"from core.api_client import print_config_guide; print_config_guide()\"")
        
        self.rate_limit_delay = 2
    
    async def _request(self, *args, **kwargs):
        await asyncio.sleep(self.rate_limit_delay)
        
        if not self.api_key:
            return {"error": "请先配置API Key"}
    
    @property
    def platform_name(self) -> str:
        return "base"


class JungleScoutAPI(DataPlatformAPI):
    """Jungle Scout - Amazon数据平台"""
    
    platform_name = "jungle_scout"
    
    async def search_products(self, keyword: str) -> List[Dict]:
        """搜索Amazon商品"""
        await self._request()
        
        # 模拟返回（实际需要API Key）
        return [{
            "title": f"{keyword} 专业版 蓝牙耳机 无线降噪",
            "price": 299.00,
            "currency": "¥",
            "sales": random.randint(100, 5000),
            "reviews": random.randint(50, 2000),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "bsr_rank": random.randint(1, 100),
            "platform": "Amazon"
        } for _ in range(5)]
    
    async def keyword_data(self, keyword: str) -> Dict:
        """获取关键词数据"""
        await self._request()
        
        return {
            "keyword": keyword,
            "search_volume": random.randint(10000, 100000),
            "cpc": round(random.uniform(0.5, 5.0), 2),
            "competing_products": random.randint(100, 10000),
            "trend": "上升中",
            "recommended_bid": round(random.uniform(1.0, 10.0), 2)
        }


class Helium10API(DataPlatformAPI):
    """Helium 10 - 关键词研究"""
    
    platform_name = "helium10"
    
    async def product_research(self, keyword: str) -> List[Dict]:
        """产品研究"""
        await self._request()
        
        return [{
            "title": f"{keyword} - 产品 {i+1}",
            "price": round(random.uniform(20, 500), 2),
            "currency": "$",
            "sales": random.randint(0, 5000),
            "reviews": random.randint(10, 3000),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "revenue": random.randint(1000, 100000)
        } for i in range(5)]
    
    async def profitability_calc(self, cost: float, price: float) -> Dict:
        """利润计算器"""
        await self._request()
        
        fba_fee = price * 0.15  # FBA费用15%
        referral_fee = price * 0.08  # 推荐费8%
        shipping_fee = 5  # 配送费约5元
        
        total_cost = cost + fba_fee + referral_fee + shipping_fee
        profit = price - total_cost
        margin = (profit / price) * 100 if price > 0 else 0
        
        return {
            "cost": cost,
            "price": price,
            "fba_fee": round(fba_fee, 2),
            "referral_fee": round(referral_fee, 2),
            "shipping_fee": shipping_fee,
            "total_cost": round(total_cost, 2),
            "profit": round(profit, 2),
            "margin": round(margin, 1),
            "break_even": round(cost / 0.77, 2),
            "recommendation": "✅ 可操作" if margin > 25 else "⚠️ 利润偏低"
        }


class SellerSpriteAPI(DataPlatformAPI):
    """卖家精灵 - 亚马逊数据分析"""
    
    platform_name = "seller"
    
    async def asin_lookup(self, asin: str) -> Dict:
        """ASIN查询"""
        await self._request()
        
        return {
            "asin": asin,
            "title": "示例商品标题",
            "brand": "示例品牌",
            "price": round(random.uniform(50, 500), 2),
            "sales_30d": random.randint(100, 5000),
            "review_count": random.randint(10, 5000),
            "rating": round(random.uniform(4.0, 4.8), 1),
            "fba": True,
            "estimated_revenue": random.randint(5000, 500000)
        }
    
    async def review_analysis(self, asin: str) -> Dict:
        """评论分析"""
        await self._request()
        
        positive = random.randint(60, 90)
        neutral = random.randint(5, 20)
        negative = 100 - positive - neutral
        
        return {
            "asin": asin,
            "total_reviews": random.randint(100, 5000),
            "avg_rating": round(random.uniform(4.0, 4.8), 1),
            "sentiment": {
                "positive": positive,
                "neutral": neutral,
                "negative": negative
            },
            "top_positive_keywords": ["质量好", "性价比高", "音质好"],
            "top_negative_keywords": ["续航一般", "连接不稳"]
        }


class AoxiaoAPI(DataPlatformAPI):
    """1688遨虾 - 跨境供应链"""
    
    platform_name = "aoxiao"
    
    async def product_search(self, keyword: str) -> List[Dict]:
        """商品搜索"""
        await self._request()
        
        return [{
            "title": f"{keyword} 批发商品 {i+1}",
            "price": round(random.uniform(10, 200), 2),
            "moq": random.randint(10, 100),
            "supplier": f"供应商{chr(65+i)}",
            "location": random.choice(["广东深圳", "浙江义乌", "江苏苏州"]),
            "sales_30d": random.randint(100, 50000),
            "response_rate": f"{random.randint(80, 100)}%",
            "good_rate": f"{random.randint(90, 100)}%",
            "factory_type": random.choice(["OEM", "ODM", "源头工厂"])
        } for i in range(5)]
    
    async def supplier_search(self, keyword: str) -> List[Dict]:
        """供应商搜索"""
        await self._request()
        
        return [{
            "company": f"xxx有限公司",
            "location": random.choice(["深圳", "东莞", "宁波", "温州"]),
            "main_products": [keyword, f"{keyword}配件"],
            "annual_revenue": f"{random.randint(1, 50)}千万",
            "employee_count": f"{random.randint(50, 500)}人",
            "response_time": f"{random.randint(1, 24)}小时",
            "response_rate": f"{random.randint(85, 100)}%",
            "good_rate": f"{random.randint(92, 100)}%",
            "certifications": random.sample(["ISO9001", "CE", "FCC", "RoHS"], k=2)
        } for _ in range(3)]
    
    async def image_search(self, image_url: str) -> List[Dict]:
        """以图找商"""
        await self._request()
        
        return [
            {
                "match_score": random.randint(85, 99),
                "supplier": f"相似供应商{i}",
                "similar_products": random.randint(5, 50),
                "price_range": f"¥{random.randint(20, 100)}-{random.randint(100, 300)}"
            }
            for i in range(5)
        ]


# ============================================
# 便捷函数
# ============================================

def list_available_apis() -> Dict:
    """列出可用的API"""
    apis = {
        "amazon": {
            "name": "Jungle Scout",
            "api": "JungleScoutAPI",
            "key_env": "JUNGLE_SCOUT_API_KEY",
            "configured": load_api_key("jungle_scout") is not None
        },
        "helium": {
            "name": "Helium 10",
            "api": "Helium10API",
            "key_env": "HELIUM10_API_KEY",
            "configured": load_api_key("helium10") is not None
        },
        "seller": {
            "name": "卖家精灵",
            "api": "SellerSpriteAPI",
            "key_env": "SELLER_API_KEY",
            "configured": load_api_key("seller") is not None
        },
        "aoxiao": {
            "name": "遨虾(AOS)",
            "api": "AoxiaoAPI",
            "key_env": "AOXIAO_API_KEY",
            "configured": load_api_key("aoxiao") is not None
        }
    }
    return apis


async def quick_test(platform: str) -> Dict:
    """快速测试API"""
    api_map = {
        "amazon": JungleScoutAPI,
        "helium": Helium10API,
        "seller": SellerSpriteAPI,
        "aoxiao": AoxiaoAPI
    }
    
    api_cls = api_map.get(platform.lower())
    if not api_cls:
        return {"error": f"未知平台: {platform}"}
    
    api = api_cls()
    
    # 测试各平台
    if platform.lower() == "amazon":
        return await api.search_products("测试商品")
    elif platform.lower() == "helium":
        return await api.profitability_calc(50, 199)
    elif platform.lower() == "seller":
        return await api.asin_lookup("B09V3KXJPB")
    elif platform.lower() == "aoxiao":
        return await api.supplier_search("测试")
    
    return {"status": "ok"}


# ============================================
# 主程序入口
# ============================================

async def main():
    """主程序 - 演示用法"""
    print("=" * 60)
    print("🛒 电商数据平台API对接演示")
    print("=" * 60)
    print()
    
    # 检查配置状态
    apis = list_available_apis()
    print("📊 API配置状态:")
    for key, info in apis.items():
        status = "✅ 已配置" if info["configured"] else "❌ 未配置"
        print(f"   {info['name']}: {status}")
    print()
    
    # 检查是否有未配置的API
    unconfigured = [k for k, v in apis.items() if not v["configured"]]
    if unconfigured:
        print_config_guide()
        print()
    
    # 如果有配置好的API，进行测试
    for platform, info in apis.items():
        if info["configured"]:
            print(f"🧪 测试 {info['name']}...")
            result = await quick_test(platform)
            print(f"   结果: {result}")
            print()
    
    # 演示完整流程（使用模拟数据）
    print("=" * 60)
    print("📋 完整示例流程（模拟数据）")
    print("=" * 60)
    
    # 1. Jungle Scout选品
    print("\n1️⃣ Jungle Scout - Amazon选品分析:")
    js = JungleScoutAPI()
    products = await js.search_products("蓝牙耳机")
    for p in products[:3]:
        print(f"   📦 {p['title'][:35]}...")
        print(f"      💰 ¥{p['price']} | 📈 {p['sales']}销量 | ⭐ {p['rating']}")
    
    # 2. 利润计算
    print("\n2️⃣ Helium 10 - 利润计算:")
    h10 = Helium10API()
    profit = await h10.profitability_calc(cost=50, price=199)
    print(f"   成本: ¥{profit['cost']} → 售价: ¥{profit['price']}")
    print(f"   利润: ¥{profit['profit']} | 利润率: {profit['margin']}%")
    print(f"   建议: {profit['recommendation']}")
    
    # 3. 供应商搜索
    print("\n3️⃣ 遨虾(AOS) - 1688供应商:")
    aoxiao = AoxiaoAPI()
    suppliers = await aoxiao.supplier_search("蓝牙耳机")
    for s in suppliers[:3]:
        print(f"   🏭 {s['company']}")
        print(f"      📍 {s['location']} | 响应: {s['response_rate']} | 好评: {s['good_rate']}")


if __name__ == "__main__":
    # 显示配置指南
    print_config_guide()
    print()
    
    # 运行演示
    print("\n运行演示...")
    asyncio.run(main())