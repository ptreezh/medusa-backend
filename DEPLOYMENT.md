# 部署指南

## 概述

本文档提供stigmergy-eb-edu电商实训平台的详细部署指南，包括本地开发环境、生产环境、Docker容器化部署和Kubernetes集群部署。

## 环境要求

### 最低配置
- **CPU**：4核
- **内存**：8GB
- **存储**：50GB可用空间
- **操作系统**：Windows 10/11, Ubuntu 20.04+, CentOS 8+

### 软件要求
- **Node.js**：16.x 或 18.x
- **Python**：3.10+
- **PostgreSQL**：13+
- **Redis**：6+
- **Docker**：20.10+（容器化部署）
- **Kubernetes**：1.24+（集群部署）

## 本地开发环境部署

### 1. Windows环境部署

#### 1.1 安装必要软件

```powershell
# 安装Node.js（使用nvm-windows）
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
nvm install 18
nvm use 18

# 安装Python
winget install Python.Python.3.10

# 安装PostgreSQL
winget install PostgreSQL.PostgreSQL

# 安装Redis
winget install Redis.Redis

# 验证安装
node --version
python --version
psql --version
redis-cli --version
```

#### 1.2 项目初始化

```powershell
# 克隆项目
git clone https://github.com/stigmergy/stigmergy-eb-edu.git
cd stigmergy-eb-edu

# 安装Node.js依赖
npm install

# 安装Python依赖
pip install -r requirements.txt

# 安装CLI工具
npm install -g @medusajs/medusa-cli
```

#### 1.3 数据库配置

```powershell
# 创建数据库
createdb medusa_edu

# 配置环境变量
Copy-Item .env.example .env

# 编辑.env文件，设置以下配置：
# DATABASE_URL=postgres://postgres:password@localhost:5432/medusa_edu
# REDIS_URL=redis://localhost:6379
# JWT_SECRET=your-jwt-secret
# COOKIE_SECRET=your-cookie-secret
```

#### 1.4 启动服务

```powershell
# 启动Medusa后端
npm run start

# 启动管理后台（新终端）
npm run start:admin

# 启动前端（新终端）
npm run start:frontend

# 启动技能服务（新终端）
python scripts/start_skills.py
```

### 2. Linux环境部署

#### 2.1 Ubuntu/Debian

```bash
# 更新系统
sudo apt update && sudo apt upgrade -y

# 安装Node.js
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs

# 安装Python
sudo apt install -y python3 python3-pip python3-venv

# 安装PostgreSQL
sudo apt install -y postgresql postgresql-contrib

# 安装Redis
sudo apt install -y redis-server

# 安装依赖
sudo apt install -y build-essential libpq-dev
```

#### 2.2 CentOS/RHEL

```bash
# 安装Node.js
curl -fsSL https://rpm.nodesource.com/setup_18.x | sudo bash -
sudo yum install -y nodejs

# 安装Python
sudo yum install -y python3 python3-pip

# 安装PostgreSQL
sudo yum install -y postgresql-server postgresql-contrib
sudo postgresql-setup --initdb
sudo systemctl start postgresql
sudo systemctl enable postgresql

# 安装Redis
sudo yum install -y redis
sudo systemctl start redis
sudo systemctl enable redis
```

#### 2.3 项目初始化（Linux）

```bash
# 克隆项目
git clone https://github.com/stigmergy/stigmergy-eb-edu.git
cd stigmergy-eb-edu

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
npm install

# 配置数据库
sudo -u postgres createdb medusa_edu
sudo -u postgres psql -c "CREATE USER medusa_user WITH PASSWORD 'medusa_password';"
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE medusa_edu TO medusa_user;"

# 配置环境
cp .env.example .env
# 编辑.env文件配置数据库连接
```

## Docker容器化部署

### 1. Docker Compose部署（推荐）

#### 1.1 准备Docker环境

```bash
# 安装Docker和Docker Compose
# Ubuntu/Debian
sudo apt install -y docker.io docker-compose

# CentOS/RHEL
sudo yum install -y docker docker-compose
sudo systemctl start docker
sudo systemctl enable docker

# Windows
# 下载Docker Desktop: https://www.docker.com/products/docker-desktop/
```

