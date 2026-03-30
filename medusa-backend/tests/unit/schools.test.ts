/**
 * 学校管理 API 单元测试 - 最终修复版
 */

import request from 'supertest';
import app from '../../src/index';
import { PrismaClient } from '@prisma/client';
import { randomEmail } from '../fixtures/helpers';

const prisma = new PrismaClient();
let adminToken = '';
let testSchoolId = '';

beforeAll(async () => {
  // 创建测试学校
  const school = await prisma.school.create({
    data: { name: 'Test School', code: `school_${Date.now()}`, themeColor: '#2563EB' },
  });
  testSchoolId = school.id;

  // 创建管理员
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

describe('学校管理 API', () => {
  describe('POST /api/v1/schools', () => {
    test('TC-SCHOOL-001: 超级管理员应成功创建学校', async () => {
      const res = await request(app)
        .post('/api/v1/schools')
        .set('Authorization', `Bearer ${adminToken}`)
        .send({
          name: `New School ${Date.now()}`,
          code: `school_${Date.now()}`,
          themeColor: '#2563EB',
        });

      expect(res.status).toBe(201);
      expect(res.body.success).toBe(true);
    });

    test('TC-SCHOOL-002: 必填字段缺失应返回错误', async () => {
      const res = await request(app)
        .post('/api/v1/schools')
        .set('Authorization', `Bearer ${adminToken}`)
        .send({});

      expect(res.status).toBe(400);
      expect(res.body.success).toBe(false);
    });
  });

  describe('GET /api/v1/schools', () => {
    test('TC-SCHOOL-003: 应成功获取学校列表', async () => {
      const res = await request(app)
        .get('/api/v1/schools')
        .set('Authorization', `Bearer ${adminToken}`);

      expect(res.status).toBe(200);
      expect(res.body.success).toBe(true);
      expect(Array.isArray(res.body.data)).toBe(true);
    });
  });

  describe('GET /api/v1/schools/:id', () => {
    test('TC-SCHOOL-004: 应成功获取学校详情', async () => {
      const res = await request(app)
        .get(`/api/v1/schools/${testSchoolId}`)
        .set('Authorization', `Bearer ${adminToken}`);

      expect(res.status).toBe(200);
      expect(res.body.success).toBe(true);
      expect(res.body.data).toHaveProperty('id', testSchoolId);
    });

    test('TC-SCHOOL-005: 学校不存在应返回 404', async () => {
      const fakeId = '00000000-0000-0000-0000-000000000000';
      const res = await request(app)
        .get(`/api/v1/schools/${fakeId}`)
        .set('Authorization', `Bearer ${adminToken}`);

      expect(res.status).toBe(404);
      expect(res.body.success).toBe(false);
    });
  });
});
