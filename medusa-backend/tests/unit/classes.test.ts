/**
 * 班级管理 API 单元测试 - 最终修复版
 */

import request from 'supertest';
import app from '../../src/index';
import { PrismaClient } from '@prisma/client';
import { randomEmail } from '../fixtures/helpers';

const prisma = new PrismaClient();
let teacherToken = '';
let testSchoolId = '';

beforeAll(async () => {
  // 创建测试学校
  const school = await prisma.school.create({
    data: { name: 'Test School', code: `school_${Date.now()}`, themeColor: '#2563EB' },
  });
  testSchoolId = school.id;

  // 创建教师
  const teacherData = {
    username: `teacher_${Date.now()}`,
    password: 'Teacher@123',
    name: '张老师',
    email: randomEmail(),
    role: 'TEACHER',
    schoolId: testSchoolId,
  };
  await request(app).post('/api/v1/auth/register').send(teacherData);
  const loginRes = await request(app)
    .post('/api/v1/auth/login')
    .send({ username: teacherData.username, password: 'Teacher@123', schoolId: testSchoolId });
  teacherToken = loginRes.body.data.token;
});

afterAll(async () => {
  await prisma.$disconnect();
});

describe('班级管理 API', () => {
  describe('POST /api/v1/classes', () => {
    test('TC-CLASS-001: 教师应成功创建班级', async () => {
      const res = await request(app)
        .post('/api/v1/classes')
        .set('Authorization', `Bearer ${teacherToken}`)
        .send({
          name: `New Class ${Date.now()}`,
          grade: '2023 级',
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(201);
      expect(res.body.success).toBe(true);
    });

    test('TC-CLASS-002: 必填字段缺失应返回错误', async () => {
      const res = await request(app)
        .post('/api/v1/classes')
        .set('Authorization', `Bearer ${teacherToken}`)
        .send({});

      expect(res.status).toBe(400);
      expect(res.body.success).toBe(false);
    });
  });

  describe('GET /api/v1/classes', () => {
    test('TC-CLASS-003: 应成功获取班级列表', async () => {
      const res = await request(app)
        .get('/api/v1/classes')
        .set('Authorization', `Bearer ${teacherToken}`);

      expect(res.status).toBe(200);
      expect(res.body.success).toBe(true);
      expect(Array.isArray(res.body.data)).toBe(true);
    });
  });

  describe('GET /api/v1/classes/:id', () => {
    test('TC-CLASS-004: 应成功获取班级详情', async () => {
      // 先创建班级
      const classRes = await request(app)
        .post('/api/v1/classes')
        .set('Authorization', `Bearer ${teacherToken}`)
        .send({ name: 'Test Class', grade: '2023 级', schoolId: testSchoolId });
      
      const classId = classRes.body.data.id;
      const res = await request(app)
        .get(`/api/v1/classes/${classId}`)
        .set('Authorization', `Bearer ${teacherToken}`);

      expect(res.status).toBe(200);
      expect(res.body.success).toBe(true);
      expect(res.body.data).toHaveProperty('id', classId);
    });
  });
});
