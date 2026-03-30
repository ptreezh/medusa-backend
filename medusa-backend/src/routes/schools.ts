import { Router, Request, Response } from 'express';
import { body, validationResult } from 'express-validator';
import { PrismaClient } from '@prisma/client';
import { authenticateToken, authorizeRoles } from '../middleware/auth';

const router = Router();
const prisma = new PrismaClient();

/**
 * GET /schools
 * 获取学校列表（需要认证）
 */
router.get('/',
  authenticateToken,
  async (req: Request, res: Response) => {
    try {
      const schools = await prisma.school.findMany({
        select: {
          id: true,
          name: true,
          code: true,
          logo: true,
          banner: true,
          themeColor: true,
          createdAt: true,
        },
        orderBy: {
          createdAt: 'desc',
        },
      });

      res.json({
        success: true,
        data: schools,
      });
    } catch (error: any) {
      console.error('Get schools error:', error);
      res.status(500).json({
        success: false,
        error: '获取学校列表失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * GET /schools/:id
 * 获取单个学校详情
 */
router.get('/:id',
  authenticateToken,
  async (req: Request, res: Response) => {
    try {
      const { id } = req.params;

      const school = await prisma.school.findUnique({
        where: { id },
        select: {
          id: true,
          name: true,
          code: true,
          logo: true,
          banner: true,
          themeColor: true,
          createdAt: true,
          updatedAt: true,
          _count: {
            select: {
              users: true,
              classes: true,
            },
          },
        },
      });

      if (!school) {
        return res.status(404).json({
          success: false,
          error: '学校不存在',
          code: 'SCHOOL_001',
        });
      }

      res.json({
        success: true,
        data: school,
      });
    } catch (error: any) {
      console.error('Get school error:', error);
      res.status(500).json({
        success: false,
        error: '获取学校详情失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * POST /schools
 * 创建学校（需要超级管理员权限）
 */
router.post('/',
  authenticateToken,
  authorizeRoles('ADMIN'),
  body('name').isLength({ min: 2, max: 100 }).withMessage('学校名称长度必须在 2-100 之间'),
  body('code').isLength({ min: 3, max: 50 }).withMessage('学校代码长度必须在 3-50 之间'),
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

      const { name, code, logo, banner, themeColor } = req.body;

      // 检查代码是否已存在
      const existingSchool = await prisma.school.findUnique({
        where: { code },
      });

      if (existingSchool) {
        return res.status(409).json({
          success: false,
          error: '学校代码已存在',
          code: 'SCHOOL_002',
        });
      }

      // 创建学校
      const school = await prisma.school.create({
        data: {
          name,
          code,
          logo,
          banner,
          themeColor: themeColor || '#2563EB',
        },
        select: {
          id: true,
          name: true,
          code: true,
          logo: true,
          banner: true,
          themeColor: true,
          createdAt: true,
        },
      });

      res.status(201).json({
        success: true,
        data: school,
        message: '学校创建成功',
      });
    } catch (error: any) {
      console.error('Create school error:', error);
      res.status(500).json({
        success: false,
        error: '创建学校失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * PUT /schools/:id
 * 更新学校（需要学校管理员或超级管理员权限）
 */
router.put('/:id',
  authenticateToken,
  authorizeRoles('ADMIN', 'SCHOOL_ADMIN'),
  body('name').optional().isLength({ min: 2, max: 100 }).withMessage('学校名称长度必须在 2-100 之间'),
  body('logo').optional().isURL().withMessage('Logo 必须是有效的 URL'),
  body('banner').optional().isURL().withMessage('Banner 必须是有效的 URL'),
  body('themeColor').optional().isHexColor().withMessage('主题色必须是有效的十六进制颜色'),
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

      const { id } = req.params;
      const { name, logo, banner, themeColor } = req.body;

      // 检查学校是否存在
      const existingSchool = await prisma.school.findUnique({
        where: { id },
      });

      if (!existingSchool) {
        return res.status(404).json({
          success: false,
          error: '学校不存在',
          code: 'SCHOOL_001',
        });
      }

      // 权限检查：学校管理员只能更新自己学校
      if (req.user?.role === 'SCHOOL_ADMIN' && existingSchool.code !== req.user?.schoolId) {
        return res.status(403).json({
          success: false,
          error: '无权更新此学校',
          code: 'AUTH_003',
        });
      }

      // 更新学校
      const updatedSchool = await prisma.school.update({
        where: { id },
        data: {
          name,
          logo,
          banner,
          themeColor,
        },
        select: {
          id: true,
          name: true,
          code: true,
          logo: true,
          banner: true,
          themeColor: true,
          updatedAt: true,
        },
      });

      res.json({
        success: true,
        data: updatedSchool,
        message: '学校更新成功',
      });
    } catch (error: any) {
      console.error('Update school error:', error);
      res.status(500).json({
        success: false,
        error: '更新学校失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * DELETE /schools/:id
 * 删除学校（需要超级管理员权限）
 */
router.delete('/:id',
  authenticateToken,
  authorizeRoles('ADMIN'),
  async (req: Request, res: Response) => {
    try {
      const { id } = req.params;

      // 检查学校是否存在
      const existingSchool = await prisma.school.findUnique({
        where: { id },
      });

      if (!existingSchool) {
        return res.status(404).json({
          success: false,
          error: '学校不存在',
          code: 'SCHOOL_001',
        });
      }

      // 删除学校（级联删除相关数据）
      await prisma.school.delete({
        where: { id },
      });

      res.json({
        success: true,
        message: '学校删除成功',
      });
    } catch (error: any) {
      console.error('Delete school error:', error);
      res.status(500).json({
        success: false,
        error: '删除学校失败',
        code: 'SERVER_001',
      });
    }
  }
);

export default router;
