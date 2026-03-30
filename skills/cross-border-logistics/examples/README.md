# 跨境物流技能 - 使用示例

## 示例1: 获取物流报价

```bash
# 基本报价查询
stigmergy use cross-border-logistics quote \
  --from=CN \
  --to=US \
  --weight=2.5 \
  --dimensions="30*20*10"

# 输出示例
{
  "quotes": [
    {
      "channel": "DHL",
      "price": 156.00,
      "currency": "USD",
      "transit_days": "3-5",
      "tracking": true
    },
    {
      "channel": "YunExpress",
      "price": 45.00,
      "currency": "USD",
      "transit_days": "8-12",
      "tracking": true
    },
    {
      "channel": "4PX",
      "price": 38.00,
      "currency": "USD",
      "transit_days": "10-15",
      "tracking": true
    }
  ],
  "recommended": "YunExpress",
  "reason": "性价比最高,适合普货"
}
```

## 示例2: 创建国际运单

```bash
# 创建DHL运单
stigmergy use cross-border-logistics create-shipment \
  --channel=dhl \
  --from=warehouse-shenzhen \
  --to=US-CA-90001 \
  --items='[{"sku":"SHIRT-001","name":"棉质衬衫","qty":2,"weight":0.5,"value":50}]' \
  --description="服装" \
  --incoterms=DDP

# 批量创建运单
# orders.csv格式
# order_id,sku,qty,weight,value,destination
# ORD001,SHIRT-001,2,0.5,50,US-CA-90001
# ORD002,PANTS-001,1,0.8,60,US-NY-10001

stigmergy use cross-border-logistics batch-shipment \
  --file=./orders.csv \
  --channel=auto \
  --warehouse=shenzhen
```

## 示例3: 清关申报

```bash
# HS编码查询
stigmergy use cross-border-logistics hs-code \
  --keyword=连衣裙

# 输出
{
  "hs_code": "6204.42",
  "description": "棉制女式连衣裙",
  "duty_rate_us": 16.6%,
  "duty_rate_eu": 12%,
  "requires_cert": false
}

# 关税计算
stigmergy use cross-border-logistics calculate-duty \
  --country=US \
  --hs_code=6204.42 \
  --value=150 \
  --currency=USD

# 输出
{
  "product_value": 150.00,
  "freight": 25.00,
  "insurance": 5.00,
  "duty": 29.88,
  "total": 209.88,
  "notes": "DDP方式,关税由卖家承担"
}
```

## 示例4: 物流追踪与异常处理

```bash
# 单号追踪
stigmergy use cross-border-logistics track \
  --tracking-number=YT1234567890

# 输出
{
  "tracking_number": "YT1234567890",
  "status": "清关中",
  "timeline": [
    {"time":"2026-02-25 10:00","location":"深圳","status":"已发货"},
    {"time":"2026-02-26 08:00","location":"香港","status":"到达目的港"},
    {"time":"2026-02-27 14:00","location":"洛杉矶","status":"清关中"}
  ],
  "eta": "2026-02-28"
}

# 异常处理
stigmergy use cross-border-logistics handle-exception \
  --tracking-number=YT1234567890 \
  --issue=customs-hold

# 处理建议
{
  "issue": "海关查验",
  "reason": "申报价值过低,需要补充发票",
  "actions": [
    "1. 准备商业发票",
    "2. 提供采购凭证",
    "3. 联系货代协助清关"
  ],
  "estimated_delay": "2-3天"
}
```

## 示例5: 海外仓管理

```bash
# 入库单创建
stigmergy use cross-border-logistics create-inbound \
  --warehouse=US-West \
  --items='[{"sku":"SHIRT-001","qty":100},{"sku":"PANTS-001","qty":50}]' \
  --from=CN-Shenzhen \
  --transport=sea

# 库存查询
stigmergy use cross-border-logistics check-inventory \
  --warehouse=US-West \
  --sku=SHIRT-001

# 输出
{
  "warehouse": "US-West",
  "sku": "SHIRT-001",
  "available": 85,
  "reserved": 10,
  "total": 95,
  "last_update": "2026-02-28 10:00"
}

# 尾程派送
stigmergy use cross-border-logistics create-outbound \
  --warehouse=US-West \
  --order_id=ORD-US-001 \
  --to="John Smith, 123 Main St, Los Angeles, CA 90001" \
  --carrier=USPS
```

## 示例6: 物流成本分析

```bash
# 月度物流报告
stigmergy use cross-border-logistics report \
  --type=cost-analysis \
  --period=2026-02

# 输出
{
  "period": "2026-02",
  "total_shipments": 523,
  "total_cost": 15680.00,
  "avg_cost_per_order": 29.98,
  "by_channel": [
    {"channel":"DHL","count":45,"cost":5850,"avg":130},
    {"channel":"YunExpress","count":380,"cost":8120,"avg":21.37},
    {"channel":"4PX","count":98,"cost":1710,"avg":17.45}
  ],
  "recommendations": [
    "建议增加YunExpress使用比例,可节省成本约15%",
    "美国西部订单建议使用US-West海外仓,可缩短时效2-3天"
  ]
}
```
