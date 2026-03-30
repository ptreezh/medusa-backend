# Medusa数据运营技能 - 使用示例

## 示例1: 销售数据分析

```python
# 销售数据分析仪表板
class SalesAnalytics:
    """销售数据分析"""
    
    def get_sales_overview(self, date_range):
        """获取销售概览"""
        query = f"""
            SELECT 
                COUNT(*) as total_orders,
                SUM(total) as revenue,
                AVG(total) as avg_order_value,
                COUNT(DISTINCT customer_id) as unique_customers
            FROM orders
            WHERE created_at BETWEEN '{date_range['start']}' AND '{date_range['end']}'
        """
        
        result = self.db.execute(query)
        
        return {
            'total_orders': result['total_orders'],
            'revenue': result['revenue'],
            'avg_order_value': result['avg_order_value'],
            'unique_customers': result['unique_customers'],
            'conversion_rate': self._calculate_conversion(date_range)
        }
    
    def analyze_product_performance(self, limit=10):
        """产品绩效分析"""
        query = """
            SELECT 
                p.name,
                p.sku,
                COUNT(oi.id) as times_ordered,
                SUM(oi.quantity) as total_quantity,
                SUM(oi.unit_price * oi.quantity) as revenue
            FROM products p
            JOIN order_items oi ON p.id = oi.product_id
            GROUP BY p.id
            ORDER BY revenue DESC
            LIMIT ?
        """
        
        products = self.db.execute(query, (limit,))
        
        # 计算排名变化
        for product in products:
            product['rank_change'] = self._get_rank_change(
                product['sku'], 
                product['revenue']
            )
        
        return products
    
    def calculate_growth_metrics(self):
        """计算增长指标"""
        this_month = self._get_monthly_sales('this')
        last_month = self._get_monthly_sales('last')
        
        metrics = {
            'revenue_growth': (
                (this_month['revenue'] - last_month['revenue']) / 
                last_month['revenue'] * 100
            ),
            'order_growth': (
                (this_month['orders'] - last_month['orders']) / 
                last_month['orders'] * 100
            ),
            'customer_growth': (
                (this_month['customers'] - last_month['customers']) / 
                last_month['customers'] * 100
            ),
            'avg_order_growth': (
                (this_month['avg_order'] - last_month['avg_order']) / 
                last_month['avg_order'] * 100
            )
        }
        
        return metrics
```

## 示例2: 客户分群分析

```python
# 客户分群分析
class CustomerSegmentation:
    """客户分群"""
    
    def segment_by_rfm(self):
        """RFM分群"""
        # RFM模型
        rfm_data = self.db.execute("""
            SELECT 
                customer_id,
                MAX(created_at) as recent_date,
                COUNT(*) as frequency,
                SUM(total) as monetary
            FROM orders
            GROUP BY customer_id
        """)
        
        # 计算RFM分数
        segments = []
        for customer in rfm_data:
            r = self._calculate_recency_score(customer['recent_date'])
            f = self._calculate_frequency_score(customer['frequency'])
            m = self._calculate_monetary_score(customer['monetary'])
            
            segment = self._map_to_segment(r, f, m)
            segments.append({
                'customer_id': customer['customer_id'],
                'rfm_score': f"{r}{f}{m}",
                'segment': segment,
                'monetary': customer['monetary']
            })
        
        return segments
    
    def segment_by_lifecycle(self):
        """客户生命周期分群"""
        lifecycle_segments = {
            'new': '新客户 (首次购买30天内)',
            'potential': '潜力客户 (购买1-3次)',
            'active': '活跃客户 (最近90天有购买)',
            'at_risk': '风险客户 (180天未购买)',
            'churned': '流失客户 (360天未购买)'
        }
        
        segments = self.db.execute("""
            SELECT 
                customer_id,
                MIN(created_at) as first_order,
                MAX(created_at) as last_order,
                COUNT(*) as order_count,
                SUM(total) as lifetime_value
            FROM orders
            GROUP BY customer_id
        """)
        
        for customer in segments:
            days_since_last = (datetime.now() - customer['last_order']).days
            customer['lifecycle'] = self._classify_lifecycle(
                days_since_last,
                customer['order_count']
            )
        
        return segments
    
    def calculate_customer_value(self, customer_id):
        """计算客户价值"""
        orders = self._get_customer_orders(customer_id)
        
        return {
            'lifetime_value': sum(o['total'] for o in orders),
            'avg_order_value': sum(o['total'] for o in orders) / len(orders),
            'order_count': len(orders),
            'first_purchase': orders[0]['created_at'],
            'last_purchase': orders[-1]['created_at'],
            'predicted_value': self._predict_future_value(orders)
        }
```

