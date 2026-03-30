/**
 * 测试数据工厂
 * 用于生成各种测试数据
 */

import { Prisma } from '@prisma/client';

// 生成唯一的时间戳后缀
const timestamp = () => Date.now();

// 生成唯一的用户名
const uniqueUsername = (prefix: string = 'user') => `${prefix}_${timestamp()}`;

// 生成唯一的邮箱
const uniqueEmail = (prefix: string = 'test') => `${prefix}_${timestamp()}@example.com`;

// 生成 UUID
const generateUUID = () => {
  return 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, function(c) {
    const r = Math.random() * 16 | 0;
    const v = c === 'x' ? r : (r & 0x3 | 0x8);
    return v.toString(16);
  });
};

/**
 * 用户测试数据工厂
 */
export const userFactory = {
  /**
   * 创建超级管理员用户数据
   */
  admin: (overrides: Partial<Prisma.UserCreateInput> = {}) => ({
    username: uniqueUsername('admin'),
    password: '$2b$10$TestHashedPassword123456', // bcrypt hash for 'Admin@123'
    name: '测试管理员',
    pinyin: 'ceshiguanliyuan',
    email: uniqueEmail('admin'),
    phone: '13800138000',
    role: 'ADMIN' as const,
    schoolId: generateUUID(),
    ...overrides,
  }),

  /**
   * 创建学校管理员用户数据
   */
  schoolAdmin: (schoolId: string, overrides: Partial<Prisma.UserCreateInput> = {}) => ({
    username: uniqueUsername('school_admin'),
    password: '$2b$10$TestHashedPassword123456',
    name: '学校管理员',
    pinyin: 'xuexiaoguanliyuan',
    email: uniqueEmail('school_admin'),
    phone: '13800138001',
    role: 'SCHOOL_ADMIN' as const,
    schoolId,
    ...overrides,
  }),

  /**
   * 创建教师用户数据
   */
  teacher: (schoolId: string, overrides: Partial<Prisma.UserCreateInput> = {}) => ({
    username: uniqueUsername('teacher'),
    password: '$2b$10$TestHashedPassword123456',
    name: '张老师',
    pinyin: 'zhanglaoshi',
    email: uniqueEmail('teacher'),
    phone: '13800138002',
    role: 'TEACHER' as const,
    schoolId,
    ...overrides,
  }),

  /**
   * 创建学生用户数据
   */
  student: (schoolId: string, overrides: Partial<Prisma.UserCreateInput> = {}) => ({
    username: uniqueUsername('student'),
    password: '$2b$10$TestHashedPassword123456',
    name: overrides.name || '李学生',
    pinyin: overrides.pinyin || 'lixuesheng',
    email: uniqueEmail('student'),
    phone: '13800138003',
    role: 'STUDENT' as const,
    schoolId,
    ...overrides,
  }),

  /**
   * 批量创建学生数据（用于 Excel 导入测试）
   */
  studentsBatch: (schoolId: string, count: number = 10) => {
    const names = [
      '张三', '李四', '王五', '赵六', '孙七', '周八', '吴九', '郑十',
      '钱一', '冯二', '褚三', '卫四', '蒋五', '沈六', '韩七', '杨八',
    ];
    
    return Array.from({ length: count }).map((_, i) => {
      const name = names[i % names.length] + (i > 15 ? i : '');
      return {
        username: uniqueUsername(`student_${name}`),
        password: '$2b$10$TestHashedPassword123456',
        name,
        pinyin: name.toLowerCase().replace(/\s/g, ''),
        email: uniqueEmail(`student_${i}`),
        phone: `1380013${String(8004 + i).padStart(4, '0')}`,
        role: 'STUDENT' as const,
        schoolId,
      };
    });
  },
};

/**
 * 学校测试数据工厂
 */