#### 1.2 使用Docker Compose

```bash
# 进入部署目录
cd deployment/docker

# 启动所有服务
docker-compose up -d

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f medusa

# 停止服务
docker-compose down
```

#### 1.3 Docker Compose配置文件

```yaml
# deployment/docker/docker-compose.yml
version: '3.8'

services:
  postgres:
    image: postgres:15
    environment:
      POSTGRES_USER: medusa
      POSTGRES_PASSWORD: medusa_password
      POSTGRES_DB: medusa_edu
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U medusa"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  medusa:
    build:
      context: ../..
      dockerfile: deployment/docker/Dockerfile.medusa
    environment:
      DATABASE_URL: postgres://medusa:medusa_password@postgres:5432/medusa_edu
      REDIS_URL: redis://redis:6379
      NODE_ENV: production
    ports:
      - "9000:9000"
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
    volumes:
      - ./uploads:/app/uploads

  admin:
    build:
      context: ../..
      dockerfile: deployment/docker/Dockerfile.admin
    environment:
      MEDUSA_BACKEND_URL: http://medusa:9000
    ports:
      - "7000:7000"
    depends_on:
      - medusa

  frontend:
    build:
      context: ../..
      dockerfile: deployment/docker/Dockerfile.frontend
    environment:
      NEXT_PUBLIC_MEDUSA_BACKEND_URL: http://localhost:9000
    ports:
      - "3000:3000"
    depends_on:
      - medusa

  skills:
    build:
      context: ../..
      dockerfile: deployment/docker/Dockerfile.skills
    environment:
      MEDUSA_API_URL: http://medusa:9000
      REDIS_URL: redis://redis:6379
    ports:
      - "8000:8000"
    depends_on:
      - medusa
      - redis

volumes:
  postgres_data:
  redis_data:
```

### 2. 自定义Docker镜像

#### 2.1 Medusa后端Dockerfile

```dockerfile
# deployment/docker/Dockerfile.medusa
FROM node:18-alpine

WORKDIR /app

# 安装依赖
COPY package*.json ./
RUN npm ci --only=production

# 复制源代码
COPY . .

# 设置环境变量
ENV NODE_ENV=production
ENV PORT=9000

# 暴露端口
EXPOSE 9000

# 启动命令
CMD ["npm", "run", "start"]
```

#### 2.2 管理后台Dockerfile

```dockerfile
# deployment/docker/Dockerfile.admin
FROM node:18-alpine

WORKDIR /app

# 安装依赖
COPY admin/package*.json ./
RUN npm ci --only=production

# 复制源代码
COPY admin .

# 设置环境变量
ENV NODE_ENV=production
ENV PORT=7000

# 暴露端口
EXPOSE 7000

# 启动命令
CMD ["npm", "run", "start"]
```

#### 2.3 技能服务Dockerfile

```dockerfile
# deployment/docker/Dockerfile.skills
FROM python:3.10-slim

WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 安装Python依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制源代码
COPY . .

# 设置环境变量
ENV PYTHONUNBUFFERED=1
ENV PORT=8000

# 暴露端口
EXPOSE 8000

# 启动命令
CMD ["python", "scripts/start_skills.py"]
```

## Kubernetes集群部署

### 1. 前提条件

```bash
# 安装kubectl
# Windows
choco install kubernetes-cli

# Ubuntu/Debian
sudo apt install -y kubectl

# 配置kubectl（连接到Kubernetes集群）
kubectl config set-cluster my-cluster --server=https://kubernetes.example.com
kubectl config set-credentials my-user --token=your-token
kubectl config set-context my-context --cluster=my-cluster --user=my-user
kubectl config use-context my-context
```

### 2. 部署配置文件

#### 2.1 命名空间配置

```yaml
# deployment/kubernetes/namespace.yaml
apiVersion: v1
kind: Namespace
metadata:
  name: stigmergy-eb-edu
  labels:
    name: stigmergy-eb-edu
    environment: production
```

