import express, { Application, Request, Response, NextFunction } from 'express';
import cors from 'cors';
import helmet from 'helmet';
import dotenv from 'dotenv';
import winston from 'winston';
import path from 'path';

// 导入路由
import authRoutes from './routes/auth';
import schoolRoutes from './routes/schools';
import classRoutes from './routes/classes';
import userRoutes from './routes/users';
import productRoutes from './routes/products';
import orderRoutes from './routes/orders';
import customerRoutes from './routes/customers';

// 加载环境变量
dotenv.config();

// 创建 Express 应用
const app: Application = express();

// 配置日志
const logger = winston.createLogger({
  level: process.env.LOG_LEVEL || 'info',
  format: winston.format.combine(
    winston.format.timestamp(),
    winston.format.json()
  ),
  transports: [
    new winston.transports.Console(),
    new winston.transports.File({ filename: process.env.LOG_FILE || 'logs/app.log' }),
  ],
});

// 中间件
app.use(helmet()); // 安全头
app.use(cors()); // 跨域
app.use(express.json({ limit: '10mb' })); // JSON 解析
app.use(express.urlencoded({ extended: true, limit: '10mb' })); // URL 编码解析

// 请求日志中间件
app.use((req: Request, res: Response, next: NextFunction) => {
  logger.info(`${req.method} ${req.path}`, {
    ip: req.ip,
    userAgent: req.get('user-agent'),
  });
  next();
});

// 健康检查端点
app.get('/health', (req: Request, res: Response) => {
  res.json({
    status: 'ok',
    timestamp: new Date().toISOString(),
    uptime: process.uptime(),
  });
});

// API 根路径
app.get('/api/v1', (req: Request, res: Response) => {
  res.json({
    name: '电商 AI 实训平台 API',
    version: '2.1.0',
    status: 'running',
    endpoints: {
      auth: '/api/v1/auth',
      schools: '/api/v1/schools',
      classes: '/api/v1/classes',
      users: '/api/v1/users',
      health: '/health',
    },
  });
});

// API 路由
app.use('/api/v1/auth', authRoutes);
app.use('/api/v1/schools', schoolRoutes);
app.use('/api/v1/classes', classRoutes);
app.use('/api/v1/users', userRoutes);
app.use('/api/v1/products', productRoutes);
app.use('/api/v1/orders', orderRoutes);
app.use('/api/v1/customers', customerRoutes);

// 404 处理
app.use((req: Request, res: Response, next: NextFunction) => {
  res.status(404).json({
    success: false,
    error: '接口不存在',
  });
});

// 错误处理
app.use((err: Error, req: Request, res: Response, next: NextFunction) => {
  logger.error('Error:', err);
  res.status(500).json({
    success: false,
    error: process.env.NODE_ENV === 'development' ? err.message : '服务器错误',
    code: 'SERVER_001',
  });
});

// 启动服务器
const PORT = process.env.PORT || 3000;

export const startServer = () => {
  return app.listen(PORT, () => {
    logger.info(`服务器启动在端口 ${PORT}`);
    logger.info(`环境：${process.env.NODE_ENV || 'development'}`);
    logger.info(`健康检查：http://localhost:${PORT}/health`);
    logger.info(`API 文档：http://localhost:${PORT}/api/v1`);
    logger.info(`API 端点:`);
    logger.info(`  - POST /api/v1/auth/register`);
    logger.info(`  - POST /api/v1/auth/login`);
    logger.info(`  - POST /api/v1/auth/login-by-pinyin`);
    logger.info(`  - GET/POST /api/v1/schools`);
    logger.info(`  - GET/POST /api/v1/classes`);
    logger.info(`  - GET/POST /api/v1/users`);
    logger.info(`  - POST /api/v1/users/students/import`);
    logger.info(`  - GET/POST /api/v1/products`);
    logger.info(`  - GET/POST /api/v1/orders`);
    logger.info(`  - GET/POST /api/v1/customers`);
  });
};

// 只在非测试环境启动服务器
if (process.env.NODE_ENV !== 'test') {
  startServer();
}

export default app;
