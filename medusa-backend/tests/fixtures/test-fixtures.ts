/**
 * 通用测试辅助函数 - 用于所有单元测试
 */

import { PrismaClient } from '@prisma/client';

export const prisma = new PrismaClient();

// 测试数据缓存
let testSchool: any = null;
let testClass: any = null;

/**
 * 获取或创建测试学校
 */
export const getTestSchool = async () => {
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
 * 获取或创建测试班级（需要 schoolId）
 */
export const getTestClass = async (schoolId: string) => {
  if (!testClass) {
    testClass = await prisma.class.create({
      data: {
        name: `Test Class ${Date.now()}`,
        grade: '2023 级',
        schoolId,
      },
    });
  }
  return testClass;
};

/**
 * 清理测试数据
 */
export const cleanupTestData = async () => {
  await prisma.classStudent.deleteMany();
  await prisma.class.deleteMany();
  await prisma.user.deleteMany();
  await prisma.school.deleteMany();
  testSchool = null;
  testClass = null;
};

/**
 * 重新初始化测试数据
 */
export const reinitializeTestData = async () => {
  await cleanupTestData();
  return await getTestSchool();
};