#### 2.2 PostgreSQL部署

```yaml
# deployment/kubernetes/postgres.yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: postgres-pvc
  namespace: stigmergy-eb-edu
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 20Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: postgres
  namespace: stigmergy-eb-edu
spec:
  replicas: 1
  selector:
    matchLabels:
      app: postgres
  template:
    metadata:
      labels:
        app: postgres
    spec:
      containers:
      - name: postgres
        image: postgres:15
        env:
        - name: POSTGRES_USER
          value: "medusa"
        - name: POSTGRES_PASSWORD
          valueFrom:
            secretKeyRef:
              name: postgres-secret
              key: password
        - name: POSTGRES_DB
          value: "medusa_edu"
        ports:
        - containerPort: 5432
        volumeMounts:
        - name: postgres-storage
          mountPath: /var/lib/postgresql/data
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"
      volumes:
      - name: postgres-storage
        persistentVolumeClaim:
          claimName: postgres-pvc
---
apiVersion: v1
kind: Service
metadata:
  name: postgres
  namespace: stigmergy-eb-edu
spec:
  selector:
    app: postgres
  ports:
  - port: 5432
    targetPort: 5432
  type: ClusterIP
```

#### 2.3 Redis部署

```yaml
# deployment/kubernetes/redis.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: redis
  namespace: stigmergy-eb-edu
spec:
  replicas: 1
  selector:
    matchLabels:
      app: redis
  template:
    metadata:
      labels:
        app: redis
    spec:
      containers:
      - name: redis
        image: redis:7-alpine
        ports:
        - containerPort: 6379
        resources:
          requests:
            memory: "256Mi"
            cpu: "100m"
          limits:
            memory: "512Mi"
            cpu: "200m"
---
apiVersion: v1
kind: Service
metadata:
  name: redis
  namespace: stigmergy-eb-edu
spec:
  selector:
    app: redis
  ports:
  - port: 6379
    targetPort: 6379
  type: ClusterIP
```

#### 2.4 Medusa后端部署

```yaml
# deployment/kubernetes/medusa.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: medusa
  namespace: stigmergy-eb-edu
spec:
  replicas: 3
  selector:
    matchLabels:
      app: medusa
  template:
    metadata:
      labels:
        app: medusa
    spec:
      containers:
      - name: medusa
        image: stigmergy/medusa-edu:latest
        env:
        - name: DATABASE_URL
          value: "postgres://medusa:$(POSTGRES_PASSWORD)@postgres:5432/medusa_edu"
        - name: REDIS_URL
          value: "redis://redis:6379"
        - name: NODE_ENV
          value: "production"
        envFrom:
        - secretRef:
            name: medusa-secrets
        ports:
        - containerPort: 9000
        livenessProbe:
          httpGet:
            path: /health
            port: 9000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 9000
          initialDelaySeconds: 5
          periodSeconds: 5
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"
---
apiVersion: v1
kind: Service
metadata:
  name: medusa
  namespace: stigmergy-eb-edu
spec:
  selector:
    app: medusa
  ports:
  - port: 9000
    targetPort: 9000
  type: ClusterIP
---
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: medusa-ingress
  namespace: stigmergy-eb-edu
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  rules:
  - host: api.medusa-edu.example.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: medusa
            port:
              number: 9000
```

### 3. 部署命令

```bash
# 创建命名空间
kubectl apply -f deployment/kubernetes/namespace.yaml

# 创建密钥
kubectl create secret generic postgres-secret \
  --namespace=stigmergy-eb-edu \
  --from-literal=password=medusa_password

kubectl create secret generic medusa-secrets \
  --namespace=stigmergy-eb-edu \
  --from-literal=jwt-secret=your-jwt-secret \
  --from-literal=cookie-secret=your-cookie-secret

# 部署所有服务
kubectl apply -f deployment/kubernetes/postgres.yaml
kubectl apply -f deployment/kubernetes/redis.yaml
kubectl apply -f deployment/kubernetes/medusa.yaml
kubectl apply -f deployment/kubernetes/admin.yaml
kubectl apply -f deployment/kubernetes/skills.yaml

# 查看部署状态
kubectl get all -n stigmergy-eb-edu

# 查看日志
kubectl logs -f deployment/medusa -n stigmergy-eb-edu
```

