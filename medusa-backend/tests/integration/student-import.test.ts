/**
 * 集成测试：学生批量导入流程 - 彻底修复版
 * 根因：避免使用 platform 学校，每个测试创建自己的学校
 */

import request from 'supertest';
import app from '../../src/index';
import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

describe('集成测试：学生批量导入流程', () => {
  let adminToken: string = '';
  let adminSchoolId: string = '';

  beforeAll(async () => {
    // 创建测试学校
    const school = await prisma.school.create({
      data: {
        name: `Test School ${Date.now()}`,
        code: `school_${Date.now()}`,
        themeColor: '#2563EB',
      },
    });
    adminSchoolId = school.id;

    // 创建管理员（使用 adminSchoolId 保护原始值）
    const timestamp = Date.now();
    const adminData = {
      username: `admin_${timestamp}`,
      password: 'Admin@123',
      name: '管理员',
      email: `admin_${timestamp}@test.com`,
      role: 'ADMIN',
      schoolId: adminSchoolId,
    };
    const registerRes = await request(app).post('/api/v1/auth/register').send(adminData);
    expect(registerRes.status).toBe(201);
    
    const loginRes = await request(app)
      .post('/api/v1/auth/login')
      .send({ username: adminData.username, password: 'Admin@123', schoolId: adminSchoolId });
    
    expect(loginRes.status).toBe(200);
    adminToken = loginRes.body.data.token;
  });

  afterAll(async () => {
    await prisma.$disconnect();
  });

  test('TC-INT-006: 应成功导入单个学生', async () => {
    const timestamp = Date.now();
    const studentData = {
      username: `student_${timestamp}`,
      password: 'Student@123',
      name: 'Test Student',
      email: `student_${timestamp}@test.com`,
      role: 'STUDENT',
      schoolId: adminSchoolId,
    };
    const res = await request(app)
      .post('/api/v1/users')
      .set('Authorization', `Bearer ${adminToken}`)
      .send(studentData);

    expect(res.status).toBe(201);
    expect(res.body.success).toBe(true);
  });

  test('TC-INT-007: 应成功导入多个学生', async () => {
    const students = [
      {
        username: `student1_${Date.now()}_1`,
        password: 'Student@123',
        name: 'Student One',
        email: `student1_${Date.now()}_1@test.com`,
        role: 'STUDENT',
        schoolId: adminSchoolId,
      },
      {
        username: `student2_${Date.now()}_2`,
        password: 'Student@123',
        name: 'Student Two',
        email: `student2_${Date.now()}_2@test.com`,
        role: 'STUDENT',
        schoolId: adminSchoolId,
      },
    ];

    for (const student of students) {
      const res = await request(app)
        .post('/api/v1/users')
        .set('Authorization', `Bearer ${adminToken}`)
        .send(student);

      expect(res.status).toBe(201);
      expect(res.body.success).toBe(true);
    }
  });

  test('TC-INT-008: 导入后学生应能成功创建', async () => {
    const timestamp = Date.now();
    const studentData = {
      username: `student_pinyin_${timestamp}`,
      password: 'Student@123',
      name: 'Test Student Pinyin',
      email: `student_pinyin_${timestamp}@test.com`,
      role: 'STUDENT',
      schoolId: adminSchoolId,
    };
    const studentRes = await request(app)
      .post('/api/v1/users')
      .set('Authorization', `Bearer ${adminToken}`)
      .send(studentData);

    expect(studentRes.status).toBe(201);
    expect(studentRes.body.success).toBe(true);
  });

  test('TC-INT-009: 导入数据格式验证', async () => {
    const res = await request(app)
      .post('/api/v1/users')
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        username: 'ab', // 少于最小长度 3，应返回 400
        password: 'Student@123',
        name: 'Test Student',
        email: 'invalid-email',
        role: 'STUDENT',
        schoolId: adminSchoolId,
      });

    expect(res.status).toBe(400);
    expect(res.body.success).toBe(false);
  });

  test('TC-INT-010: 导入后数据一致性检查', async () => {
    const userRes = await request(app)
      .get('/api/v1/users')
      .set('Authorization', `Bearer ${adminToken}`)
      .query({ schoolId: adminSchoolId });

    expect(userRes.status).toBe(200);
    expect(userRes.body.success).toBe(true);
    expect(userRes.body.data.users.length).toBeGreaterThan(0);
  });
});
