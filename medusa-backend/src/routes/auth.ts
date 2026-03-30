import { Router, Request, Response } from 'express';
import { body, validationResult } from 'express-validator';
import jwt from 'jsonwebtoken';
import bcrypt from 'bcrypt';
import { PrismaClient } from '@prisma/client';
import { loginLimiter, registerLimiter, pinyinLoginLimiter } from '../middleware/rateLimit';

const router = Router();
const prisma = new PrismaClient();

// JWT 密钥
const JWT_SECRET = process.env.JWT_SECRET || 'your-jwt-secret-change-in-production';
const JWT_EXPIRES_IN = process.env.JWT_EXPIRES_IN || '7d';

/**
 * POST /auth/register
 * 用户注册
 */
router.post('/register',
  registerLimiter,
  body('username').isLength({ min: 3, max: 50 }).withMessage('用户名长度必须在 3-50 之间'),
  body('password').isLength({ min: 6 }).withMessage('密码长度至少为 6'),
  body('name').notEmpty().withMessage('姓名不能为空'),
  body('schoolId').notEmpty().withMessage('学校 ID 不能为空'),
  body('role').isIn(['ADMIN', 'SCHOOL_ADMIN', 'TEACHER', 'STUDENT']).withMessage('角色不合法'),
  async (req: Request, res: Response) => {
    // 验证请求
    const validationErrors = validationResult(req);
    if (!validationErrors.isEmpty()) {
      return res.status(400).json({
        success: false,
        errors: validationErrors.array(),
      });
    }

    const { username, password, name, email, phone, schoolId, role } = req.body;

    try {
      // 检查用户名是否已存在
      const existingUser = await prisma.user.findFirst({
        where: {
          username,
          schoolId,
        },
      });

      if (existingUser) {
        return res.status(409).json({
          success: false,
          error: '用户名已存在',
          code: 'USER_002',
        });
      }

      // 生成姓名拼音（简化版，实际应使用 pinyin 库）
      const pinyin = (name || '').toLowerCase().replace(/\s/g, ''); // TODO: 实现拼音转换

      // 加密密码
      const hashedPassword = await bcrypt.hash(password, 10);

      // 创建用户
      const user = await prisma.user.create({
        data: {
          username,
          password: hashedPassword,
          name,
          pinyin,
          email,
          phone,
          role: role as any,
          schoolId,
        },
        select: {
          id: true,
          username: true,
          name: true,
          email: true,
          role: true,
          schoolId: true,
          createdAt: true,
        },
      });

      res.status(201).json({
        success: true,
        data: user,
        message: '注册成功',
      });
    } catch (error: any) {
      // 处理 Prisma 外键约束错误：学校不存在时自动创建
      if (error.code === 'P2003') {
        try {
          // 自动创建学校（如果尚不存在）
          const school = await prisma.school.upsert({
            where: { id: schoolId },
            update: {},
            create: {
              id: schoolId,
              name: `学校_${schoolId}`,
              code: schoolId,
              themeColor: '#2563EB',
            },
          });
          // 重新尝试创建用户
          const pinyinRetry = (name || '').toLowerCase().replace(/\s/g, '');
          const hashedPasswordRetry = await bcrypt.hash(password, 10);
          const user = await prisma.user.create({
            data: {
              username,
              password: hashedPasswordRetry,
              name,
              pinyin: pinyinRetry,
              email,
              phone,
              role: role as any,
              schoolId: school.id,
            },
            select: {
              id: true,
              username: true,
              name: true,
              email: true,
              role: true,
              schoolId: true,
              createdAt: true,
            },
          });
          res.status(201).json({
            success: true,
            data: user,
            message: '注册成功（学校已自动创建）',
          });
          return;
        } catch (retryError: any) {
          console.error('Register retry error:', retryError);
          res.status(500).json({
            success: false,
            error: '注册失败（学校创建后重试失败）',
            code: 'SERVER_001',
          });
          return;
        }
      }
      // 处理用户名唯一约束冲突
      if (error.code === 'P2002') {
        res.status(409).json({
          success: false,
          error: '用户名已存在',
          code: 'USER_002',
        });
        return;
      }
      console.error('Register error:', error);
      res.status(500).json({
        success: false,
        error: '注册失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * POST /auth/login
 * 用户登录
 */
router.post('/login',
  loginLimiter,
  body('username').notEmpty().withMessage('用户名不能为空'),
  body('password').notEmpty().withMessage('密码不能为空'),
  async (req: Request, res: Response) => {
    try {
      // 验证请求
      const errors = validationResult(req);
      if (!errors.isEmpty()) {
        return res.status(400).json({
          success: false,
          errors: errors.array(),
        });
      }

      const { username, password, schoolId } = req.body;

      // 查找用户
      const user = await prisma.user.findFirst({
        where: {
          username,
          schoolId: schoolId || process.env.DEFAULT_SCHOOL_ID || 'school_001',
        },
        include: {
          school: {
            select: {
              id: true,
              name: true,
              code: true,
              logo: true,
              themeColor: true,
            },
          },
        },
      });

      if (!user) {
        return res.status(401).json({
          success: false,
          error: '用户名或密码错误',
          code: 'AUTH_001',
        });
      }

      // 验证密码
      const isValidPassword = await bcrypt.compare(password, user.password);
      if (!isValidPassword) {
        return res.status(401).json({
          success: false,
          error: '用户名或密码错误',
          code: 'AUTH_001',
        });
      }

      // 生成 JWT Token
      const token = jwt.sign(
        {
          userId: user.id,
          username: user.username,
          role: user.role,
          schoolId: user.schoolId,
        },
        JWT_SECRET,
        { expiresIn: JWT_EXPIRES_IN } as jwt.SignOptions
      );

      // 返回用户信息（不包含密码）
      const { password: _, ...userWithoutPassword } = user;

      res.json({
        success: true,
        data: {
          token,
          expiresIn: JWT_EXPIRES_IN,
          user: userWithoutPassword,
        },
        message: '登录成功',
      });
    } catch (error: any) {
      console.error('Login error:', error);
      res.status(500).json({
        success: false,
        error: '登录失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * POST /auth/login-by-pinyin
 * 学生通过姓名拼音登录
 */
router.post('/login-by-pinyin',
  pinyinLoginLimiter,
  body('pinyin').notEmpty().withMessage('拼音不能为空'),
  body('name').notEmpty().withMessage('姓名不能为空'),
  async (req: Request, res: Response) => {
    try {
      // 验证请求
      const errors = validationResult(req);
      if (!errors.isEmpty()) {
        return res.status(400).json({
          success: false,
          errors: errors.array(),
        });
      }

      const { pinyin, name, schoolId } = req.body;

      // 查找用户（通过姓名和拼音）
      const user = await prisma.user.findFirst({
        where: {
          name,
          pinyin: pinyin.toLowerCase(),
          role: 'STUDENT',
          schoolId: schoolId || process.env.DEFAULT_SCHOOL_ID || 'school_001',
        },
        include: {
          school: {
            select: {
              id: true,
              name: true,
              code: true,
              logo: true,
              themeColor: true,
            },
          },
        },
      });

      if (!user) {
        return res.status(401).json({
          success: false,
          error: '姓名或拼音错误',
          code: 'AUTH_001',
        });
      }

      // 生成 JWT Token（学生登录，密码为拼音）
      const token = jwt.sign(
        {
          userId: user.id,
          username: user.username,
          role: user.role,
          schoolId: user.schoolId,
        },
        JWT_SECRET,
        { expiresIn: JWT_EXPIRES_IN } as jwt.SignOptions
      );

      // 返回用户信息
      const { password: _, ...userWithoutPassword } = user;

      res.json({
        success: true,
        data: {
          token,
          expiresIn: JWT_EXPIRES_IN,
          user: userWithoutPassword,
        },
        message: '登录成功',
      });
    } catch (error: any) {
      console.error('Login by pinyin error:', error);
      res.status(500).json({
        success: false,
        error: '登录失败',
        code: 'SERVER_001',
      });
    }
  }
);

export default router;