## 配置管理

### 1. 环境变量配置

```bash
# 核心环境变量
DATABASE_URL=postgres://username:password@host:port/database
REDIS_URL=redis://host:port
NODE_ENV=production|development
PORT=9000

# 安全配置
JWT_SECRET=your-jwt-secret-key
COOKIE_SECRET=your-cookie-secret-key
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=admin_password

# 邮件配置
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=noreply@example.com

# 存储配置
STORAGE_PROVIDER=local|s3|gcs
S3_BUCKET=your-bucket-name
S3_REGION=us-east-1
S3_ACCESS_KEY_ID=your-access-key
S3_SECRET_ACCESS_KEY=your-secret-key
```

### 2. 配置文件示例

```yaml
# config/config.yaml
server:
  port: 9000
  host: 0.0.0.0
  cors:
    origin: "*"
    credentials: true

database:
  client: postgres
  connection:
    host: localhost
    port: 5432
    database: medusa_edu
    user: medusa
    password: medusa_password

redis:
  host: localhost
  port: 6379
  password: ""

auth:
  jwt:
    secret: your-jwt-secret
    expiresIn: 24h
  cookie:
    secret: your-cookie-secret
    maxAge: 86400000

storage:
  provider: local
  local:
    directory: ./uploads

logging:
  level: info
  format: json
  file: logs/app.log
```

## 监控和运维

### 1. 健康检查

```bash
# API健康检查
curl http://localhost:9000/health

# 数据库连接检查
curl http://localhost:9000/health/db

# Redis连接检查
curl http://localhost:9000/health/redis

# 综合健康检查
curl http://localhost:9000/health/all
```

### 2. 性能监控

#### 2.1 使用Prometheus

```yaml
# deployment/monitoring/prometheus.yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: prometheus-config
  namespace: monitoring
data:
  prometheus.yml: |
    global:
      scrape_interval: 15s
      evaluation_interval: 15s
    
    scrape_configs:
      - job_name: 'medusa'
        static_configs:
          - targets: ['medusa:9000']
        metrics_path: '/metrics'
```

#### 2.2 使用Grafana仪表板

```bash
# 安装Grafana
helm install grafana grafana/grafana \
  --namespace monitoring \
  --set persistence.enabled=true \
  --set persistence.size=10Gi

# 导入仪表板
# 使用仪表板ID: 12345（电商平台监控）
```

### 3. 日志管理

```bash
# 查看实时日志
docker-compose logs -f medusa

# 查看特定服务日志
kubectl logs -f deployment/medusa -n stigmergy-eb-edu

# 日志轮转配置
# config/logrotate.conf
/var/log/medusa/*.log {
    daily
    rotate 30
    compress
    delaycompress
    missingok
    notifempty
    create 644 root root
    postrotate
        kill -USR1 $(cat /var/run/medusa.pid)
    endscript
}
```

### 4. 备份和恢复

#### 4.1 数据库备份

```bash
# 手动备份
pg_dump -U medusa -d medusa_edu -f backup_$(date +%Y%m%d).sql

# 自动备份脚本
#!/bin/bash
BACKUP_DIR="/backups"
DATE=$(date +%Y%m%d_%H%M%S)
pg_dump -U medusa -d medusa_edu | gzip > $BACKUP_DIR/medusa_edu_$DATE.sql.gz

# 保留最近7天备份
find $BACKUP_DIR -name "*.sql.gz" -mtime +7 -delete
```

#### 4.2 文件备份

```bash
# 备份上传文件
tar -czf uploads_backup_$(date +%Y%m%d).tar.gz ./uploads/

# 备份配置文件
tar -czf config_backup_$(date +%Y%m%d).tar.gz .env config/
```

## 故障排除

### 常见问题

#### 1. 数据库连接失败

