# 电商数据采集技能 - 使用示例

## 示例1: 竞品价格监控

```python
# 竞品价格监控系统
class CompetitorPriceMonitor:
    """竞品价格监控"""
    
    def __init__(self, competitors):
        self.competitors = competitors  # 竞品URL列表
    
    def collect_prices(self):
        """采集竞品价格"""
        results = []
        
        for site in self.competitors:
            try:
                response = requests.get(site['url'], timeout=10)
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # 提取价格
                price_elem = soup.select_one(site['price_selector'])
                price = self._parse_price(price_elem.text)
                
                results.append({
                    'competitor': site['name'],
                    'product': site.get('product', 'N/A'),
                    'price': price,
                    'currency': site.get('currency', 'CNY'),
                    'timestamp': datetime.now()
                })
            except Exception as e:
                logger.error(f"采集失败 {site['name']}: {e}")
        
        return results
    
    def _parse_price(self, price_str):
        """解析价格字符串"""
        import re
        match = re.search(r'[\d,]+\.?\d*', price_str.replace(',', ''))
        return float(match.group()) if match else 0.0

# 使用示例
monitor = CompetitorPriceMonitor([
    {'name': '京东', 'url': 'https://item.jd.com/100086924064.html', 
     'price_selector': '.price', 'currency': 'CNY'},
    {'name': '天猫', 'url': 'https://detail.tmall.com/item.htm?id=567890123',
     'price_selector': '.tm-price', 'currency': 'CNY'},
])
prices = monitor.collect_prices()
```

## 示例2: 电商平台数据采集

```python
# 淘宝/天猫数据采集
class TaobaoScraper:
    """淘宝/天猫数据采集器"""
    
    def __init__(self):
        self.session = requests.Session()
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def search_products(self, keyword, page=1):
        """搜索商品"""
        url = f"https://s.taobao.com/search?q={keyword}&imgfile=&js=1&stats_click=search_radio_all%3A1&initiative_id=staobaoz_{datetime.now().strftime('%Y%m%d')}&ie=utf8&page={page}"
        
        response = self.session.get(url, headers=self.headers)
        data = json.loads(response.text.split('(')[1].split(')')[0])
        
        products = []
        for item in data.get('items', []):
            products.append({
                'title': item.get('title', ''),
                'price': item.get('price', ''),
                'sales': item.get('sale', 0),
                'shop': item.get('shop', ''),
                'location': item.get('location', '')
            })
        
        return products
    
    def get_product_detail(self, product_id):
        """获取商品详情"""
        url = f"https://item.taobao.com/item.htm?id={product_id}"
        
        response = self.session.get(url, headers=self.headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        return {
            'title': soup.select_one('#btitle').text if soup.select_one('#btitle') else '',
            'price': soup.select_one('.tb-rmb-num').text if soup.select_one('.tb-rmb-num') else '',
            'stock': soup.select_one('.stock').text if soup.select_one('.stock') else ''
        }
```

## 示例3: 亚马逊数据分析

```python
# 亚马逊产品数据分析
class AmazonDataAnalyzer:
    """亚马逊产品数据分析"""
    
    def analyze_market(self, asin_list):
        """分析市场数据"""
        results = []
        
        for asin in asin_list:
            # 获取产品信息
            product = self._get_product_info(asin)
            
            # 获取排名数据
            ranking = self._get_bestseller_ranking(asin)
            
            # 获取评论数据
            reviews = self._get_reviews(asin)
            
            results.append({
                'asin': asin,
                'title': product.get('title'),
                'price': product.get('price'),
                'rating': reviews.get('rating'),
                'review_count': reviews.get('count'),
                'bestseller_rank': ranking,
                'analysis': self._generate_analysis(product, ranking, reviews)
            })
        
        return results
    
    def _generate_analysis(self, product, ranking, reviews):
        """生成分析建议"""
        score = 0
        
        # 价格竞争力
        if product.get('price', 0) < 30:
            score += 20
        
        # 评分
        if reviews.get('rating', 0) >= 4.5:
            score += 30
        
        # 评价数量 (市场饱和度)
        if reviews.get('count', 0) < 100:
            score += 30
        elif reviews.get('count', 0) < 500:
            score += 15
        
        # 排名
        if ranking and ranking < 10000:
            score += 20
        
        return {
            'score': score,
            'recommendation': '强烈推荐' if score >= 80 else '可以尝试' if score >= 50 else '竞争激烈'
        }
```

## 示例4: 数据导出与报表

```python
# 数据导出功能
class DataExporter:
    """数据导出器"""
    
    EXPORTERS = {
        'csv': self._export_csv,
        'excel': self._export_excel,
        'json': self._export_json,
        'pdf': self._export_pdf
    }
    
    def export(self, data, format='csv', filename='export'):
        """导出数据"""
        exporter = self.EXPORTERS.get(format)
        if not exporter:
            raise ValueError(f"不支持的格式: {format}")
        
        return exporter(data, filename)
    
    def _export_csv(self, data, filename):
        """导出CSV"""
        df = pd.DataFrame(data)
        filepath = f"{filename}.csv"
        df.to_csv(filepath, index=False, encoding='utf-8-sig')
        return filepath
    
    def _export_excel(self, data, filename):
        """导出Excel"""
        df = pd.DataFrame(data)
        filepath = f"{filename}.xlsx"
        df.to_excel(filepath, index=False, engine='openpyxl')
        return filepath
```
