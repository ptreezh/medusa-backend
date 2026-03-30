/**
 * 性能测试：边界条件
 * 测试系统的边界条件和极限
 */

import request from 'supertest';
import app from '../../src/index';
import { PrismaClient } from '@prisma/client';
import { randomEmail } from '../fixtures/helpers';

const prisma = new PrismaClient();

describe('性能测试：边界条件', () => {
  let adminToken: string = '';
  let schoolId: string = '';

  beforeAll(async () => {
    // 创建测试学校和管理员
    const school = await prisma.school.create({
      data: { name: 'Perf School', code: `perf_school_${Date.now()}`, themeColor: '#2563EB' },
    });
    schoolId = school.id;

    const adminData = {
      username: `perf_admin_${Date.now()}`,
      password: 'Admin@123',
      name: '管理员',
      email: randomEmail(),
      role: 'ADMIN',
      schoolId,
    };
    await request(app).post('/api/v1/auth/register').send(adminData);
    const loginRes = await request(app)
      .post('/api/v1/auth/login')
      .send({ username: adminData.username, password: 'Admin@123', schoolId });
    adminToken = loginRes.body.data.token;
  });

  afterAll(async () => {
    await prisma.$disconnect();
  });

  test('TC-PERF-001: 用户名长度边界测试', async () => {
    const ts = Date.now();
    // 最小长度 (3 字符): ts=13 + _ + abc = 17 chars
    const res1 = await request(app)
      .post('/api/v1/auth/register')
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        username: `p001_${ts}_abc`,
        password: 'Test@123456',
        name: 'Test User',
        email: randomEmail(),
        role: 'STUDENT',
        schoolId,
      });
    expect(res1.status).toBe(201);

    // 最大长度 (50 字符): p001_ = 5 + ts=13 + _ + a*31 = 50 chars
    const res2 = await request(app)
      .post('/api/v1/auth/register')
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        username: `p001_${ts}_${'a'.repeat(31)}`,
        password: 'Test@123456',
        name: 'Test User',
        email: randomEmail(),
        role: 'STUDENT',
        schoolId,
      });
    expect(res2.status).toBe(201);

    // 超过最大长度: p001x_ = 6 + ts=13 + _ + a*31 = 51 > 50
    const res3 = await request(app)
      .post('/api/v1/auth/register')
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        username: `p001x_${ts}_${'a'.repeat(31)}`,
        password: 'Test@123456',
        name: 'Test User',
        email: randomEmail(),
        role: 'STUDENT',
        schoolId,
      });
    expect(res3.status).toBe(400);
  });

  test('TC-PERF-002: 密码长度边界测试', async () => {
    const ts = Date.now();
    // 最小长度 (6 字符)
    const res1 = await request(app)
      .post('/api/v1/auth/register')
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        username: `p002_${ts}_user`,
        password: '123456',
        name: 'Test User',
        email: randomEmail(),
        role: 'STUDENT',
        schoolId,
      });
    expect(res1.status).toBe(201);

    // 小于最小长度
    const res2 = await request(app)
      .post('/api/v1/auth/register')
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        username: `p002_${ts}_user`,
        password: '12345',
        name: 'Test User',
        email: randomEmail(),
        role: 'STUDENT',
        schoolId,
      });
    expect(res2.status).toBe(400);
  });

  test('TC-PERF-003: 分页边界测试', async () => {
    // 第 1 页
    const res1 = await request(app)
      .get('/api/v1/users')
      .set('Authorization', `Bearer ${adminToken}`)
      .query({ page: 1, limit: 20 });
    expect(res1.status).toBe(200);

    // 空页
    const res2 = await request(app)
      .get('/api/v1/users')
      .set('Authorization', `Bearer ${adminToken}`)
      .query({ page: 9999, limit: 20 });
    expect(res2.status).toBe(200);
    expect(res2.body.data.users).toHaveLength(0);
  });

  test('TC-PERF-004: 并发请求测试', async () => {
    const promises = [];
    for (let i = 0; i < 10; i++) {
      promises.push(
        request(app)
          .get('/api/v1/users')
          .set('Authorization', `Bearer ${adminToken}`)
      );
    }

    const results = await Promise.all(promises);
    results.forEach(res => {
      expect(res.status).toBe(200);
    });
  });

  test('TC-PERF-005: 大量数据查询性能', async () => {
    // 创建 100 个用户
    const createUserPromises = [];
    for (let i = 0; i < 100; i++) {
      createUserPromises.push(
        request(app)
          .post('/api/v1/users')
          .set('Authorization', `Bearer ${adminToken}`)
          .send({
            username: `p005_${Date.now()}_user_${i}`,
            password: 'Test@123456',
            name: `User ${i}`,
            email: randomEmail(),
            role: 'STUDENT',
            schoolId,
          })
      );
    }
    await Promise.all(createUserPromises);

    // 查询所有用户
    const startTime = Date.now();
    const res = await request(app)
      .get('/api/v1/users')
      .set('Authorization', `Bearer ${adminToken}`)
      .query({ schoolId, limit: 100 });
    const endTime = Date.now();

    expect(res.status).toBe(200);
    expect(endTime - startTime).toBeLessThan(1000); // 1 秒内完成
  });
});
