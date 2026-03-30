/**
 * 测试辅助函数 - 修复外键约束版本
 */

import { PrismaClient } from '@prisma/client';

// 测试学校缓存
let testSchool: any = null;

/**
 * 获取或创建测试学校
 */
export const getOrCreateTestSchool = async (prisma: PrismaClient) => {
  if (!testSchool) {
    testSchool = await prisma.school.create({
      data: {
        name: `Test School ${Date.now()}`,
        code: `school_${Date.now()}`,
        themeColor: '#2563EB',
      },
    });
  }
  return testSchool;
};

/**
 * 清理测试数据
 */
export const cleanupTestData = async (prisma: PrismaClient) => {
  await prisma.classStudent.deleteMany();
  await prisma.class.deleteMany();
  await prisma.user.deleteMany();
  await prisma.school.deleteMany();
  testSchool = null;
};
