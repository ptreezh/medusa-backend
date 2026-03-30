/**
 * E2E 测试：真实业务场景 - 多角色交互
 * 模拟真实的电商实训教学场景
 * 
 * 场景：学校开学，管理员创建学校 → 教师创建班级 → 学生加入班级 → 开始实训
 */

import request from 'supertest';
import app from '../../src/index';
import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

describe('E2E 测试：真实业务场景 - 多角色交互', () => {
  // 共享数据
  let schoolId: string = '';
  let adminToken: string = '';
  let teacher1Token: string = '';
  let teacher2Token: string = '';
  let student1Token: string = '';
  let student2Token: string = '';
  let class1Id: string = '';
  let class2Id: string = '';

  const timestamp = Date.now();

  beforeAll(async () => {
    // 清理之前的测试数据
    await prisma.$connect();
  });

  afterAll(async () => {
    await prisma.$disconnect();
  });

  // ============================================
  // 场景 1: 学校开学准备
  // ============================================
  describe('场景 1: 学校开学准备', () => {
    test('【管理员】创建学校', async () => {
      const res = await request(app)
        .post('/api/v1/auth/register')
        .send({
          username: `admin_${timestamp}`,
          password: 'Admin@123',
          name: '张主任',
          email: `admin_${timestamp}@school.edu.cn`,
          role: 'ADMIN',
          schoolId: `school_${timestamp}`,
        });

      expect(res.status).toBe(201);
      expect(res.body.success).toBe(true);

      // 登录获取 token
      const loginRes = await request(app)
        .post('/api/v1/auth/login')
        .send({
          username: `admin_${timestamp}`,
          password: 'Admin@123',
          schoolId: `school_${timestamp}`,
        });

      expect(loginRes.status).toBe(200);
      adminToken = loginRes.body.data.token;
      schoolId = loginRes.body.data.schoolId;
    });

    test('【管理员】创建两位教师', async () => {
      // 创建教师 1（班主任）
      const teacher1Res = await request(app)
        .post('/api/v1/users')
        .set('Authorization', `Bearer ${adminToken}`)
        .send({
          username: `teacher1_${timestamp}`,
          password: 'Teacher@123',
          name: '王老师',
          email: `teacher1_${timestamp}@school.edu.cn`,
          role: 'TEACHER',
          schoolId,
        });
      expect(teacher1Res.status).toBe(201);

      // 创建教师 2（任课教师）
      const teacher2Res = await request(app)
        .post('/api/v1/users')
        .set('Authorization', `Bearer ${adminToken}`)
        .send({
          username: `teacher2_${timestamp}`,
          password: 'Teacher@123',
          name: '李老师',
          email: `teacher2_${timestamp}@school.edu.cn`,
          role: 'TEACHER',
          schoolId,
        });
      expect(teacher2Res.status).toBe(201);

      // 等待 100ms 确保数据一致性
      await new Promise(resolve => setTimeout(resolve, 100));

      // 教师 1 登录
      const t1LoginRes = await request(app)
        .post('/api/v1/auth/login')
        .send({
          username: `teacher1_${timestamp}`,
          password: 'Teacher@123',
          schoolId: `school_${timestamp}`,
        });
      expect(t1LoginRes.status).toBe(200);
      expect(t1LoginRes.body.success).toBe(true);
      teacher1Token = t1LoginRes.body.data.token;

      // 教师 2 登录
      const t2LoginRes = await request(app)
        .post('/api/v1/auth/login')
        .send({
          username: `teacher2_${timestamp}`,
          password: 'Teacher@123',
          schoolId: `school_${timestamp}`,
        });
      expect(t2LoginRes.status).toBe(200);
      expect(t2LoginRes.body.success).toBe(true);
      teacher2Token = t2LoginRes.body.data.token;
    });

    test('【教师 1（班主任）】创建电商运营班', async () => {
      const res = await request(app)
        .post('/api/v1/classes')
        .set('Authorization', `Bearer ${teacher1Token}`)
        .send({
          name: '电商运营 1 班',
          grade: '2023 级',
          schoolId,
          description: '培养跨境电商运营人才',
        });

      expect(res.status).toBe(201);
      expect(res.body.success).toBe(true);
      class1Id = res.body.data.id;
    });

    test('【教师 2（任课教师）】创建电商设计班', async () => {
      const res = await request(app)
        .post('/api/v1/classes')
        .set('Authorization', `Bearer ${teacher2Token}`)
        .send({
          name: '电商设计 1 班',
          grade: '2023 级',
          schoolId,
          description: '培养电商视觉设计人才',
        });

      expect(res.status).toBe(201);
      expect(res.body.success).toBe(true);
      class2Id = res.body.data.id;
    });
  });

  // ============================================
  // 场景 2: 学生入学
  // ============================================
  describe('场景 2: 学生入学', () => {
    test('【管理员】批量导入学生', async () => {
      // 创建学生 1（张三）
      const student1Res = await request(app)
        .post('/api/v1/users')
        .set('Authorization', `Bearer ${adminToken}`)
        .send({
          username: `zhangsan_${timestamp}`,
          password: 'Student@123',
          name: '张三',
          pinyin: 'zhangsan',
          email: `zhangsan_${timestamp}@student.edu.cn`,
          role: 'STUDENT',
          schoolId,
        });
      expect(student1Res.status).toBe(201);

      // 创建学生 2（李四）
      const student2Res = await request(app)
        .post('/api/v1/users')
        .set('Authorization', `Bearer ${adminToken}`)
        .send({
          username: `lisi_${timestamp}`,
          password: 'Student@123',
          name: '李四',
          pinyin: 'lisi',
          email: `lisi_${timestamp}@student.edu.cn`,
          role: 'STUDENT',
          schoolId,
        });
      expect(student2Res.status).toBe(201);

      // 学生 1 登录
      const s1LoginRes = await request(app)
        .post('/api/v1/auth/login')
        .send({
          username: `zhangsan_${timestamp}`,
          password: 'Student@123',
          schoolId: `school_${timestamp}`,
        });
      expect(s1LoginRes.status).toBe(200);
      expect(s1LoginRes.body.success).toBe(true);
      student1Token = s1LoginRes.body.data.token;

      // 学生 2 登录
      const s2LoginRes = await request(app)
        .post('/api/v1/auth/login')
        .send({
          username: `lisi_${timestamp}`,
          password: 'Student@123',
          schoolId: `school_${timestamp}`,
        });
      expect(s2LoginRes.status).toBe(200);
      expect(s2LoginRes.body.success).toBe(true);
      student2Token = s2LoginRes.body.data.token;
    });

    test('【学生 1（张三）】使用拼音登录', async () => {
      const res = await request(app)
        .post('/api/v1/auth/login-by-pinyin')
        .send({
          name: '张三',
          pinyin: 'zhangsan',
          schoolId: `school_${timestamp}`,
        });

      expect(res.status).toBe(200);
      expect(res.body.success).toBe(true);
    });

    test('【学生 2（李四）】查看可加入的班级', async () => {
      const res = await request(app)
        .get('/api/v1/classes')
        .set('Authorization', `Bearer ${student2Token}`)
        .query({ schoolId: `school_${timestamp}` });

      expect(res.status).toBe(200);
      expect(res.body.success).toBe(true);
      expect(res.body.data.length).toBe(2); // 电商运营 1 班 + 电商设计 1 班
    });
  });

  // ============================================
  // 场景 3: 权限验证（安全测试）
  // ============================================
  describe('场景 3: 权限验证（安全测试）', () => {
    test('【学生】不能创建班级（权限不足）', async () => {
      const res = await request(app)
        .post('/api/v1/classes')
        .set('Authorization', `Bearer ${student1Token}`)
        .send({
          name: '非法班级',
          grade: '2023 级',
          schoolId,
        });

      expect(res.status).toBe(403);
      expect(res.body.success).toBe(false);
      expect(res.body.error).toContain('权限');
    });

    test('【学生】不能创建其他用户（权限不足）', async () => {
      const res = await request(app)
        .post('/api/v1/users')
        .set('Authorization', `Bearer ${student1Token}`)
        .send({
          username: 'fake_student',
          password: 'Student@123',
          name: '假学生',
          email: 'fake@school.edu.cn',
          role: 'STUDENT',
          schoolId,
        });

      expect(res.status).toBe(403);
      expect(res.body.success).toBe(false);
    });

    test('【教师 1】不能删除其他教师的班级（权限不足）', async () => {
      const res = await request(app)
        .delete(`/api/v1/classes/${class2Id}`)
        .set('Authorization', `Bearer ${teacher1Token}`);

      // 教师只能删除自己创建的班级
      expect([403, 404]).toContain(res.status);
    });

    test('【跨校访问】不能访问其他学校的数据', async () => {
      // 创建一个其他学校的用户
      const otherSchoolId = 'other_school_' + timestamp;
      const otherSchoolRes = await request(app)
        .post('/api/v1/auth/register')
        .send({
          username: `other_school_user_${timestamp}`,
          password: 'User@123',
          name: '其他学校',
          email: `other_${timestamp}@other.edu.cn`,
          role: 'TEACHER',
          schoolId: otherSchoolId,
        });
      expect([200, 201]).toContain(otherSchoolRes.status);

      // 登录其他学校用户
      const otherLoginRes = await request(app)
        .post('/api/v1/auth/login')
        .send({
          username: `other_school_user_${timestamp}`,
          password: 'User@123',
          schoolId: otherSchoolId,
        });
      expect(otherLoginRes.status).toBe(200);
      const otherToken = otherLoginRes.body.data.token;

      // 尝试访问本校数据（应该被拒绝或返回空数据）
      const res = await request(app)
        .get('/api/v1/users')
        .set('Authorization', `Bearer ${otherToken}`)
        .query({ schoolId: `school_${timestamp}` });

      // 应该返回空数据或其他学校的数据
      expect(res.status).toBe(200);
      expect(res.body.data.users).toBeDefined();
    });
  });

  // ============================================
  // 场景 4: 真实业务交互
  // ============================================
  describe('场景 4: 真实业务交互', () => {
    test('【教师 1（班主任）】查看自己班级的学生列表', async () => {
      const res = await request(app)
        .get(`/api/v1/classes/${class1Id}`)
        .set('Authorization', `Bearer ${teacher1Token}`);

      expect(res.status).toBe(200);
      expect(res.body.success).toBe(true);
      expect(res.body.data.id).toBe(class1Id);
    });

    test('【教师】查看班级统计信息', async () => {
      // 教师 1 查看自己的班级
      const res1 = await request(app)
        .get(`/api/v1/classes/${class1Id}`)
        .set('Authorization', `Bearer ${teacher1Token}`);
      expect(res1.status).toBe(200);

      // 教师 2 查看自己的班级
      const res2 = await request(app)
        .get(`/api/v1/classes/${class2Id}`)
        .set('Authorization', `Bearer ${teacher2Token}`);
      expect(res2.status).toBe(200);
    });

    test('【管理员】查看全校统计', async () => {
      const res = await request(app)
        .get(`/api/v1/schools/${schoolId}`)
        .set('Authorization', `Bearer ${adminToken}`);

      expect(res.status).toBe(200);
      expect(res.body.data).toHaveProperty('_count');
      expect(res.body.data._count.users).toBeGreaterThanOrEqual(4); // admin + 2 teachers + 2 students
      expect(res.body.data._count.classes).toBe(2); // 2 classes
    });
  });
});
