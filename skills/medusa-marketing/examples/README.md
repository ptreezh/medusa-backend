# Medusa营销技能 - 使用示例

## 示例1: 创建价格列表

```bash
# 创建新价格列表
curl -X POST http://localhost:9000/admin/price-lists \
  -H "Authorization: Bearer {token}" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "VIP客户专享",
    "description": "VIP客户专属折扣",
    "type": "sale",
    "starts_at": "2026-03-01T00:00:00Z"
  }'
```

## 示例2: 设置产品促销价格

```bash
# 为产品设置促销价格
curl -X POST http://localhost:9000/admin/price-lists/pricelist_123/prices \
  -H "Authorization: Bearer {token}" \
  -H "Content-Type: application/json" \
  -d '{
    "variant_id": "variant_123",
    "amount": 7999,
    "currency_code": "cny"
  }'
```

## 示例3: 配置广告投放

```bash
# 巨量引擎广告投放配置示例
{
  "platform": "巨量引擎",
  "campaign": {
    "name": "春季新品推广",
    "budget": 10000,
    "targeting": {
      "age": "25-45",
      "gender": "all",
      "interest": ["美妆", "时尚"]
    }
  },
  "creative": {
    "title": "新品上市 | 限时8折",
    "description": "点击了解更多"
  }
}
```

## 示例4: 发送营销邮件

```bash
# 使用Medusa发送营销邮件
curl -X POST http://localhost:9000/admin/price-lists \
  -H "Authorization: Bearer {token}" \
  -d '{
    "name": "Newsletter订阅",
    "description": "订阅用户促销活动"
  }'
```

## 示例5: SEO优化配置

```bash
# 产品页面SEO元数据
{
  "title": "无线蓝牙耳机 - 主动降噪 | 品牌官网",
  "description": "采用最新主动降噪技术，无线蓝牙耳机畅听音乐",
  "keywords": ["蓝牙耳机", "降噪耳机", "无线耳机"],
  "og_image": "/images/product-og.jpg"
}
```
