import { Request, Response, NextFunction } from 'express';
import jwt from 'jsonwebtoken';

// 扩展 Express Request 类型
declare global {
  namespace Express {
    interface Request {
      user?: {
        userId: string;
        username: string;
        role: string;
        schoolId: string;
      };
    }
  }
}

// JWT 密钥
const JWT_SECRET = process.env.JWT_SECRET || 'your-jwt-secret-change-in-production';

/**
 * JWT 认证中间件
 */
export const authenticateToken = (req: Request, res: Response, next: NextFunction) => {
  try {
    const authHeader = req.headers['authorization'];
    const token = authHeader && authHeader.split(' ')[1]; // Bearer TOKEN

    if (!token) {
      return res.status(401).json({
        success: false,
        error: '未提供认证令牌',
        code: 'AUTH_001',
      });
    }

    // 验证 Token
    const decoded = jwt.verify(token, JWT_SECRET) as any;

    // 将用户信息附加到请求对象
    req.user = {
      userId: decoded.userId,
      username: decoded.username,
      role: decoded.role,
      schoolId: decoded.schoolId,
    };

    next();
  } catch (error: any) {
    if (error.name === 'TokenExpiredError') {
      return res.status(401).json({
        success: false,
        error: '认证令牌已过期',
        code: 'AUTH_002',
      });
    }

    return res.status(403).json({
      success: false,
      error: '无效的认证令牌',
      code: 'AUTH_003',
    });
  }
};

/**
 * RBAC 权限中间件
 * @param allowedRoles 允许访问的角色列表
 */
export const authorizeRoles = (...allowedRoles: string[]) => {
  return (req: Request, res: Response, next: NextFunction) => {
    if (!req.user) {
      return res.status(401).json({
        success: false,
        error: '未认证',
        code: 'AUTH_001',
      });
    }

    if (!allowedRoles.includes(req.user.role)) {
      return res.status(403).json({
        success: false,
        error: '权限不足',
        code: 'AUTH_003',
      });
    }

    next();
  };
};

/**
 * 多租户隔离中间件
 * 确保用户只能访问自己学校的数据
 */
export const tenantIsolation = (req: Request, res: Response, next: NextFunction) => {
  if (!req.user) {
    return res.status(401).json({
      success: false,
      error: '未认证',
      code: 'AUTH_001',
    });
  }

  // 从请求参数或 body 中获取 schoolId
  const requestSchoolId = req.params.schoolId || req.body.schoolId || req.query.schoolId;

  if (requestSchoolId && requestSchoolId !== req.user.schoolId) {
    return res.status(403).json({
      success: false,
      error: '无权访问其他学校数据',
      code: 'AUTH_003',
    });
  }

  // 如果没有指定 schoolId，使用用户的 schoolId
  if (requestSchoolId) {
    req.params.schoolId = req.user.schoolId;
  }

  next();
};
