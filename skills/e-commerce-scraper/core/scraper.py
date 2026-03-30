"""
电商选品数据采集器
基于Playwright实现主流电商平台数据自动化采集
"""

import asyncio
import random
import json
from typing import List, Dict, Optional
from datetime import datetime
from playwright.async_api import async_playwright, Page, Browser, BrowserContext

# 配置
STEALTH_ARGS = [
    '--disable-blink-features=AutomationControlled',
    '--disable-dev-shm-usage',
    '--no-sandbox',
    '--disable-setuid-sandbox',
    '--disable-web-security',
    '--lang=zh-CN,zh',
]

DEFAULT_USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'


class EcommerceScraper:
    """电商数据采集器基类"""
    
    def __init__(self, headless: bool = True, slow_mo: int = 500):
        self.headless = headless
        self.slow_mo = slow_mo
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None
    
    async def __aenter__(self):
        await self.setup()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.close()
    
    async def setup(self):
        """初始化浏览器"""
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(
            headless=self.headless,
            args=STEALTH_ARGS
        )
        self.context = await self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent=DEFAULT_USER_AGENT,
            locale='zh-CN'
        )
        self.page = await self.context.new_page()
        
        # 设置默认超时
        self.page.set_default_timeout(30000)
    
    async def close(self):
        """关闭浏览器"""
        if self.page:
            await self.page.close()
        if self.context:
            await self.context.close()
        if self.browser:
            await self.browser.close()
        if hasattr(self, 'playwright'):
            await self.playwright.stop()
    
    async def random_delay(self, min_sec: float = 1, max_sec: float = 3):
        """随机延迟，模拟人类行为"""
        delay = random.uniform(min_sec, max_sec)
        await asyncio.sleep(delay)
    
    async def human_scroll(self):
        """模拟人类滚动"""
        await self.page.evaluate("""
            async () => {
                const delay = ms => new Promise(res => setTimeout(res, ms));
                for (let i = 0; i < 5; i++) {
                    window.scrollBy(0, Math.random() * 500 + 200);
                    await delay(Math.random() * 1000 + 500);
                }
            }
        """)
    
    async def detect_captcha(self) -> bool:
        """检测是否遇到验证码"""
        # 常见的验证码特征
        captcha_indicators = [
            'captcha', '验证', 'robot', 'sorry', 'unusual'
        ]
        content = await self.page.content()
        return any(indicator in content.lower() for indicator in captcha_indicators)


class AmazonScraper(EcommerceScraper):
    """Amazon数据采集器"""
    
    async def scrape_bestsellers(
        self, 
        category: str = "home",
        max_products: int = 50
    ) -> List[Dict]:
        """采集Amazon热销榜单"""
        results = []
        
        # 热销榜URL模板
        base_url = f"https://www.amazon.cn/gp/bestsellers/{category}"
        
        await self.page.goto(base_url)
        await self.random_delay(2, 4)
        await self.human_scroll()
        
        # 等待商品加载
        try:
            await self.page.wait_for_selector('#zg-item-container', timeout=10000)
        except:
            print("等待商品容器超时")
            return results
        
        # 采集商品数据
        products = await self.page.query_selector_all('#zg-item-container .aok-relative')
        
        for idx, product in enumerate(products[:max_products]):
            try:
                item = await self._extract_product_info(product)
                if item:
                    item['rank'] = idx + 1
                    results.append(item)
            except Exception as e:
                print(f"提取商品 {idx+1} 失败: {e}")
            
            await self.random_delay(0.5, 1.5)
        
        return results
    
    async def _extract_product_info(self, product) -> Optional[Dict]:
        """提取单个商品信息"""
        try:
            # 标题
            title_el = await product.query_selector('.a-link-normal span')
            title = await title_el.text_content() if title_el else None
            
            # 价格
            price_el = await product.query_selector('.a-price-whole')
            price = await price_el.text_content() if price_el else None
            
            # 评分
            rating_el = await product.query_selector('.a-icon-alt')
            rating = await rating_el.text_content() if rating_el else None
            
            # 评价数
            reviews_el = await product.query_selector('.a-size-small .a-link-normal')
            reviews = await reviews_el.text_content() if reviews_el else None
            
            # BSR排名
            bsr_el = await product.query_selector('#zg-ordered-center a')
            bsr = await bsr_el.text_content() if bsr_el else None
            
            if not title:
                return None
            
            return {
                'title': title.strip(),
                'price': price.replace(',', '').strip() if price else None,
                'rating': rating.split()[0] if rating else None,
                'reviews': reviews.strip() if reviews else None,
                'bsr_rank': bsr.strip() if bsr else None,
                'scraped_at': datetime.now().isoformat()
            }
        except Exception as e:
            return None
    
    async def search_products(
        self, 
        keyword: str, 
        max_results: int = 20
    ) -> List[Dict]:
        """搜索商品"""
        results = []
        
        # 搜索URL
        search_url = f"https://www.amazon.cn/s?k={keyword}"
        await self.page.goto(search_url)
        await self.random_delay(2, 4)
        
        # 等待结果
        try:
            await self.page.wait_for_selector('.s-result-list', timeout=10000)
        except:
            return results
        
        # 采集搜索结果
        items = await self.page.query_selector_all('.s-result-item')
        
        for item in items[:max_results]:
            try:
                title_el = await item.query_selector('h2 span')
                title = await title_el.text_content() if title_el else None
                
                price_el = await item.query_selector('.a-price-whole')
                price = await price_el.text_content() if price_el else None
                
                if title:
                    results.append({
                        'title': title.strip(),
                        'price': price.strip() if price else None,
                        'scraped_at': datetime.now().isoformat()
                    })
            except:
                continue
            
            await self.random_delay(0.3, 0.8)
        
        return results


