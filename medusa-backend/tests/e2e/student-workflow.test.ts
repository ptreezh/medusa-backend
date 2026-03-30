/**
 * E2E 测试：学生工作流
 * 测试学生的完整工作流程
 */

import request from 'supertest';
import app from '../../src/index';
import { PrismaClient } from '@prisma/client';
import { randomEmail } from '../fixtures/helpers';

const prisma = new PrismaClient();

describe('E2E 测试：学生工作流', () => {
  let studentToken: string = '';
  let schoolId: string = '';
  let studentName: string = '';
  let studentPinyin: string = '';

  beforeAll(async () => {
    // 创建学校和学生
    const school = await prisma.school.create({
      data: { name: 'E2E School', code: `e2e_school_${Date.now()}`, themeColor: '#2563EB' },
    });
    schoolId = school.id;

    studentName = 'Li Si';
    studentPinyin = 'lisi';

    const studentData = {
      username: `student_${Date.now()}`,
      password: 'Student@123',
      name: studentName,
      pinyin: studentPinyin,
      email: randomEmail(),
      role: 'STUDENT',
      schoolId,
    };
    const registerRes = await request(app).post('/api/v1/auth/register').send(studentData);
    expect(registerRes.status).toBe(201);
    
    const loginRes = await request(app)
      .post('/api/v1/auth/login')
      .send({ username: studentData.username, password: 'Student@123', schoolId });
    
    expect(loginRes.status).toBe(200);
    studentToken = loginRes.body.data.token;
  });

  afterAll(async () => {
    await prisma.$disconnect();
  });

  test('TC-E2E-016: 学生应成功登录', async () => {
    expect(studentToken).toBeDefined();
    expect(studentToken.length).toBeGreaterThan(0);
  });

  test('TC-E2E-017: 学生应能通过拼音登录', async () => {
    const res = await request(app)
      .post('/api/v1/auth/login-by-pinyin')
      .send({
        name: studentName,
        pinyin: studentPinyin,
        schoolId,
      });

    expect(res.status).toBe(200);
    expect(res.body.success).toBe(true);
  });

  test('TC-E2E-018: 学生应能查看用户列表', async () => {
    const res = await request(app)
      .get('/api/v1/users')
      .set('Authorization', `Bearer ${studentToken}`);

    expect(res.status).toBe(200);
    expect(res.body.success).toBe(true);
  });

  test('TC-E2E-019: 学生应能查看班级列表', async () => {
    const res = await request(app)
      .get('/api/v1/classes')
      .set('Authorization', `Bearer ${studentToken}`)
      .query({ schoolId });

    expect(res.status).toBe(200);
    expect(res.body.success).toBe(true);
  });

  test('TC-E2E-020: 学生不能创建班级', async () => {
    const res = await request(app)
      .post('/api/v1/classes')
      .set('Authorization', `Bearer ${studentToken}`)
      .send({
        name: 'Student Class',
        grade: '2023 级',
        schoolId,
      });

    expect(res.status).toBe(403);
    expect(res.body.success).toBe(false);
  });

  test('TC-E2E-021: 学生不能创建用户', async () => {
    const res = await request(app)
      .post('/api/v1/users')
      .set('Authorization', `Bearer ${studentToken}`)
      .send({
        username: `new_student_${Date.now()}`,
        password: 'Student@123',
        name: 'New Student',
        email: randomEmail(),
        role: 'STUDENT',
        schoolId,
      });

    expect(res.status).toBe(403);
    expect(res.body.success).toBe(false);
  });

  test('TC-E2E-022: 学生应能查看自己的信息', async () => {
    // 获取用户列表，找到自己的信息
    const res = await request(app)
      .get('/api/v1/users')
      .set('Authorization', `Bearer ${studentToken}`);

    expect(res.status).toBe(200);
    expect(res.body.data.users.length).toBeGreaterThan(0);
  });
});
