import request from 'supertest';
import app from '../src/index';

describe('认证 API', () => {
  const testSchool = {
    name: '测试学校',
    code: `test_school_${Date.now()}`,
    themeColor: '#2563EB',
  };

  const testUser = {
    username: `testuser_${Date.now()}`,
    password: 'Test@123456',
    name: '测试用户',
    email: 'test@example.com',
    role: 'STUDENT' as const,
  };

  describe('POST /api/v1/auth/register', () => {
    it('应成功注册新用户', async () => {
      const res = await request(app)
        .post('/api/v1/auth/register')
        .send({
          ...testUser,
          schoolId: 'school_001',
        });

      expect(res.status).toBe(201);
      expect(res.body.success).toBe(true);
      expect(res.body.data).toHaveProperty('id');
      expect(res.body.data.username).toBe(testUser.username);
    });

    it('用户名已存在应返回错误', async () => {
      const res = await request(app)
        .post('/api/v1/auth/register')
        .send({
          ...testUser,
          schoolId: 'school_001',
        });

      expect(res.status).toBe(409);
      expect(res.body.success).toBe(false);
    });

    it('密码长度不足应返回错误', async () => {
      const res = await request(app)
        .post('/api/v1/auth/register')
        .send({
          username: `test_${Date.now()}`,
          password: '123',
          name: '测试用户',
          schoolId: 'school_001',
          role: 'STUDENT',
        });

      expect(res.status).toBe(400);
      expect(res.body.success).toBe(false);
    });
  });

  describe('POST /api/v1/auth/login', () => {
    it('应成功登录', async () => {
      const res = await request(app)
        .post('/api/v1/auth/login')
        .send({
          username: testUser.username,
          password: testUser.password,
          schoolId: 'school_001',
        });

      expect(res.status).toBe(200);
      expect(res.body.success).toBe(true);
      expect(res.body.data).toHaveProperty('token');
      expect(res.body.data.user).toHaveProperty('username', testUser.username);
    });

    it('密码错误应返回错误', async () => {
      const res = await request(app)
        .post('/api/v1/auth/login')
        .send({
          username: testUser.username,
          password: 'WrongPassword',
          schoolId: 'school_001',
        });

      expect(res.status).toBe(401);
      expect(res.body.success).toBe(false);
    });

    it('用户不存在应返回错误', async () => {
      const res = await request(app)
        .post('/api/v1/auth/login')
        .send({
          username: 'nonexistent_user',
          password: 'SomePassword',
          schoolId: 'school_001',
        });

      expect(res.status).toBe(401);
      expect(res.body.success).toBe(false);
    });
  });
});

describe('健康检查 API', () => {
  describe('GET /health', () => {
    it('应返回健康状态', async () => {
      const res = await request(app).get('/health');

      expect(res.status).toBe(200);
      expect(res.body.status).toBe('ok');
      expect(res.body).toHaveProperty('timestamp');
      expect(res.body).toHaveProperty('uptime');
    });
  });

  describe('GET /api/v1', () => {
    it('应返回 API 信息', async () => {
      const res = await request(app).get('/api/v1');

      expect(res.status).toBe(200);
      expect(res.body.name).toBe('电商 AI 实训平台 API');
      expect(res.body.version).toBe('2.1.0');
      expect(res.body.status).toBe('running');
      expect(res.body).toHaveProperty('endpoints');
    });
  });

  describe('GET /not-found', () => {
    it('应返回 404', async () => {
      const res = await request(app).get('/not-found');

      expect(res.status).toBe(404);
      expect(res.body.success).toBe(false);
      expect(res.body.error).toBe('接口不存在');
    });
  });
});
