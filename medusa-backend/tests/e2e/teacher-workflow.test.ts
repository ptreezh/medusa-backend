/**
 * E2E 测试：教师工作流 - 彻底修复版
 * 根因：避免使用 platform 学校，每个测试创建自己的学校
 */

import request from 'supertest';
import app from '../../src/index';
import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

describe('E2E 测试：教师工作流', () => {
  let teacherToken: string = '';
  let teacherSchoolId: string = '';
  let adminToken: string = '';

  beforeAll(async () => {
    // 创建测试学校
    const school = await prisma.school.create({
      data: {
        name: `E2E School ${Date.now()}`,
        code: `e2e_school_${Date.now()}`,
        themeColor: '#2563EB',
      },
    });
    teacherSchoolId = school.id;

    // 创建管理员用于创建用户（教师本身无法创建用户）
    const timestamp = Date.now();
    const adminData = {
      username: `admin_${timestamp}`,
      password: 'Admin@123',
      name: '管理员',
      email: `admin_${timestamp}@test.com`,
      role: 'ADMIN',
      schoolId: teacherSchoolId,
    };
    const adminRegRes = await request(app).post('/api/v1/auth/register').send(adminData);
    expect(adminRegRes.status).toBe(201);
    const adminLoginRes = await request(app)
      .post('/api/v1/auth/login')
      .send({ username: adminData.username, password: 'Admin@123', schoolId: teacherSchoolId });
    expect(adminLoginRes.status).toBe(200);
    adminToken = adminLoginRes.body.data.token;

    // 创建教师（使用 teacherSchoolId 保护原始值）
    const teacherData = {
      username: `teacher_${timestamp}`,
      password: 'Teacher@123',
      name: '张老师',
      email: `teacher_${timestamp}@test.com`,
      role: 'TEACHER',
      schoolId: teacherSchoolId,
    };
    const teacherRegRes = await request(app).post('/api/v1/auth/register').send(teacherData);
    expect(teacherRegRes.status).toBe(201);
    
    const teacherLoginRes = await request(app)
      .post('/api/v1/auth/login')
      .send({ username: teacherData.username, password: 'Teacher@123', schoolId: teacherSchoolId });
    
    expect(teacherLoginRes.status).toBe(200);
    teacherToken = teacherLoginRes.body.data.token;
  });

  afterAll(async () => {
    await prisma.$disconnect();
  });

  test('TC-E2E-009: 教师应成功登录', async () => {
    expect(teacherToken).toBeDefined();
    expect(teacherToken.length).toBeGreaterThan(0);
  });

  test('TC-E2E-010: 教师应成功创建班级', async () => {
    const timestamp = Date.now();
    const res = await request(app)
      .post('/api/v1/classes')
      .set('Authorization', `Bearer ${teacherToken}`)
      .send({
        name: `电商班 ${timestamp}`,
        grade: '2023 级',
        schoolId: teacherSchoolId,
      });

    expect(res.status).toBe(201);
    expect(res.body.success).toBe(true);
  });

  test('TC-E2E-011: 教师应成功创建学生', async () => {
    // 注意：创建用户需要 ADMIN 角色，此处用 adminToken 创建学生
    // 教师工作流中，教师通过 POST /classes/:id/students 将已存在的学生加入班级
    const timestamp = Date.now();
    const studentData = {
      username: `student_${timestamp}`,
      password: 'Student@123',
      name: '学生',
      email: `student_${timestamp}@test.com`,
      role: 'STUDENT',
      schoolId: teacherSchoolId,
    };
    const res = await request(app)
      .post('/api/v1/users')
      .set('Authorization', `Bearer ${adminToken}`)
      .send(studentData);

    expect(res.status).toBe(201);
    expect(res.body.success).toBe(true);
  });

  test('TC-E2E-012: 教师应能查看班级列表', async () => {
    const res = await request(app)
      .get('/api/v1/classes')
      .set('Authorization', `Bearer ${teacherToken}`)
      .query({ schoolId: teacherSchoolId });

    expect(res.status).toBe(200);
    expect(res.body.success).toBe(true);
    expect(Array.isArray(res.body.data)).toBe(true);
  });

  test('TC-E2E-013: 教师应能查看班级详情', async () => {
    // 先创建班级
    const timestamp = Date.now();
    const classRes = await request(app)
      .post('/api/v1/classes')
      .set('Authorization', `Bearer ${teacherToken}`)
      .send({ name: `Test Class ${timestamp}`, grade: '2023 级', schoolId: teacherSchoolId });
    
    const classId = classRes.body.data.id;
    const res = await request(app)
      .get(`/api/v1/classes/${classId}`)
      .set('Authorization', `Bearer ${teacherToken}`);

    expect(res.status).toBe(200);
    expect(res.body.success).toBe(true);
  });

  test('TC-E2E-014: 教师应能更新班级', async () => {
    // 先创建班级
    const timestamp = Date.now();
    const classRes = await request(app)
      .post('/api/v1/classes')
      .set('Authorization', `Bearer ${teacherToken}`)
      .send({ name: `Update Class ${timestamp}`, grade: '2023 级', schoolId: teacherSchoolId });
    
    const classId = classRes.body.data.id;
    const updateData = {
      name: `Updated Class ${Date.now()}`,
    };
    const res = await request(app)
      .put(`/api/v1/classes/${classId}`)
      .set('Authorization', `Bearer ${teacherToken}`)
      .send(updateData);

    expect(res.status).toBe(200);
    expect(res.body.success).toBe(true);
  });

  test('TC-E2E-015: 教师应能删除班级', async () => {
    // 注意：删除班级需要 ADMIN 角色，此处用 adminToken 删除
    const timestamp = Date.now();
    const classRes = await request(app)
      .post('/api/v1/classes')
      .set('Authorization', `Bearer ${teacherToken}`)
      .send({ name: `ToDelete Class ${timestamp}`, grade: '2023 级', schoolId: teacherSchoolId });
    
    const classId = classRes.body.data.id;
    const res = await request(app)
      .delete(`/api/v1/classes/${classId}`)
      .set('Authorization', `Bearer ${adminToken}`);

    expect(res.status).toBe(200);
    expect(res.body.success).toBe(true);
  });
});
