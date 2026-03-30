/**
 * E2E 测试：管理员工作流 - 彻底修复版
 * 根因：避免使用 platform 学校，每个测试创建自己的学校
 */

import request from 'supertest';
import app from '../../src/index';
import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

describe('E2E 测试：管理员工作流', () => {
  let adminToken: string = '';
  let schoolId: string = '';
  // 保存管理员所属学校ID（不受TC-E2E-002覆盖）
  let adminSchoolId: string = '';

  beforeAll(async () => {
    // 创建测试学校（不使用 platform）
    const school = await prisma.school.create({
      data: {
        name: `E2E School ${Date.now()}`,
        code: `e2e_school_${Date.now()}`,
        themeColor: '#2563EB',
      },
    });
    schoolId = school.id;
    adminSchoolId = school.id;

    // 创建学校管理员（使用实际创建的学校 ID）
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

  test('TC-E2E-001: 管理员应成功登录', async () => {
    expect(adminToken).toBeDefined();
    expect(adminToken.length).toBeGreaterThan(0);
  });

  test('TC-E2E-002: 管理员应成功创建学校', async () => {
    const timestamp = Date.now();
    const res = await request(app)
      .post('/api/v1/schools')
      .set('Authorization', `Bearer ${adminToken}`)
      .send({
        name: `E2E 测试学校 ${timestamp}`,
        code: `e2e_code_${timestamp}`,
        themeColor: '#2563EB',
      });

    expect(res.status).toBe(201);
    expect(res.body.success).toBe(true);
    expect(res.body.data).toHaveProperty('id');
    schoolId = res.body.data.id;
  });

  test('TC-E2E-003: 管理员应成功创建学校管理员', async () => {
    const timestamp = Date.now();
    const adminData = {
      username: `school_admin_${timestamp}`,
      password: 'SchoolAdmin@123',
      name: '学校管理员',
      email: `school_admin_${timestamp}@test.com`,
      role: 'SCHOOL_ADMIN',
      schoolId: adminSchoolId,
    };
    const res = await request(app)
      .post('/api/v1/users')
      .set('Authorization', `Bearer ${adminToken}`)
      .send(adminData);

    expect(res.status).toBe(201);
    expect(res.body.success).toBe(true);
  });

  test('TC-E2E-004: 管理员应成功创建教师', async () => {
    const timestamp = Date.now();
    const teacherData = {
      username: `teacher_${timestamp}`,
      password: 'Teacher@123',
      name: '张老师',
      email: `teacher_${timestamp}@test.com`,
      role: 'TEACHER',
      schoolId: adminSchoolId,
    };
    const res = await request(app)
      .post('/api/v1/users')
      .set('Authorization', `Bearer ${adminToken}`)
      .send(teacherData);

    expect(res.status).toBe(201);
    expect(res.body.success).toBe(true);
  });

  test('TC-E2E-005: 管理员应成功创建学生', async () => {
    const timestamp = Date.now();
    const studentData = {
      username: `student_${timestamp}`,
      password: 'Student@123',
      name: '学生',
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

  test('TC-E2E-006: 管理员应能查看所有用户', async () => {
    const res = await request(app)
      .get('/api/v1/users')
      .set('Authorization', `Bearer ${adminToken}`)
      .query({ schoolId: adminSchoolId });

    expect(res.status).toBe(200);
    expect(res.body.success).toBe(true);
    expect(res.body.data.users.length).toBeGreaterThan(0);
  });

  test('TC-E2E-007: 管理员应能查看学校统计', async () => {
    const res = await request(app)
      .get(`/api/v1/schools/${schoolId}`)
      .set('Authorization', `Bearer ${adminToken}`);

    expect(res.status).toBe(200);
    expect(res.body.data).toHaveProperty('_count');
  });

  test('TC-E2E-008: 管理员应能删除学校', async () => {
    const res = await request(app)
      .delete(`/api/v1/schools/${schoolId}`)
      .set('Authorization', `Bearer ${adminToken}`);

    expect(res.status).toBe(200);
    expect(res.body.success).toBe(true);
  });
});
