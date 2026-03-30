/**
 * 用户管理 API 单元测试 - 最终修复版
 */

import request from 'supertest';
import app from '../../src/index';
import { PrismaClient } from '@prisma/client';
import { randomEmail, randomUsername } from '../fixtures/helpers';

const prisma = new PrismaClient();
let adminToken = '';
let testSchoolId = '';

beforeAll(async () => {
  // 创建测试学校
  const school = await prisma.school.create({
    data: { name: 'Test School', code: `school_${Date.now()}`, themeColor: '#2563EB' },
  });
  testSchoolId = school.id;

  // 创建管理员（使用固定的 school_001）
  const adminData = {
    username: `admin_${Date.now()}`,
    password: 'Admin@123',
    name: '管理员',
    email: randomEmail(),
    role: 'ADMIN',
    schoolId: testSchoolId,
  };
  await request(app).post('/api/v1/auth/register').send(adminData);
  const loginRes = await request(app)
    .post('/api/v1/auth/login')
    .send({ username: adminData.username, password: 'Admin@123', schoolId: testSchoolId });
  adminToken = loginRes.body.data.token;
});

afterAll(async () => {
  await prisma.$disconnect();
});

describe('用户管理 API', () => {
  describe('GET /api/v1/users', () => {
    test('TC-USER-001: 应成功获取用户列表', async () => {
      const res = await request(app)
        .get('/api/v1/users')
        .set('Authorization', `Bearer ${adminToken}`);

      expect(res.status).toBe(200);
      expect(res.body.success).toBe(true);
      expect(res.body.data).toHaveProperty('users');
    });
  });

  describe('POST /api/v1/users', () => {
    test('TC-USER-002: 管理员应成功创建学生用户', async () => {
      const res = await request(app)
        .post('/api/v1/users')
        .set('Authorization', `Bearer ${adminToken}`)
        .send({
          username: randomUsername('student'),
          password: 'Student@123',
          name: '新学生',
          email: randomEmail(),
          role: 'STUDENT',
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(201);
      expect(res.body.success).toBe(true);
    });

    test('TC-USER-003: 必填字段缺失应返回错误', async () => {
      const res = await request(app)
        .post('/api/v1/users')
        .set('Authorization', `Bearer ${adminToken}`)
        .send({});

      expect(res.status).toBe(400);
      expect(res.body.success).toBe(false);
    });
  });
});
