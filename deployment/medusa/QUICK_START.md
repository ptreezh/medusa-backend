# Medusa电商实训环境 - 快速部署指南

## 一、环境要求

| 组件 | 最低配置 | 推荐配置 |
|------|---------|---------|
| 操作系统 | Windows 10 / macOS / Linux | Windows 11 |
| Docker | Docker Desktop 4.0+ | 最新稳定版 |
| 内存 | 8GB RAM | 16GB RAM |
| 磁盘 | 20GB可用空间 | 50GB SSD |
| 网络 | 10Mbps带宽 | 50Mbps带宽 |

## 二、快速启动

### 2.1 Windows环境

```powershell
# 1. 进入部署目录
cd F:\aa\stigmergy-eb-edu\deployment\medusa

# 2. 复制环境配置
copy .env.example .env

# 3. 启动所有服务
docker-compose up -d

# 4. 查看服务状态
docker-compose ps
```

### 2.2 macOS/Linux环境

```bash
# 1. 进入部署目录
cd /path/to/stigmergy-eb-edu/deployment/medusa

# 2. 复制环境配置
cp .env.example .env

# 3. 启动所有服务
docker-compose up -d

# 4. 查看服务状态
docker-compose ps
```

## 三、服务访问

| 服务 | 地址 | 用户名 | 密码 |
|------|------|-------|------|
| 管理后台 | http://localhost:7000 | admin@medusa.local | medusa123 |
| 演示店铺 | http://localhost:8000 | - | - |
| 数据库管理 | http://localhost:5050 | admin@medusa.local | admin123 |
| 邮件测试 | http://localhost:8025 | - | - |

## 四、实训任务初始化

### 4.1 创建示例商品

启动后，在管理后台执行以下操作:

1. 登录管理后台 (http://localhost:7000)
2. 进入 Products → Products
3. 点击 "Create Product" 创建示例商品
4. 设置商品名称、价格、库存

### 4.2 创建促销活动的示例

1. 进入 Products → Promotions
2. 点击 "Create Promotion"
3. 配置折扣规则:
   - 促销名称: "实训折扣"
   - 折扣类型: percentage
   - 折扣值: 10
   - 适用条件: 无限制

### 4.3 创建示例订单

1. 进入 Orders → Orders
2. 点击 "Create Order"
3. 选择商品和客户
4. 完成订单创建

## 五、常用命令

```bash
# 查看日志
docker-compose logs -f medusa-server

# 重启服务
docker-compose restart medusa-server

# 停止服务
docker-compose down

# 重新构建
docker-compose build --no-cache

# 查看资源使用
docker stats
```

## 六、故障排除

### 6.1 数据库连接失败

```bash
# 检查数据库是否启动
docker-compose ps postgres

# 查看数据库日志
docker-compose logs postgres
```

### 6.2 端口冲突

如果端口被占用，修改 docker-compose.yml 中的端口映射:

```yaml
ports:
  - "9001:9000"  # 改为9001
  - "7001:7000"  # 改为7001
```

### 6.3 内存不足

```yaml
# 在 docker-compose.yml 中限制内存
services:
  medusa-server:
    deploy:
      resources:
        limits:
          memory: 2G
```

## 七、实训场景配置

### 7.1 店铺运营实训

- 商品上架流程练习
- 订单处理练习
- 客户服务响应练习
- 促销活动配置练习

### 7.2 数据运营实训

- 销售数据分析
- 流量分析
- 转化率分析
- 客户分析

### 7.3 跨境电商实训

- 多语言商品配置
- 多货币定价
- 国际物流设置

## 八、数据备份与恢复

```bash
# 备份数据
docker-compose exec postgres pg_dump -U medusa medusa > backup_$(date +%Y%m%d).sql

# 恢复数据
docker-compose exec -T postgres psql -U medusa medusa < backup_20240101.sql
```

## 九、清理环境

```bash
# 停止并删除数据卷(会删除所有数据)
docker-compose down -v

# 完全清理
docker system prune -a
```

---

*本文档由LLM驱动进化系统自动生成*
