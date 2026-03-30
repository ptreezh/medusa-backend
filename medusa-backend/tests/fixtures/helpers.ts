/**
 * 测试辅助函数
 */

import request from 'supertest';
import { Application } from 'express';

/**
 * 测试辅助函数集合
 */

/**
 * 生成随机的字符串
 */
export const randomString = (length: number = 10) => {
  return Math.random().toString(36).substring(2, 2 + length);
};

/**
 * 生成随机的邮箱
 */
export const randomEmail = () => {
  return `test_${randomString()}@example.com`;
};

/**
 * 生成随机的用户名
 */
export const randomUsername = (prefix: string = 'user') => {
  return `${prefix}_${randomString()}`;
};

/**
 * 等待函数（用于异步操作）
 */
export const sleep = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));

/**
 * 重试函数
 */
export const retry = async <T>(
  fn: () => Promise<T>,
  maxAttempts: number = 3,
  delay: number = 1000
): Promise<T> => {
  let lastError: any;
  for (let i = 0; i < maxAttempts; i++) {
    try {
      return await fn();
    } catch (error: any) {
      lastError = error;
      if (i < maxAttempts - 1) {
        await sleep(delay);
      }
    }
  }
  throw lastError;
};

/**
 * 创建测试应用实例的辅助函数
 */
export const createTestApp = (app: Application) => {
  return {
    /**
     * 执行健康检查
     */
    healthCheck: async () => {
      return request(app).get('/health');
    },

    /**
     * 获取 API 信息
     */
    getApiInfo: async () => {
      return request(app).get('/api/v1');
    },

    /**
     * 用户注册
     */
    register: async (data: any) => {
      return request(app)
        .post('/api/v1/auth/register')
        .send(data);
    },

    /**
     * 用户登录
     */
    login: async (username: string, password: string, schoolId?: string) => {
      return request(app)
        .post('/api/v1/auth/login')
        .send({
          username,
          password,
          schoolId: schoolId || 'school_001',
        });
    },

    /**
     * 拼音登录
     */
    loginByPinyin: async (name: string, pinyin: string, schoolId?: string) => {
      return request(app)
        .post('/api/v1/auth/login-by-pinyin')
        .send({
          name,
          pinyin,
          schoolId: schoolId || 'school_001',
        });
    },

    /**
     * 创建学校
     */
    createSchool: async (data: any, token: string) => {
      return request(app)
        .post('/api/v1/schools')
        .set('Authorization', `Bearer ${token}`)
        .send(data);
    },

    /**
     * 获取学校列表
     */
    getSchools: async (token: string) => {
      return request(app)
        .get('/api/v1/schools')
        .set('Authorization', `Bearer ${token}`);
    },

    /**
     * 创建班级
     */
    createClass: async (data: any, token: string) => {
      return request(app)
        .post('/api/v1/classes')
        .set('Authorization', `Bearer ${token}`)
        .send(data);
    },

    /**
     * 获取班级列表
     */
    getClasses: async (token: string, schoolId?: string) => {
      const url = schoolId
        ? `/api/v1/classes?schoolId=${schoolId}`
        : '/api/v1/classes';
      return request(app)
        .get(url)
        .set('Authorization', `Bearer ${token}`);
    },

    /**
     * 添加学生到班级
     */
    addStudentsToClass: async (classId: string, studentIds: string[], token: string) => {
      return request(app)
        .post(`/api/v1/classes/${classId}/students`)
        .set('Authorization', `Bearer ${token}`)
        .send({ studentIds });
    },

    /**
     * 创建用户
     */
    createUser: async (data: any, token: string) => {
      return request(app)
        .post('/api/v1/users')
        .set('Authorization', `Bearer ${token}`)
        .send(data);
    },

    /**
     * 获取用户列表
     */
    getUsers: async (token: string, params?: any) => {
      return request(app)
        .get('/api/v1/users')
        .set('Authorization', `Bearer ${token}`)
        .query(params || {});
    },

    /**
     * 导入学生
     */
    importStudents: async (file: Buffer, params: any, token: string) => {
      return request(app)
        .post('/api/v1/users/students/import')
        .set('Authorization', `Bearer ${token}`)
        .field('schoolId', params.schoolId || '')
        .field('classId', params.classId || '')
        .attach('file', file, 'students.xlsx');
    },
  };
};

export default {
  randomString,
  randomEmail,
  randomUsername,
  sleep,
  retry,
  createTestApp,
};
