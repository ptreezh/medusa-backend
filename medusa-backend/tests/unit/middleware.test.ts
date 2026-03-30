/**
 * 中间件 API 单元测试 - 最终修复版
 */

import request from 'supertest';
import app from '../../src/index';
import { PrismaClient } from '@prisma/client';
import { randomEmail } from '../fixtures/helpers';

const prisma = new PrismaClient();
let adminToken = '';
let studentToken = '';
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
  const adminLoginRes = await request(app)
    .post('/api/v1/auth/login')
    .send({ username: adminData.username, password: 'Admin@123', schoolId: testSchoolId });
  adminToken = adminLoginRes.body.data.token;

  // 创建学生
  const studentData = {
    username: `student_${Date.now()}`,
    password: 'Student@123',
    name: '学生',
    email: randomEmail(),
    role: 'STUDENT',
    schoolId: testSchoolId,
  };
  await request(app).post('/api/v1/auth/register').send(studentData);
  const studentLoginRes = await request(app)
    .post('/api/v1/auth/login')
    .send({ username: studentData.username, password: 'Student@123', schoolId: testSchoolId });
  studentToken = studentLoginRes.body.data.token;
});

afterAll(async () => {
  await prisma.$disconnect();
});

describe('中间件 API', () => {
  describe('JWT Token 验证', () => {
    test('TC-MW-001: 有效 Token 应通过验证', async () => {
      const res = await request(app)
        .get('/api/v1/schools')
        .set('Authorization', `Bearer ${adminToken}`);

      expect(res.status).toBe(200);
      expect(res.body.success).toBe(true);
    });

    test('TC-MW-002: 缺失 Token 应返回 401', async () => {
      const res = await request(app).get('/api/v1/schools');

      expect(res.status).toBe(401);
      expect(res.body.success).toBe(false);
    });

    test('TC-MW-003: 无效 Token 应返回 403', async () => {
      const res = await request(app)
        .get('/api/v1/schools')
        .set('Authorization', 'Bearer invalid.token.here');

      expect(res.status).toBe(403);
      expect(res.body.success).toBe(false);
    });
  });

  describe('RBAC 权限验证', () => {
    test('TC-MW-004: 教师应能创建班级', async () => {
      // 先创建教师
      const teacherData = {
        username: `teacher_${Date.now()}`,
        password: 'Teacher@123',
        name: '教师',
        email: randomEmail(),
        role: 'TEACHER',
        schoolId: testSchoolId,
      };
      await request(app).post('/api/v1/auth/register').send(teacherData);
      const teacherLoginRes = await request(app)
        .post('/api/v1/auth/login')
        .send({ username: teacherData.username, password: 'Teacher@123', schoolId: testSchoolId });
      const teacherToken = teacherLoginRes.body.data.token;

      const res = await request(app)
        .post('/api/v1/classes')
        .set('Authorization', `Bearer ${teacherToken}`)
        .send({
          name: 'Test Class',
          grade: '2023 级',
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(201);
      expect(res.body.success).toBe(true);
    });

    test('TC-MW-005: 学生创建班级应返回 403', async () => {
      const res = await request(app)
        .post('/api/v1/classes')
        .set('Authorization', `Bearer ${studentToken}`)
        .send({
          name: 'Test Class',
          grade: '2023 级',
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(403);
      expect(res.body.success).toBe(false);
    });
  });
});
