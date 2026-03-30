# 电商选品工具自动化 Skill

## Skill 信息

- **名称**: e-commerce-product-scraper
- **版本**: 1.0
- **类型**: 自动化工具类
- **功能**: 基于Playwright实现电商平台数据自动化采集与分析
- **目标用户**: 电商运营人员、选品分析师

---

## 核心能力

### 1. 平台支持

| 平台 | 功能 | 难度 |
|------|------|------|
| Amazon | 销量、排名、价格、评论、BSR | ⭐⭐ |
| 1688 | 批发价、供应商、销量 | ⭐⭐⭐ |
| 淘宝/天猫 | 销量、价格、SKU | ⭐⭐ |
| 京东 | 价格、评论、店铺 | ⭐⭐ |
| eBay | 全球市场数据 | ⭐⭐ |
| Shopee | 东南亚市场数据 | ⭐⭐⭐ |

### 2. 核心功能

- **关键词搜索**: 自动获取搜索结果商品数据
- **BSR榜单采集**: 爬取热销榜单商品信息
- **竞品监控**: 定时监控指定商品价格销量变化
- **评论采集**: 获取商品评论进行情感分析
- **店铺分析**: 分析店铺销售数据

---

## 技术架构

### 依赖

```yaml
dependencies:
  playwright: ^1.40.0
  asyncio: 内置
  pandas: ^2.0.0
  beautifulsoup4: ^4.12.0
  aiohttp: ^3.9.0
```

### 核心代码结构

```python
# 基础浏览器配置
class EcommerceScraper:
    def __init__(self):
        self.browser = None
        self.context = None
    
    async def setup(self, headless=True):
        """初始化浏览器"""
        self.browser = await playwright.chromium.launch(
            headless=headless,
            args=['--disable-blink-features=AutomationControlled']
        )
        self.context = await self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        )
    
    async def close(self):
        """关闭浏览器"""
        await self.context.close()
        await self.browser.close()
```

### 反检测策略

```python
# 反检测配置
STEALTH_ARGS = [
    '--disable-blink-features=AutomationControlled',
    '--disable-dev-shm-usage',
    '--no-sandbox',
    '--disable-setuid-sandbox',
    '--disable-web-security',
    '--lang=zh-CN,zh',
]

# 随机延迟
async def random_delay(min_sec=1, max_sec=3):
    delay = random.uniform(min_sec, max_sec)
    await asyncio.sleep(delay)

# 随机鼠标移动
async def human_mouse_move(page):
    for _ in range(random.randint(3, 8)):
        x = random.randint(100, 800)
        y = random.randint(100, 600)
        await page.mouse.move(x, y)
        await asyncio.sleep(random.uniform(0.1, 0.3))
```

---

## 采集场景

### 场景1: Amazon热销榜单采集

```python
async def scrape_amazon_bestsellers(category_url: str) -> List[dict]:
    """采集Amazon热销榜单"""
    results = []
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, args=STEALTH_ARGS)
        context = await browser.new_context(
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        )
        page = await context.new_page()
        
        # 访问热销榜单
        await page.goto(category_url)
        await random_delay(2, 4)
        
        # 采集商品数据
        products = await page.query_selector_all('#zg-item-container .aok-relative')
        
        for product in products[:50]:  # 取前50个
            try:
                title = await product.query_selector_eval(
                    '.a-link-normal span', 'el => el.textContent'
                )
                price = await product.query_selector_eval(
                    '.a-price-whole', 'el => el.textContent'
                )
                rating = await product.query_selector_eval(
                    '.a-icon-alt', 'el => el.textContent'
                )
                bsr = await product.query_selector_eval(
                    '#zg-ordered-center a', 'el => el.textContent'
                )
                
                results.append({
                    'title': title.strip(),
                    'price': price.replace(',', ''),
                    'rating': rating.split()[0] if rating else 'N/A',
                    'bsr_rank': bsr.strip() if bsr else 'N/A'
                })
            except Exception as e:
                continue
            
            await random_delay(0.5, 1.5)
        
        await browser.close()
    
    return results
```

### 场景2: 1688商品采集

```python
async def scrape_1688_products(keyword: str, max_pages: int = 5) -> List[dict]:
    """采集1688商品数据"""
    results = []
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()
        
        for page_num in range(1, max_pages + 1):
            url = f"https://s.1688.com/youyuan/index/?tab=searchSearch&Keywords={keyword}&pageSize=30&beginPage={page_num}"
            await page.goto(url)
            await random_delay(3, 5)
            
            # 等待商品加载
            await page.wait_for_selector('.seb-img-switcher-content')
            
            products = await page.query_selector_all('.seb-img-switcher-content')
            
            for product in products:
                try:
                    title = await product.query_selector_eval('.title-text', 'el => el.textContent')
                    price = await product.query_selector_eval('.price-text', 'el => el.textContent')
                    sales = await product.query_selector_eval('.sale-info', 'el => el.textContent')
                    company = await product.query_selector_eval('.company-name', 'el => el.textContent')
                    
                    results.append({
                        'title': title.strip(),
                        'price': price.strip(),
                        'monthly_sales': sales.strip(),
                        'supplier': company.strip()
                    })
                except:
                    continue
                
                await random_delay(0.3, 0.8)
        
        await browser.close()
    
    return results
```

---

## 实训任务设计

### 任务1: Amazon竞品分析

```
目标: 采集指定品类Top50商品数据，分析定价策略

步骤:
1. 配置Scraper初始化参数
2. 访问Amazon热销榜单页面
3. 采集商品标题、价格、排名、评分
4. 使用Pandas进行数据分析
5. 生成可视化报告

输出:
- Excel数据表
- 价格分布图
- 定价建议报告
```

### 任务2: 1688供应商筛选

```
目标: 根据关键词找到优质供应商

步骤:
1. 搜索目标商品关键词
2. 采集供应商信息（销量、复购率、响应率）
3. 筛选优质供应商名单
4. 生成供应商对比表

输出:
- 供应商数据库
- 推荐供应商清单
```

### 任务3: 多平台价格监控

```
目标: 监控同一商品在不同平台的价格

步骤:
1. 确定目标商品SKU
2. 配置多平台监控任务
3. 定时采集价格数据
4. 生成价格趋势图

输出:
- 价格监控数据表
- 价格趋势图
- 最佳采购平台建议
```

---

## 注意事项

### 法律合规

- ⚠️ 遵守网站robots.txt规则
- ⚠️ 控制采集频率，避免对目标网站造成压力
- ⚠️ 仅用于学习目的，不得用于商业盈利
- ⚠️ 注意数据隐私保护

### 技术限制

- 反爬机制: 某些平台有强反爬，需要代理IP
- 验证码: 可能需要手动处理
- 登录限制: 某些数据需要登录后才能查看

---

## 扩展方向

1. **代理池集成**: 使用代理IP轮换避免封禁
2. **分布式采集**: 多节点协同提高效率
3. **AI分析**: 结合GPT进行评论情感分析
4. **定时任务**: 自动化的周期性数据采集
5. **数据存储**: 对接数据库持久化存储
