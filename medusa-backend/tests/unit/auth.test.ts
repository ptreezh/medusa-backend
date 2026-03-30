/**
 * ?? API ?¤¸?? - ³Ì?ª©
 */

import request from 'supertest';
import app from '../../src/index';
import { PrismaClient } from '@prisma/client';
import { randomEmail, randomUsername } from '../fixtures/helpers';

const prisma = new PrismaClient();
let testSchoolId = '';

beforeAll(async () => {
  const school = await prisma.school.create({
    data: { name: 'Test School', code: `school_${Date.now()}`, themeColor: '#2563EB' },
  });
  testSchoolId = school.id;
});

afterAll(async () => {
  await prisma.$disconnect();
});

describe('?? API', () => {
  describe('POST /api/v1/auth/register', () => {
    test('TC-AUTH-001: ?¦¨¥\ª`?·s¥Î‹ü', async () => {
      const res = await request(app)
        .post('/api/v1/auth/register')
        .send({
          username: randomUsername('testuser'),
          password: 'Test@123456',
          name: 'Test User',
          email: randomEmail(),
          role: 'STUDENT',
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(201);
      expect(res.body.success).toBe(true);
    });

    test('TC-AUTH-002: ±K?‹ë«×¤£¨¬?ªð¦^??', async () => {
      const res = await request(app)
        .post('/api/v1/auth/register')
        .send({
          username: randomUsername('shortpwd'),
          password: '123',
          name: 'Test User',
          email: randomEmail(),
          role: 'STUDENT',
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(400);
      expect(res.body.success).toBe(false);
    });

    test('TC-AUTH-003: ¨¤¦â¤£¦Xªk?ªð¦^??', async () => {
      const res = await request(app)
        .post('/api/v1/auth/register')
        .send({
          username: randomUsername('invalidrole'),
          password: 'Test@123456',
          name: 'Test User',
          email: randomEmail(),
          role: 'INVALID_ROLE',
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(400);
      expect(res.body.success).toBe(false);
    });

    test('TC-AUTH-004: ¥²¶ñ¦r¬q¯Ê¥¢?ªð¦^??', async () => {
      const res = await request(app)
        .post('/api/v1/auth/register')
        .send({
          username: randomUsername('nopassword'),
          name: 'Test User',
          email: randomEmail(),
          role: 'STUDENT',
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(400);
      expect(res.body.success).toBe(false);
    });
  });

  describe('POST /api/v1/auth/login', () => {
    let testUsername = '';
    let testPassword = 'Test@123456';

    beforeEach(async () => {
      testUsername = randomUsername('logintest');
      await request(app)
        .post('/api/v1/auth/register')
        .send({
          username: testUsername,
          password: testPassword,
          name: 'Test User',
          email: randomEmail(),
          role: 'STUDENT',
          schoolId: testSchoolId,
        });
    });

    test('TC-AUTH-005: ?¦¨¥\µn?¦}ªð¦^ Token', async () => {
      const res = await request(app)
        .post('/api/v1/auth/login')
        .send({
          username: testUsername,
          password: testPassword,
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(200);
      expect(res.body.success).toBe(true);
      expect(res.body.data).toHaveProperty('token');
    });

    test('TC-AUTH-006: ±K????ªð¦^??', async () => {
      const res = await request(app)
        .post('/api/v1/auth/login')
        .send({
          username: testUsername,
          password: 'WrongPassword',
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(401);
      expect(res.body.success).toBe(false);
    });

    test('TC-AUTH-007: ¥Î‹ü¤£¦s¦b?ªð¦^??', async () => {
      const res = await request(app)
        .post('/api/v1/auth/login')
        .send({
          username: 'nonexistent_user',
          password: 'SomePassword',
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(401);
      expect(res.body.success).toBe(false);
    });
  });

  describe('POST /api/v1/auth/login-by-pinyin', () => {
    const testName = 'Zhang San';
    const testPinyin = 'zhangsan';

    beforeEach(async () => {
      await request(app)
        .post('/api/v1/auth/register')
        .send({
          username: randomUsername('pinyin'),
          password: 'Test@123456',
          name: testName,
          pinyin: testPinyin,
          email: randomEmail(),
          role: 'STUDENT',
          schoolId: testSchoolId,
        });
    });

    test('TC-AUTH-008: ‰a¥Í?¦¨¥\³q?«÷­µµn?', async () => {
      const res = await request(app)
        .post('/api/v1/auth/login-by-pinyin')
        .send({
          name: testName,
          pinyin: testPinyin,
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(200);
      expect(res.body.success).toBe(true);
    });

    test('TC-AUTH-009: ©m¦W¤£¤Ç°t?ªð¦^??', async () => {
      const res = await request(app)
        .post('/api/v1/auth/login-by-pinyin')
        .send({
          name: 'Li Si',
          pinyin: testPinyin,
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(401);
      expect(res.body.success).toBe(false);
    });

    test('TC-AUTH-010: «÷­µ¤£¤Ç°t?ªð¦^??', async () => {
      const res = await request(app)
        .post('/api/v1/auth/login-by-pinyin')
        .send({
          name: testName,
          pinyin: 'lisi',
          schoolId: testSchoolId,
        });

      expect(res.status).toBe(401);
      expect(res.body.success).toBe(false);
    });
  });
});
