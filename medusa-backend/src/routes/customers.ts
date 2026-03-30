import { Router, Request, Response } from 'express';

const router = Router();

// 模拟客户数据
let customers = [];

// 获取客户列表
router.get('/', (req: Request, res: Response) => {
  res.json({
    success: true,
    data: customers,
    count: customers.length
  });
});

// 获取客户详情
router.get('/:id', (req: Request, res: Response) => {
  const customer = customers.find(c => c.id === req.params.id);
  
  if (!customer) {
    return res.status(404).json({
      success: false,
      error: '客户不存在'
    });
  }
  
  res.json({
    success: true,
    data: customer
  });
});

// 创建客户
router.post('/', (req: Request, res: Response) => {
  const { username, name, email, phone } = req.body;
  
  if (!username || !name) {
    return res.status(400).json({
      success: false,
      error: '用户名和姓名是必需的'
    });
  }
  
  const newCustomer = {
    id: `cust_${Date.now()}`,
    username,
    name,
    email: email || '',
    phone: phone || '',
    totalOrders: 0,
    totalSpent: 0,
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString()
  };
  
  customers.push(newCustomer);
  
  res.status(201).json({
    success: true,
    data: newCustomer
  });
});

export default router;
