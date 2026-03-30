# Medusa店铺运营技能 - 使用示例

## 示例1: 创建新产品

```bash
# 使用Medusa CLI创建新产品
medusa products new --title "无线蓝牙耳机" --description "高性能降噪耳机"

# 使用API创建
curl -X POST http://localhost:9000/admin/products \
  -H "Authorization: Bearer {token}" \
  -H "Content-Type: application/json" \
  -d '{"title": "无线蓝牙耳机", "description": "高性能降噪耳机"}'
```

## 示例2: 配置库存

```bash
# 为产品添加变体
medusa products variants add product_123 \
  --title "黑色/128GB" \
  --inventory_quantity 100

# 更新库存
curl -X POST http://localhost:9000/admin/products/variants/variant_123 \
  -H "Authorization: Bearer {token}" \
  -d '{"inventory_quantity": 50}'
```

## 示例3: 设置促销价格

```bash
# 创建促销活动
curl -X POST http://localhost:9000/admin/price-lists \
  -H "Authorization: Bearer {token}" \
  -d '{
    "name": "春季促销",
    "description": "2026春季特惠",
    "starts_at": "2026-03-01",
    "ends_at": "2026-03-31"
  }'
```

## 示例4: 查询订单

```bash
# 列出所有订单
curl http://localhost:9000/admin/orders \
  -H "Authorization: Bearer {token}"

# 查询特定订单
curl http://localhost:9000/admin/orders/order_123 \
  -H "Authorization: Bearer {token}"
```

## 示例5: 管理客户

```bash
# 创建客户
curl -X POST http://localhost:9000/admin/customers \
  -H "Authorization: Bearer {token}" \
  -d '{
    "email": "customer@example.com",
    "first_name": "张",
    "last_name": "三"
  }'

# 查看客户订单历史
curl http://localhost:9000/admin/customers/cust_123/orders \
  -H "Authorization: Bearer {token}"
```
