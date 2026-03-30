import { Router, Request, Response } from 'express';
import { body, validationResult } from 'express-validator';
import { PrismaClient } from '@prisma/client';
import { authenticateToken, authorizeRoles, tenantIsolation } from '../middleware/auth';
import bcrypt from 'bcrypt';
import multer from 'multer';
import xlsx from 'node-xlsx';

const router = Router();
const prisma = new PrismaClient();

// 配置 multer 用于文件上传
const upload = multer({
  storage: multer.memoryStorage(),
  limits: {
    fileSize: 10 * 1024 * 1024, // 10MB
  },
  fileFilter: (req, file, cb) => {
    if (file.mimetype === 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' ||
        file.mimetype === 'application/vnd.ms-excel') {
      cb(null, true);
    } else {
      cb(new Error('只支持 Excel 文件'));
    }
  },
});

/**
 * GET /users
 * 获取用户列表
 */
router.get('/',
  authenticateToken,
  async (req: Request, res: Response) => {
    try {
      const { schoolId, role, page = '1', limit = '20' } = req.query;
      
      const pageNum = parseInt(page as string);
      const limitNum = parseInt(limit as string);
      const skip = (pageNum - 1) * limitNum;

      const userSchoolId = req.user?.schoolId;
      const targetSchoolId = schoolId || userSchoolId;

      const where: any = {
        schoolId: targetSchoolId,
      };

      if (role) {
        where.role = role;
      }

      const [users, total] = await Promise.all([
        prisma.user.findMany({
          where,
          select: {
            id: true,
            username: true,
            name: true,
            email: true,
            phone: true,
            role: true,
            createdAt: true,
          },
          skip,
          take: limitNum,
          orderBy: {
            createdAt: 'desc',
          },
        }),
        prisma.user.count({ where }),
      ]);

      res.json({
        success: true,
        data: {
          users,
          total,
          page: pageNum,
          limit: limitNum,
          totalPages: Math.ceil(total / limitNum),
        },
      });
    } catch (error: any) {
      console.error('Get users error:', error);
      res.status(500).json({
        success: false,
        error: '获取用户列表失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * GET /users/:id
 * 获取用户详情
 */
router.get('/:id',
  authenticateToken,
  async (req: Request, res: Response) => {
    try {
      const { id } = req.params;

      const user = await prisma.user.findUnique({
        where: { id },
        select: {
          id: true,
          username: true,
          name: true,
          pinyin: true,
          email: true,
          phone: true,
          role: true,
          schoolId: true,
          createdAt: true,
          updatedAt: true,
          classes: {
            select: {
              id: true,
              name: true,
              grade: true,
            },
          },
          school: {
            select: {
              name: true,
              code: true,
            },
          },
        },
      });

      if (!user) {
        return res.status(404).json({
          success: false,
          error: '用户不存在',
          code: 'USER_001',
        });
      }

      res.json({
        success: true,
        data: user,
      });
    } catch (error: any) {
      console.error('Get user error:', error);
      res.status(500).json({
        success: false,
        error: '获取用户详情失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * POST /users
 * 创建用户
 */
router.post('/',
  authenticateToken,
  authorizeRoles('ADMIN', 'SCHOOL_ADMIN'),
  tenantIsolation,
  body('username').isLength({ min: 3, max: 50 }).withMessage('用户名长度必须在 3-50 之间'),
  body('password').isLength({ min: 6 }).withMessage('密码长度至少为 6'),
  body('name').notEmpty().withMessage('姓名不能为空'),
  body('role').isIn(['ADMIN', 'SCHOOL_ADMIN', 'TEACHER', 'STUDENT']).withMessage('角色不合法'),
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

      const { username, password, name, email, phone, role, schoolId } = req.body;

      // 检查用户名是否已存在
      const existingUser = await prisma.user.findFirst({
        where: {
          username,
          schoolId: schoolId || req.user?.schoolId,
        },
      });

      if (existingUser) {
        return res.status(409).json({
          success: false,
          error: '用户名已存在',
          code: 'USER_002',
        });
      }

      // 生成姓名拼音（简化版）
      const pinyin = name.toLowerCase().replace(/\s/g, '');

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
          schoolId: schoolId || req.user?.schoolId,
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
        message: '用户创建成功',
      });
    } catch (error: any) {
      console.error('Create user error:', error);
      res.status(500).json({
        success: false,
        error: '创建用户失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * POST /students/import
 * 批量导入学生（Excel）
 */
router.post('/students/import',
  authenticateToken,
  authorizeRoles('ADMIN', 'SCHOOL_ADMIN', 'TEACHER'),
  tenantIsolation,
  upload.single('file'),
  async (req: Request, res: Response) => {
    try {
      if (!req.file) {
        return res.status(400).json({
          success: false,
          error: '请上传 Excel 文件',
          code: 'VALIDATION_001',
        });
      }

      const { schoolId, classId } = req.body;
      const targetSchoolId = schoolId || req.user?.schoolId;

      // 解析 Excel 文件
      const workSheets = xlsx.parse(req.file.buffer);
      
      if (workSheets.length === 0) {
        return res.status(400).json({
          success: false,
          error: 'Excel 文件为空',
          code: 'VALIDATION_001',
        });
      }

      const data = workSheets[0].data;
      
      if (data.length < 2) {
        return res.status(400).json({
          success: false,
          error: 'Excel 文件至少需要包含表头和一列数据',
          code: 'VALIDATION_001',
        });
      }

      // 假设第一行是表头，从第二行开始是学生数据
      // 期望格式：[姓名，用户名，邮箱，手机号]
      const students = data.slice(1);
      const results = {
        imported: 0,
        failed: 0,
        details: [] as any[],
      };

      for (let i = 0; i < students.length; i++) {
        const row = students[i];
        const rowNum = i + 2; // Excel 行号（从 2 开始）

        try {
          const [name, username, email, phone] = row;

          if (!name) {
            results.details.push({
              row: rowNum,
              name: name || '未知',
              status: 'failed',
              error: '姓名为空',
            });
            results.failed++;
            continue;
          }

          // 生成用户名（如果为空）
          const generatedUsername = username || `student_${Date.now()}_${i}`;

          // 生成初始密码（姓名拼音）
          const pinyin = name.toString().toLowerCase().replace(/\s/g, '');
          const hashedPassword = await bcrypt.hash(pinyin, 10);

          // 创建用户
          const user = await prisma.user.create({
            data: {
              username: generatedUsername,
              password: hashedPassword,
              name: name.toString(),
              pinyin,
              email: email?.toString() || '',
              phone: phone?.toString() || '',
              role: 'STUDENT',
              schoolId: targetSchoolId,
            },
            select: {
              id: true,
              username: true,
              name: true,
              role: true,
            },
          });

          // 如果指定了班级，添加到班级
          if (classId) {
            await prisma.classStudent.create({
              data: {
                classId,
                userId: user.id,
              },
            });
          }

          results.details.push({
            row: rowNum,
            name: user.name,
            username: user.username,
            status: 'success',
          });
          results.imported++;
        } catch (error: any) {
          console.error(`Import row ${rowNum} error:`, error);
          results.details.push({
            row: rowNum,
            name: row[0] || '未知',
            status: 'failed',
            error: error.message,
          });
          results.failed++;
        }
      }

      res.json({
        success: true,
        data: results,
        message: `导入完成，成功 ${results.imported} 人，失败 ${results.failed} 人`,
      });
    } catch (error: any) {
      console.error('Import students error:', error);
      res.status(500).json({
        success: false,
        error: '导入学生失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * PUT /users/:id
 * 更新用户
 */
router.put('/:id',
  authenticateToken,
  authorizeRoles('ADMIN', 'SCHOOL_ADMIN', 'TEACHER'),
  tenantIsolation,
  body('name').optional().notEmpty().withMessage('姓名不能为空'),
  body('email').optional().isEmail().withMessage('邮箱格式不正确'),
  body('phone').optional().isMobilePhone('zh-CN').withMessage('手机号格式不正确'),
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
      const { name, email, phone } = req.body;

      // 检查用户是否存在
      const existingUser = await prisma.user.findUnique({
        where: { id },
      });

      if (!existingUser) {
        return res.status(404).json({
          success: false,
          error: '用户不存在',
          code: 'USER_001',
        });
      }

      // 更新用户
      const updatedUser = await prisma.user.update({
        where: { id },
        data: {
          name,
          email,
          phone,
        },
        select: {
          id: true,
          username: true,
          name: true,
          email: true,
          phone: true,
          role: true,
          updatedAt: true,
        },
      });

      res.json({
        success: true,
        data: updatedUser,
        message: '用户更新成功',
      });
    } catch (error: any) {
      console.error('Update user error:', error);
      res.status(500).json({
        success: false,
        error: '更新用户失败',
        code: 'SERVER_001',
      });
    }
  }
);

/**
 * DELETE /users/:id
 * 删除用户
 */
router.delete('/:id',
  authenticateToken,
  authorizeRoles('ADMIN', 'SCHOOL_ADMIN'),
  tenantIsolation,
  async (req: Request, res: Response) => {
    try {
      const { id } = req.params;

      // 检查用户是否存在
      const existingUser = await prisma.user.findUnique({
        where: { id },
      });

      if (!existingUser) {
        return res.status(404).json({
          success: false,
          error: '用户不存在',
          code: 'USER_001',
        });
      }

      // 不能删除自己
      if (id === req.user?.userId) {
        return res.status(400).json({
          success: false,
          error: '不能删除自己的账号',
          code: 'USER_003',
        });
      }

      // 删除用户（级联删除关联）
      await prisma.user.delete({
        where: { id },
      });

      res.json({
        success: true,
        message: '用户删除成功',
      });
    } catch (error: any) {
      console.error('Delete user error:', error);
      res.status(500).json({
        success: false,
        error: '删除用户失败',
        code: 'SERVER_001',
      });
    }
  }
);

export default router;