export const schoolFactory = {
  /**
   * 创建学校数据
   */
  create: (overrides: Partial<Prisma.SchoolCreateInput> = {}) => ({
    name: `测试学校_${timestamp()}`,
    code: `school_${timestamp()}`,
    logo: 'https://example.com/logo.png',
    banner: 'https://example.com/banner.jpg',
    themeColor: '#2563EB',
    ...overrides,
  }),

  /**
   * 创建多个学校数据
   */
  batch: (count: number = 5) => {
    return Array.from({ length: count }).map((_, i) => ({
      name: `测试学校_${i}_${timestamp()}`,
      code: `school_${i}_${timestamp()}`,
      logo: `https://example.com/logo${i}.png`,
      banner: `https://example.com/banner${i}.jpg`,
      themeColor: ['#2563EB', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6'][i % 5],
    }));
  },
};

/**
 * 班级测试数据工厂
 */
export const classFactory = {
  /**
   * 创建班级数据
   */
  create: (schoolId: string, overrides: Partial<Prisma.ClassCreateInput> = {}) => ({
    name: `电商${timestamp() % 100}班`,
    grade: `${2020 + (timestamp() % 4)}级`,
    schoolId,
    ...overrides,
  }),

  /**
   * 创建多个班级数据
   */
  batch: (schoolId: string, count: number = 5) => {
    const names = ['电商 1 班', '电商 2 班', '跨境电商 1 班', '物流 1 班', '营销 1 班'];
    const grades = ['2020 级', '2021 级', '2022 级', '2023 级', '2024 级'];
    
    return Array.from({ length: count }).map((_, i) => ({
      name: names[i % names.length] + `_${timestamp()}`,
      grade: grades[i % grades.length],
      schoolId,
    }));
  },
};

/**
 * Excel 文件生成工厂（用于导入测试）
 */
export const excelFactory = {
  /**
   * 生成有效的 Excel 数据（二维数组格式）
   */
  createValidData: (count: number = 10) => {
    const header = ['姓名', '用户名', '邮箱', '手机号'];
    const names = ['张三', '李四', '王五', '赵六', '孙七', '周八', '吴九', '郑十', '钱一', '冯二'];
    
    const data = Array.from({ length: count }).map((_, i) => {
      const name = names[i % names.length];
      return [
        name,
        uniqueUsername(name.toLowerCase()),
        uniqueEmail(name.toLowerCase()),
        `1380013${String(8000 + i).padStart(4, '0')}`,
      ];
    });
    
    return [header, ...data];
  },

  /**
   * 生成包含错误的 Excel 数据
   */
  createInvalidData: () => {
    return [
      ['姓名', '用户名', '邮箱', '手机号'],
      ['张三', 'zhangsan', 'zhangsan@test.com', '13800138000'], // 有效
      ['', 'empty', 'empty@test.com', '13900139000'], // 无效：姓名为空
      ['王五', 'wangwu', 'invalid-email', '13700137000'], // 无效：邮箱格式错误
      ['赵六', '', 'zhaoliu@test.com', '13600136000'], // 无效：用户名为空
      ['孙七', 'sunqi', 'sunqi@test.com', 'invalid-phone'], // 无效：手机号格式错误
    ];
  },
};

/**
 * JWT Token 生成工厂（用于测试）
 */
export const tokenFactory = {
  /**
   * 生成有效 Token（需要 jwt 库）
   */
  valid: async (payload: any, secret: string) => {
    const jwt = await import('jsonwebtoken');
    return jwt.sign(payload, secret, { expiresIn: '1h' });
  },

  /**
   * 生成过期 Token
   */
  expired: async (payload: any, secret: string) => {
    const jwt = await import('jsonwebtoken');
    return jwt.sign(payload, secret, { expiresIn: '-1h' });
  },

  /**
   * 生成无效 Token
   */
  invalid: () => {
    return 'invalid.token.here';
  },
};

/**
 * API 请求数据工厂
 */
export const requestFactory = {
  /**
   * 创建注册请求数据
   */
  register: (overrides: any = {}) => ({
    username: uniqueUsername('testuser'),
    password: 'Test@123456',
    name: '测试用户',
    email: uniqueEmail('test'),
    phone: '13800138000',
    role: 'STUDENT',
    schoolId: generateUUID(),
    ...overrides,
  }),

  /**
   * 创建登录请求数据
   */
  login: (username: string, password: string, schoolId?: string) => ({
    username,
    password,
    schoolId: schoolId || 'school_001',
  }),

  /**
   * 创建拼音登录请求数据
   */
  loginByPinyin: (name: string, pinyin: string, schoolId?: string) => ({
    name,
    pinyin,
    schoolId: schoolId || 'school_001',
  }),
};

export default {
  user: userFactory,
  school: schoolFactory,
  class: classFactory,
  excel: excelFactory,
  token: tokenFactory,
  request: requestFactory,
};
