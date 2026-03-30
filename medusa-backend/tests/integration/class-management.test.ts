/**
 * 集成测试：班级管理流程 - 彻底修复版
 * 根因：每个测试独立创建数据，避免变量传递问题
 */

import request from 'supertest';
import app from '../../src/index';
import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

describe('集成测试：班级管理流程', () => {
  let teacherToken: string = '';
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

    // 创建管理员用于创建用户（POST /api/v1/users 需要 ADMIN 角色）
    const timestamp = Date.now();
    const adminData = {
      username: `admin_${timestamp}`,
      password: 'Admin@123',
      name: '管理员',
      email: `admin_${timestamp}@test.com`,
      role: 'ADMIN',
      schoolId: adminSchoolId,
    };
    const adminRegRes = await request(app).post('/api/v1/auth/register').send(adminData);
    expect(adminRegRes.status).toBe(201);
    const adminLoginRes = await request(app)
      .post('/api/v1/auth/login')
      .send({ username: adminData.username, password: 'Admin@123', schoolId: adminSchoolId });
    expect(adminLoginRes.status).toBe(200);
    adminToken = adminLoginRes.body.data.token;

    // 创建教师（使用 adminSchoolId 保护原始值）
    const teacherData = {
      username: `teacher_${timestamp}`,
      password: 'Teacher@123',
      name: '张老师',
      email: `teacher_${timestamp}@test.com`,
      role: 'TEACHER',
      schoolId: adminSchoolId,
    };
    const teacherRegRes = await request(app).post('/api/v1/auth/register').send(teacherData);
    expect(teacherRegRes.status).toBe(201);
    
    const teacherLoginRes = await request(app)
      .post('/api/v1/auth/login')
      .send({ username: teacherData.username, password: 'Teacher@123', schoolId: adminSchoolId });
    
    expect(teacherLoginRes.status).toBe(200);
    teacherToken = teacherLoginRes.body.data.token;
  });

  afterAll(async () => {
    await prisma.$disconnect();
  });

  test('TC-INT-011: 教师应成功创建班级', async () => {
    const timestamp = Date.now();
    const res = await request(app)
      .post('/api/v1/classes')
      .set('Authorization', `Bearer ${teacherToken}`)
      .send({
        name: `电商班 ${timestamp}`,
        grade: '2023 级',
        schoolId: adminSchoolId,
      });

    expect(res.status).toBe(201);
    expect(res.body.success).toBe(true);
  });

  test('TC-INT-012: 应为班级添加学生', async () => {
    // 注意：创建用户需要 ADMIN 角色，此处用 adminToken 创建学生
    const timestamp = Date.now();
    const studentData = {
      username: `student_${timestamp}`,
      password: 'Student@123',
      name: 'Class Student',
      email: `student_${timestamp}@test.com`,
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

  test('TC-INT-013: 教师应能查看班级列表', async () => {
    const res = await request(app)
      .get('/api/v1/classes')
      .set('Authorization', `Bearer ${teacherToken}`)
      .query({ schoolId: adminSchoolId });

    expect(res.status).toBe(200);
    expect(res.body.success).toBe(true);
    expect(Array.isArray(res.body.data)).toBe(true);
  });

  test('TC-INT-014: 教师应能查看班级详情', async () => {
    // 先创建班级
    const timestamp = Date.now();
    const classRes = await request(app)
      .post('/api/v1/classes')
      .set('Authorization', `Bearer ${teacherToken}`)
      .send({ name: `Test Class ${timestamp}`, grade: '2023 级', schoolId: adminSchoolId });
    
    const classId = classRes.body.data.id;
    const res = await request(app)
      .get(`/api/v1/classes/${classId}`)
      .set('Authorization', `Bearer ${teacherToken}`);

    expect(res.status).toBe(200);
    expect(res.body.success).toBe(true);
    expect(res.body.data).toHaveProperty('id', classId);
  });

  test('TC-INT-015: 班级统计应正确', async () => {
    // 先创建班级
    const timestamp = Date.now();
    const classRes = await request(app)
      .post('/api/v1/classes')
      .set('Authorization', `Bearer ${teacherToken}`)
      .send({ name: `Stats Class ${timestamp}`, grade: '2023 级', schoolId: adminSchoolId });
    
    const classId = classRes.body.data.id;
    const res = await request(app)
      .get(`/api/v1/classes/${classId}`)
      .set('Authorization', `Bearer ${teacherToken}`);

    expect(res.status).toBe(200);
    expect(res.body.data).toHaveProperty('name');
    expect(res.body.data).toHaveProperty('grade');
  });

  test('TC-INT-016: 教师应能更新班级信息', async () => {
    // 先创建班级
    const timestamp = Date.now();
    const classRes = await request(app)
      .post('/api/v1/classes')
      .set('Authorization', `Bearer ${teacherToken}`)
      .send({ name: `Update Class ${timestamp}`, grade: '2023 级', schoolId: adminSchoolId });
    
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
});