```bash
# 检查PostgreSQL服务状态
sudo systemctl status postgresql

# 检查连接
psql -h localhost -U medusa -d medusa_edu

# 检查防火墙
sudo ufw status
sudo ufw allow 5432/tcp
```

#### 2. Redis连接失败

```bash
# 检查Redis服务状态
sudo systemctl status redis

# 测试Redis连接
redis-cli ping

# 检查配置
cat /etc/redis/redis.conf | grep bind
```

#### 3. Node.js应用启动失败

```bash
# 检查端口占用
netstat -tulpn | grep :9000

# 检查依赖
npm list --depth=0

# 清理并重新安装
rm -rf node_modules package-lock.json
npm install
```

#### 4. Docker容器启动失败

```bash
# 查看容器日志
docker logs medusa-container

# 检查容器状态
docker ps -a

# 重启容器
docker-compose restart medusa
```

### 调试工具

```bash
# 进入容器调试
docker exec -it medusa-container bash

# 查看实时日志
docker-compose logs -f --tail=100

# 性能分析
node --inspect=0.0.0.0:9229 src/index.js

# 内存分析
node --heap-prof src/index.js
```

## 安全建议

### 1. 生产环境安全配置

```bash
# 使用强密码
openssl rand -base64 32

# 配置HTTPS
# 使用Let's Encrypt获取SSL证书
certbot certonly --standalone -d api.medusa-edu.example.com

# 配置防火墙
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow ssh
sudo ufw allow 443/tcp
sudo ufw allow 80/tcp
sudo ufw enable
```

### 2. 定期安全更新

```bash
# 更新系统
sudo apt update && sudo apt upgrade -y

# 更新Docker镜像
docker-compose pull
docker-compose up -d

# 更新Node.js依赖
npm audit fix
npm update

# 更新Python依赖
pip install --upgrade -r requirements.txt
```

### 3. 监控和安全扫描

```bash
# 安全扫描
npm audit
pip-audit

# 容器安全扫描
trivy image stigmergy/medusa-edu:latest

# 代码安全扫描
bandit -r src/
```

## 扩展和定制

### 1. 添加新功能模块

```bash
# 创建新模块
medusa generate:module payment

# 创建新服务
medusa generate:service order --path src/services

# 创建新API端点
medusa generate:api products --path src/api
```

### 2. 自定义技能

```python
# skills/custom-skill/skill.py
from core.skill_base import SkillBase

class CustomSkill(SkillBase):
    def __init__(self):
        super().__init__("custom-skill", "1.0.0")
    
    def execute(self, params):
        # 自定义逻辑
        result = self.process_data(params)
        return {"success": True, "data": result}
    
    def process_data(self, data):
        # 数据处理逻辑
        return {"processed": True, "original": data}
```

### 3. 集成第三方服务

```yaml
# config/integrations.yaml
integrations:
  payment:
    stripe:
      enabled: true
      api_key: sk_test_xxx
      webhook_secret: whsec_xxx
    
    paypal:
      enabled: true
      client_id: xxx
      client_secret: xxx
  
  shipping:
    fedex:
      enabled: true
      key: xxx
      password: xxx
      account_number: xxx
    
    ups:
      enabled: true
      access_key: xxx
      username: xxx
      password: xxx
  
  analytics:
    google_analytics:
      enabled: true
      tracking_id: UA-XXX
      
    mixpanel:
      enabled: true
      token: xxx
```

## 支持与帮助

### 获取帮助

- **文档**：https://stigmergy-eb-edu.readthedocs.io/
- **GitHub Issues**：https://github.com/stigmergy/stigmergy-eb-edu/issues
- **Discord社区**：https://discord.gg/stigmergy
- **邮件支持**：support@stigmergy.org

### 社区贡献

- **报告问题**：在GitHub Issues中描述问题
- **提交PR**：遵循贡献指南提交代码
- **改进文档**：帮助完善部署文档
- **分享经验**：在社区分享使用经验

---

**版本**：1.0.0  
**更新日期**：2026年3月1日  
**维护者**：Stigmergy项目团队  
**状态**：生产就绪