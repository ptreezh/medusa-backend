import request from 'supertest';
import app from '../src/index';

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
