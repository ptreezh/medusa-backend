-- Medusa电商实训平台 - 初始化种子数据
-- 用途: 创建示例商品、分类、促销等实训数据
-- 使用: docker-compose up 后自动执行

-- 创建示例区域
INSERT INTO regions (id, name, currency_code, tax_rate, metadata)
VALUES 
  ('train-region-cn', '中国区', 'CNY', 0.13, '{"description": "电商实训专用区域"}'),
  ('train-region-us', '美国区', 'USD', 0.08, '{"description": "跨境电商实训区域"}'),
  ('train-region-eu', '欧洲区', 'EUR', 0.20, '{"description": "跨境电商实训区域"}')
ON CONFLICT (id) DO NOTHING;

-- 创建示例货币
INSERT INTO currencies (code, symbol, symbol_native, name)
VALUES 
  ('CNY', '¥', '¥', '人民币'),
  ('USD', '$', '$', '美元'),
  ('EUR', '€', '€', '欧元')
ON CONFLICT (code) DO NOTHING;

-- 创建示例销售通道
INSERT INTO sales_channels (id, name, description, is_disabled, metadata)
VALUES 
  ('train-online', '线上商城', '电商实训线上店铺', false, '{}'),
  ('train-offline', '线下门店', '实训线下体验店', false, '{}')
ON CONFLICT (id) DO NOTHING;

-- 创建示例用户角色
INSERT INTO user_roles (id, name, metadata)
VALUES 
  ('train-admin', '实训管理员', '{"permissions": ["all"]}'),
  ('train-operator', '实训运营', '{"permissions": ["products", "orders", "customers"]}'),
  ('train-analyst', '实训分析师', '{"permissions": ["analytics", "reports"]}')
ON CONFLICT (id) DO NOTHING;

-- 输出初始化完成
SELECT 'Medusa实训数据初始化完成' AS status;