## 示例3: 库存分析

```python
# 库存分析系统
class InventoryAnalytics:
    """库存分析"""
    
    def get_inventory_status(self):
        """库存状态"""
        query = """
            SELECT 
                p.sku,
                p.name,
                p.stock,
                p.reorder_point,
                p.max_stock,
                p.cost_price,
                p.sell_price,
                CASE 
                    WHEN p.stock <= 0 THEN 'out_of_stock'
                    WHEN p.stock <= p.reorder_point THEN 'low_stock'
                    WHEN p.stock >= p.max_stock * 0.9 THEN 'overstock'
                    ELSE 'normal'
                END as status
            FROM products p
        """
        
        return self.db.execute(query)
    
    def calculate_turnover(self):
        """库存周转率"""
        products = self.db.execute("""
            SELECT 
                p.sku,
                p.name,
                p.stock,
                p.cost_price,
                COALESCE(SUM(oi.quantity), 0) as sold_qty
            FROM products p
            LEFT JOIN order_items oi ON p.id = oi.product_id
            WHERE oi.created_at >= DATE_SUB(NOW(), INTERVAL 30 DAY)
            GROUP BY p.id
        """)
        
        for product in products:
            if product['stock'] > 0:
                product['turnover_rate'] = (
                    product['sold_qty'] / product['stock']
                )
                product['days_of_stock'] = (
                    product['stock'] / (product['sold_qty'] / 30)
                    if product['sold_qty'] > 0 else 999
                )
        
        return products
    
    def predict_restock(self):
        """预测补货需求"""
        products = self.get_inventory_status()
        
        for product in products:
            # 预测未来30天需求
            demand = self._predict_demand(product['sku'], days=30)
            
            # 计算建议补货量
            recommended = max(
                0,
                demand + product['reorder_point'] - product['stock']
            )
            
            product['predicted_demand_30d'] = demand
            product['recommended_restock'] = recommended
            product['urgency'] = self._calculate_urgency(
                product['stock'],
                product['reorder_point'],
                demand
            )
        
        return products
```

## 示例4: 营销效果分析

```python
# 营销效果分析
class MarketingAnalytics:
    """营销效果分析"""
    
    def analyze_campaign(self, campaign_id):
        """分析营销活动"""
        campaign = self._get_campaign(campaign_id)
        
        # 获取触达用户
        reached = self._get_reached_users(campaign_id)
        
        # 获取转化用户
        converted = self._get_converted_users(campaign_id)
        
        # 计算ROI
        revenue = sum(u['order_total'] for u in converted)
        cost = campaign['budget']
        
        analysis = {
            'campaign_name': campaign['name'],
            'reach': len(reached),
            'conversion': len(converted),
            'conversion_rate': len(converted) / len(reached) if reached else 0,
            'revenue': revenue,
            'cost': cost,
            'roi': (revenue - cost) / cost if cost > 0 else 0,
            'cpc': cost / len(reached) if reached else 0,
            'cpa': cost / len(converted) if converted else 0
        }
        
        return analysis
    
    def analyze_channel_performance(self):
        """渠道效果分析"""
        channels = self.db.execute("""
            SELECT 
                source,
                COUNT(DISTINCT customer_id) as visitors,
                COUNT(*) as orders,
                SUM(total) as revenue
            FROM orders
            WHERE created_at >= DATE_SUB(NOW(), INTERVAL 30 DAY)
            GROUP BY source
        """)
        
        for channel in channels:
            channel['conversion_rate'] = (
                channel['orders'] / channel['visitors']
            )
            channel['avg_order_value'] = (
                channel['revenue'] / channel['orders']
            )
        
        return sorted(channels, key=lambda x: x['revenue'], reverse=True)
```
