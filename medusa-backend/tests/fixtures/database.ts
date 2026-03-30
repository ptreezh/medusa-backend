/**
 * 测试数据库辅助函数
 */

import { PrismaClient } from '@prisma/client';

// 创建测试专用的 Prisma 实例
const prisma = new PrismaClient();

/**
 * 清理数据库中的所有数据
 */
export async function cleanupDatabase() {
  // 按顺序删除（考虑外键约束）
  await prisma.classStudent.deleteMany();
  await prisma.class.deleteMany();
  await prisma.user.deleteMany();
  await prisma.school.deleteMany();
}

/**
 * 创建测试数据库 Schema
 */
export async function setupTestSchema() {
  // Prisma 会自动处理 schema 创建
  // 这里只需要确保连接正常
  try {
    await prisma.$connect();
    await prisma.school.count();
    console.log('Database connection successful');
  } catch (error) {
    console.error('Database connection failed:', error);
    throw error;
  }
}

/**
 * 关闭数据库连接
 */
export async function teardownDatabase() {
  await prisma.$disconnect();
}

/**
 * 在每个测试后清理数据
 */
export async function afterEachCleanup() {
  try {
    await cleanupDatabase();
  } catch (error) {
    console.error('Cleanup failed:', error);
  }
}

export default {
  cleanupDatabase,
  setupTestSchema,
  teardownDatabase,
  afterEachCleanup,
};
