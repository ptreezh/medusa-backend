/**
 * 速率限制中间件
 * 防止暴力破解和接口滥用
 */

import rateLimit, { RateLimitRequestHandler } from 'express-rate-limit';

// 登录限流 - 防止暴力破解
export const loginLimiter: RateLimitRequestHandler = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 分钟
  max: 5, // 每个 IP 最多 5 次尝试
  message: {
    success: false,
    error: '尝试次数过多，请稍后再试',
    code: 'AUTH_005',
  },
  standardHeaders: true, // 返回 Ratelimit-* 头
  legacyHeaders: false, // 禁用 X-Ratelimit-* 头
  validate: false, // 禁用 IPv6 验证
});

// 注册限流 - 防止恶意注册
export const registerLimiter: RateLimitRequestHandler = rateLimit({
  windowMs: 60 * 60 * 1000, // 1 小时
  max: 10, // 每小时最多 10 次注册
  message: {
    success: false,
    error: '注册过于频繁，请稍后再试',
    code: 'AUTH_006',
  },
  validate: false, // 禁用 IPv6 验证
});

// 拼音登录限流
export const pinyinLoginLimiter: RateLimitRequestHandler = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 分钟
  max: 3, // 拼音登录限制更严格
  message: {
    success: false,
    error: '尝试次数过多，请稍后再试',
    code: 'AUTH_005',
  },
  validate: false, // 禁用 IPv6 验证
});

// 通用 API 限流
export const apiLimiter: RateLimitRequestHandler = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 分钟
  max: 100, // 每 15 分钟最多 100 次请求
  message: {
    success: false,
    error: '请求过于频繁',
    code: 'API_001',
  },
});

// 导入限流 - 防止大文件滥用
export const importLimiter: RateLimitRequestHandler = rateLimit({
  windowMs: 60 * 60 * 1000, // 1 小时
  max: 5, // 每小时最多 5 次导入
  message: {
    success: false,
    error: '导入过于频繁，请稍后再试',
    code: 'IMPORT_001',
  },
});

export default {
  loginLimiter,
  registerLimiter,
  pinyinLoginLimiter,
  apiLimiter,
  importLimiter,
};
