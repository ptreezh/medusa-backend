import { Router, Request, Response } from 'express';
import { body, validationResult } from 'express-validator';
import { PrismaClient } from '@prisma/client';
import { authenticateToken, authorizeRoles, tenantIsolation } from '../middleware/auth';

const router = Router();
const prisma = new PrismaClient();

/**
 * GET /classes
 * 获取班级列表
 */
router.get('/',
  authenticateToken,
  async (req: Request, res: Response) => {
    try {
      const { schoolId } = req.query;
      
      // 获取用户的学校 ID
      const userSchoolId = req.user?.schoolId;

      const classes = await prisma.class.findMany({
        where: schoolId ? { schoolId: schoolId as string } : { schoolId: userSchoolId },
        include: {
          school: {
            select: {
              name: true,
              code: true,
            },
          },
          students: {
            select: {
              id: true,
              name: true,
              username: true,
            },
          },
          _count: {
            select: {
              students: true,
            },
          },
        },
        orderBy: {
          createdAt: 'desc',
        },
      });

      res.json({
        success: true,
        data: classes,
      });
    } catch (error: any) {
      console.error('Get classes error:', error);
      res.status(500).json({
        success: false,
        error: '获取班级列表失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * GET /classes/:id
 * 获取班级详情
 */
router.get('/:id',
  authenticateToken,
  async (req: Request, res: Response) => {
    try {
      const { id } = req.params;

      const classItem = await prisma.class.findUnique({
        where: { id },
        include: {
          school: {
            select: {
              name: true,
              code: true,
              logo: true,
              themeColor: true,
            },
          },
          students: {
            select: {
              id: true,
              username: true,
              name: true,
              email: true,
              phone: true,
              createdAt: true,
            },
            orderBy: {
              name: 'asc',
            },
          },
        },
      });

      if (!classItem) {
        return res.status(404).json({
          success: false,
          error: '班级不存在',
          code: 'CLASS_001',
        });
      }

      res.json({
        success: true,
        data: classItem,
      });
    } catch (error: any) {
      console.error('Get class error:', error);
      res.status(500).json({
        success: false,
        error: '获取班级详情失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * POST /classes
 * 创建班级
 */
router.post('/',
  authenticateToken,
  authorizeRoles('ADMIN', 'SCHOOL_ADMIN', 'TEACHER'),
  tenantIsolation,
  body('name').isLength({ min: 2, max: 50 }).withMessage('班级名称长度必须在 2-50 之间'),
  body('grade').isLength({ min: 4, max: 20 }).withMessage('年级格式不正确'),
  body('schoolId').notEmpty().withMessage('学校 ID 不能为空'),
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

      const { name, grade, schoolId } = req.body;

      // 检查班级名称是否已存在
      const existingClass = await prisma.class.findFirst({
        where: {
          schoolId,
          name,
        },
      });

      if (existingClass) {
        return res.status(409).json({
          success: false,
          error: '班级名称已存在',
          code: 'CLASS_002',
        });
      }

      // 创建班级
      const classItem = await prisma.class.create({
        data: {
          name,
          grade,
          schoolId,
        },
        select: {
          id: true,
          name: true,
          grade: true,
          schoolId: true,
          createdAt: true,
        },
      });

      res.status(201).json({
        success: true,
        data: classItem,
        message: '班级创建成功',
      });
    } catch (error: any) {
      console.error('Create class error:', error);
      res.status(500).json({
        success: false,
        error: '创建班级失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * PUT /classes/:id
 * 更新班级
 */
router.put('/:id',
  authenticateToken,
  authorizeRoles('ADMIN', 'SCHOOL_ADMIN', 'TEACHER'),
  tenantIsolation,
  body('name').optional().isLength({ min: 2, max: 50 }).withMessage('班级名称长度必须在 2-50 之间'),
  body('grade').optional().isLength({ min: 4, max: 20 }).withMessage('年级格式不正确'),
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
      const { name, grade } = req.body;

      // 检查班级是否存在
      const existingClass = await prisma.class.findUnique({
        where: { id },
      });

      if (!existingClass) {
        return res.status(404).json({
          success: false,
          error: '班级不存在',
          code: 'CLASS_001',
        });
      }

      // 检查新名称是否与其他班级冲突
      if (name && name !== existingClass.name) {
        const conflictClass = await prisma.class.findFirst({
          where: {
            schoolId: existingClass.schoolId,
            name,
          },
        });

        if (conflictClass) {
          return res.status(409).json({
            success: false,
            error: '班级名称已存在',
            code: 'CLASS_002',
          });
        }
      }

      // 更新班级
      const updatedClass = await prisma.class.update({
        where: { id },
        data: {
          name,
          grade,
        },
        select: {
          id: true,
          name: true,
          grade: true,
          schoolId: true,
          updatedAt: true,
        },
      });

      res.json({
        success: true,
        data: updatedClass,
        message: '班级更新成功',
      });
    } catch (error: any) {
      console.error('Update class error:', error);
      res.status(500).json({
        success: false,
        error: '更新班级失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * DELETE /classes/:id
 * 删除班级
 */
router.delete('/:id',
  authenticateToken,
  authorizeRoles('ADMIN', 'SCHOOL_ADMIN'),
  tenantIsolation,
  async (req: Request, res: Response) => {
    try {
      const { id } = req.params;

      // 检查班级是否存在
      const existingClass = await prisma.class.findUnique({
        where: { id },
      });

      if (!existingClass) {
        return res.status(404).json({
          success: false,
          error: '班级不存在',
          code: 'CLASS_001',
        });
      }

      // 删除班级（级联删除关联）
      await prisma.class.delete({
        where: { id },
      });

      res.json({
        success: true,
        message: '班级删除成功',
      });
    } catch (error: any) {
      console.error('Delete class error:', error);
      res.status(500).json({
        success: false,
        error: '删除班级失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * POST /classes/:id/students
 * 添加学生到班级
 */
router.post('/:id/students',
  authenticateToken,
  authorizeRoles('ADMIN', 'SCHOOL_ADMIN', 'TEACHER'),
  tenantIsolation,
  body('studentIds').isArray().withMessage('学生 ID 必须是数组'),
  body('studentIds.*').isString().isUUID().withMessage('学生 ID 格式不正确'),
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
      const { studentIds } = req.body;

      // 检查班级是否存在
      const classItem = await prisma.class.findUnique({
        where: { id },
      });

      if (!classItem) {
        return res.status(404).json({
          success: false,
          error: '班级不存在',
          code: 'CLASS_001',
        });
      }

      // 批量添加学生到班级
      const connections = studentIds.map((studentId: string) => ({
        classId: id,
        userId: studentId,
      }));

      await prisma.classStudent.createMany({
        data: connections,
      });

      res.json({
        success: true,
        message: `成功添加 ${studentIds.length} 名学生到班级`,
      });
    } catch (error: any) {
      console.error('Add students error:', error);
      res.status(500).json({
        success: false,
        error: '添加学生失败',
        code: 'SERVER_001',
      });
    }
  }
);

export default router;
