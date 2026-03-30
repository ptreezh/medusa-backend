/**
 * 集成测试：学校入驻流程 - 彻底修复版
 * 根因：避免使用 platform 学校，每个测试创建自己的学校
 */

import request from 'supertest';
import app from '../../src/index';
import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

describe('集成测试：学校入驻流程', () => {
  let adminToken: string = '';
  let schoolId: string = '';

  beforeAll(async () => {
    // 创建测试学校（不使用 platform）
    const school = await prisma.school.create({
      data: {
        name: `Test School ${Date.now()}`,
        code: `school_${Date.now()}`,
        themeColor: '#2563EB',
      },
    });
    schoolId = school.id;

    // 创建学校管理员（使用实际创建的学校 ID）
    const timestamp = Date.now();
    const adminData = {
      username: `admin_${timestamp}`,
      password: 'Admin@123',
      name: '管理员',
      email: `admin_${timestamp}@test.com`,
      role: 'ADMIN',
      schoolId,
    };
    
    const registerRes = await request(app).post('/api/v1/auth/register').send(adminData);
    expect(registerRes.status).toBe(201);
    
    const loginRes = await request(app)
      .post('/api/v1/auth/login')
      .send({ username: adminData.username, password: 'Admin@123', schoolId });
    
    expect(loginRes.status).toBe(200);
    expect(loginRes.body.data).toHaveProperty('token');
    adminToken = loginRes.body.data.token;
  });

  afterAll(async () => {
    await prisma.$disconnect();
  });

  test('TC-INT-001: 超级管理员应成功创建学校', async () => {
    const timestamp = Date.now();
    const res = await request(app)
      .post('/api/v1/schools')
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        name: `测试学校 ${timestamp}`,
        code: `school_code_${timestamp}`,
        themeColor: '#2563EB',
      });

    expect(res.status).toBe(201);
    expect(res.body.success).toBe(true);
    expect(res.body.data).toHaveProperty('id');
  });

  test('TC-INT-002: 应为学校创建管理员账号', async () => {
    const timestamp = Date.now();
    const adminData = {
      username: `school_admin_${timestamp}`,
      password: 'SchoolAdmin@123',
      name: '学校管理员',
      email: `school_admin_${timestamp}@test.com`,
      role: 'SCHOOL_ADMIN',
      schoolId,
    };
    const res = await request(app)
      .post('/api/v1/users')
      .set('Authorization', `Bearer ${adminToken}`)
      .send(adminData);

    expect(res.status).toBe(201);
    expect(res.body.success).toBe(true);
  });

  test('TC-INT-003: 应成功创建班级', async () => {
    const timestamp = Date.now();
    const res = await request(app)
      .post('/api/v1/classes')
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        name: `电商${timestamp}班`,
        grade: '2023 级',
        schoolId,
      });

    expect(res.status).toBe(201);
    expect(res.body.success).toBe(true);
  });

  test('TC-INT-004: 应为班级创建教师账号', async () => {
    const timestamp = Date.now();
    const teacherData = {
      username: `teacher_${timestamp}`,
      password: 'Teacher@123',
      name: '张老师',
      email: `teacher_${timestamp}@test.com`,
      role: 'TEACHER',
      schoolId,
    };
    const res = await request(app)
      .post('/api/v1/users')
      .set('Authorization', `Bearer ${adminToken}`)
      .send(teacherData);

    expect(res.status).toBe(201);
    expect(res.body.success).toBe(true);
  });

  test('TC-INT-005: 学校入驻后数据应一致性检查', async () => {
    // 检查学校是否存在
    const schoolRes = await request(app)
      .get(`/api/v1/schools/${schoolId}`)
      .set('Authorization', `Bearer ${adminToken}`);

    expect(schoolRes.status).toBe(200);
    expect(schoolRes.body.data.id).toBe(schoolId);

    // 检查班级数量
    const classRes = await request(app)
      .get('/api/v1/classes')
      .set('Authorization', `Bearer ${adminToken}`)
      .query({ schoolId });

    expect(classRes.body.data.length).toBeGreaterThanOrEqual(1);
  });
});
