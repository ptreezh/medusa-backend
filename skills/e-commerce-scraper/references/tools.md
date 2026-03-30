# 电商爬虫参考资料

## 工具推荐

### 请求工具
- **requests**: Python最流行的HTTP库
- **httpx**: 异步HTTP客户端
- **aiohttp**: 异步HTTP框架
- **playwright**: 浏览器自动化

### 解析工具
- **BeautifulSoup**: HTML解析
- **lxml**: 高效XML/HTML解析
- **parsel**: Scrapy内置解析器
- **pyquery**: jQuery风格解析

### 反反爬工具
- **fake-useragent**: 随机User-Agent
- **tenacity**: 重试机制
- **ProxyPool**: 代理池管理
- **ddddocr**: 通用验证码识别

## 常见平台API

### 淘宝/天猫
```
商品列表: https://s.taobao.com/search
商品详情: https://item.taobao.com/item.htm
店铺搜索: https://shop.taobao.com/search
```

### 京东
```
商品搜索: https://search.jd.com/Search
商品详情: https://item.jd.com/{id}.html
店铺首页: https://shop.jd.com/{shop_id}
```

### 拼多多
```
商品搜索: https://mobile.yangkeduo.com/search.html
商品详情: https://yangkeduo.com/item.html
```

## 最佳实践

### 1. 请求策略
- 合理设置请求间隔,避免频率过高
- 使用Session保持连接
- 实现指数退避重试
- 记录失败请求便于排查

### 2. 数据验证
- 验证必填字段是否存在
- 检查数据格式是否符合预期
- 对比历史数据发现异常
- 建立数据质量评分机制

### 3. 异常处理
- 网络超时处理
- 验证码拦截处理
- 账号异常处理
- 数据解析异常处理

## 合规声明

**重要提示**: 
- 请遵守相关法律法规和网站robots.txt协议
- 仅将爬虫技术用于合法目的
- 尊重网站数据权益,合理使用
- 不得用于商业牟利或不正当竞争
