# 跨境电商运营技能 - 使用示例

## 示例1: 亚马逊产品上架

```python
# 亚马逊产品上架API
import boto3

def create_amazon_listing(product_data):
    """创建亚马逊产品 listing"""
    
    product = {
        "sku": "SKU-2026-001",
        "product_type": "TOYS_AND_GAMES",
        "item_attributes": {
            "brand": "BrandName",
            "item_name": "Wireless Gaming Mouse RGB",
            "item_description": "High-precision gaming mouse with RGB lighting",
            "bullet_point1": "16000 DPI optical sensor",
            "bullet_point2": "7 programmable buttons",
            "bullet_point3": "RGB chroma lighting",
            "bullet_point4": "Ergonomic design",
            "bullet_point5": "1 year warranty",
            "country_of_origin": "China",
            "item_dimensions": {
                "height": "4.5",
                "length": "5.2",
                "width": "2.8",
                "unit": "inches"
            }
        },
        "conditions": {
            "condition_type": "New"
        }
    }
    
    # 使用SP-API创建产品
    client = boto3.client('sellingpartnerapi')
    response = client.create_listings(
        marketplaceId='ATVPDKIKX0DER',
        product=product
    )
    
    return response
```

## 示例2: 跨境物流配置

```python
# 跨境物流方案配置
物流方案 = {
    "小包专线": {
        "服务商": ["燕文", "4PX", "递四方"],
        "时效": "7-15天",
        "适合": "轻小件、低价值商品",
        "计费": "按克计费",
        "示例": {
            "渠道": "燕文航空专线-美国",
            "重量": "500g",
            "运费": "25元",
            "时效": "8-12天"
        }
    },
    
    "国际快递": {
        "服务商": ["DHL", "FedEx", "UPS"],
        "时效": "3-7天",
        "适合": "高价值、急需商品",
        "计费": "按KG计费",
        "示例": {
            "渠道": "DHL国际优先",
            "重量": "1kg",
            "运费": "120元",
            "时效": "3-5天"
        }
    },
    
    "海外仓": {
        "服务商": ["亚马逊FBA", "万邑通", "4PX"],
        "时效": "本地派送1-3天",
        "适合": "大件、高周转商品",
        "计费": "仓储费+派送费",
        "示例": {
            "仓库": "美西亚马逊仓库",
            "仓储费": "$2.5/立方英尺/月",
            "派送费": "$3.5/件"
        }
    }
}
```

## 示例3: 跨境支付配置

```python
# 跨境支付网关配置
支付配置 = {
    "PayPal": {
        "适用": "全球",
        "手续费": "2.9% + $0.30",
        "币种": "多币种",
        "结算": "T+3",
        "代码示例": """
            paypal_config = {
                "client_id": "xxx",
                "client_secret": "xxx",
                "mode": "live"  # sandbox/live
            }
        """
    },
    
    "PingPong": {
        "适用": "跨境电商平台",
        "手续费": "1%",
        "币种": "多币种",
        "结算": "T+1",
        "优势": "合规结汇、阳光申报"
    },
    
    "万里汇": {
        "适用": "阿里系平台",
        "手续费": "0.3%",
        "币种": "多币种",
        "结算": "T+0",
        "优势": "汇率优、到账快"
    }
}
```

## 示例4: 多站点管理

```python
# 跨境电商多站点管理
多站点策略 = {
    "北美站": {
        "平台": ["亚马逊", "eBay", "Walmart"],
        "热销类目": ["3C", "家居", "服饰"],
        "物流方案": "海外仓+自发货",
        "法规要求": ["FCC", "CPC", "FDA视品类"]
    },
    
    "欧洲站": {
        "平台": ["亚马逊", "eBay", "CD"],
        "热销类目": ["汽配", "家居", "服装"],
        "物流方案": "VAT合规+海外仓",
        "法规要求": ["CE", "GDPR", "VAT注册"]
    },
    
    "日本站": {
        "平台": ["亚马逊", "乐天", "PayPay"],
        "热销类目": ["美妆", "3C", "食品"],
        "物流方案": "JCT合规+本地化",
        "法规要求": ["PSE", "JCT", "食品卫生法"]
    }
}
```

## 示例5: 跨境合规检查

```python
# 跨境合规检查清单
合规检查表 = {
    "产品合规": [
        {"检查项": "产品认证", "示例": "CE/FCC/UL"},
        {"检查项": "标签合规", "示例": "CE标志、产地标签"},
        {"检查项": "知识产权", "示例": "商标注册、专利授权"},
        {"检查项": "禁限运品", "示例": "电池、液体检查"}
    ],
    
    "税务合规": [
        {"检查项": "VAT注册", "欧盟: IOSS/OSS"},
        {"检查项": "销售税", "美国: Nexus州注册"},
        {"检查项": "关税", "HS Code正确归类"},
        {"检查项": "申报价值", "如实申报、避免低申报"}
    ],
    
    "知识产权": [
        {"检查项": "商标侵权", "避免使用他人商标"},
        {"检查项": "专利侵权", "核实产品专利"},
        {"检查项": "图片侵权", "使用原创/授权图片"},
        {"检查项": "描述侵权", "避免抄襲他人文案"}
    ]
}
```