class Alibaba1688Scraper(EcommerceScraper):
    """1688数据采集器"""
    
    async def search_suppliers(
        self, 
        keyword: str, 
        max_pages: int = 3
    ) -> List[Dict]:
        """搜索1688供应商/商品"""
        results = []
        
        for page_num in range(1, max_pages + 1):
            url = f"https://s.1688.com/youyuan/index/?tab=searchSearch&Keywords={keyword}&pageSize=30&beginPage={page_num}"
            
            await self.page.goto(url)
            await self.random_delay(3, 5)
            
            # 等待商品加载
            try:
                await self.page.wait_for_selector('.seb-img-switcher-content', timeout=15000)
            except:
                continue
            
            # 采集商品
            products = await self.page.query_selector_all('.seb-img-switcher-content')
            
            for product in products:
                try:
                    item = await self._extract_1688_product(product)
                    if item:
                        results.append(item)
                except:
                    continue
                
                await self.random_delay(0.3, 0.8)
        
        return results
    
    async def _extract_1688_product(self, product) -> Optional[Dict]:
        """提取1688商品信息"""
        try:
            # 标题
            title_el = await product.query_selector('.title-text')
            title = await title_el.text_content() if title_el else None
            
            # 价格
            price_el = await product.query_selector('.price-text')
            price = await price_el.text_content() if price_el else None
            
            # 销量
            sales_el = await product.query_selector('.sale-info')
            sales = await sales_el.text_content() if sales_el else None
            
            # 供应商
            company_el = await product.query_selector('.company-name')
            company = await company_el.text_content() if company_el else None
            
            if not title:
                return None
            
            return {
                'title': title.strip(),
                'price': price.strip() if price else None,
                'monthly_sales': sales.strip() if sales else None,
                'supplier': company.strip() if company else None,
                'scraped_at': datetime.now().isoformat()
            }
        except:
            return None


class TaobaoScraper(EcommerceScraper):
    """淘宝/天猫数据采集器"""
    
    async def search(
        self, 
        keyword: str, 
        max_pages: int = 3,
        platform: str = "taobao"
    ) -> List[Dict]:
        """搜索淘宝/天猫商品"""
        results = []
        
        platform_map = {
            "taobao": "s.taobao.com",
            "tmall": "list.tmall.hk"
        }
        
        base_domain = platform_map.get(platform, "s.taobao.com")
        
        for page_num in range(1, max_pages + 1):
            url = f"https://{base_domain}/search?q={keyword}&imgfile=&js=1&stats_click=search_radio_all%3A1&initiative_id=staobaoz_{datetime.now().strftime('%Y%m%d')}&ie=utf8"
            
            await self.page.goto(url)
            await self.random_delay(2, 4)
            
            # 等待商品加载
            try:
                await self.page.wait_for_selector('.items-wrapper', timeout=10000)
            except:
                continue
            
            # 采集商品
            items = await self.page.query_selector_all('.item')
            
            for item in items:
                try:
                    title_el = await item.query_selector('.title')
                    title = await title_el.text_content() if title_el else None
                    
                    price_el = await item.query_selector('.price')
                    price = await price_el.text_content() if price_el else None
                    
                    if title:
                        results.append({
                            'title': title.strip(),
                            'price': price.strip() if price else None,
                            'platform': platform,
                            'scraped_at': datetime.now().isoformat()
                        })
                except:
                    continue
                
                await self.random_delay(0.2, 0.5)
        
        return results


# 使用示例
async def main():
    """使用示例"""
    async with AmazonScraper(headless=True) as scraper:
        # 采集热销榜单
        products = await scraper.scrape_bestsellers(
            category="kitchen",
            max_products=20
        )
        
        print(f"采集到 {len(products)} 个商品")
        for p in products[:5]:
            print(f"- {p.get('title', 'N/A')[:50]}... | ¥{p.get('price', 'N/A')}")


if __name__ == "__main__":
    asyncio.run(main())
