// Jest 测试配置文件
// 在测试运行前执行

// 设置测试超时时间
jest.setTimeout(30000);

// 全局 mock
beforeEach(() => {
  // 清空所有 mock 调用
  jest.clearAllMocks();
});

// 测试完成后清理
afterAll(() => {
  // 清理资源
});
