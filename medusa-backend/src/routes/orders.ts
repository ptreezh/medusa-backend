import { Router, Request, Response } from 'express';

const router = Router();

// 模拟订单数据
let orders = [];

// 获取订单列表
router.get('/', (req: Request, res: Response) => {
  const { status } = req.query;
  let result = orders;
  
  if (status) {
    result = orders.filter(o => o.status === status);
  }
  
  res.json({
    success: true,
    data: result,
    count: result.length
  });
});

// 获取订单详情
router.get('/:id', (req: Request, res: Response) => {
  const order = orders.find(o => o.id === req.params.id);
  
  if (!order) {
    return res.status(404).json({
      success: false,
      error: '订单不存在'
    });
  }
  
  res.json({
    success: true,
    data: order
  });
});

// 创建订单
router.post('/', (req: Request, res: Response) => {
  const { customerId, items, total } = req.body;
  
  if (!customerId || !items) {
    return res.status(400).json({
      success: false,
      error: '客户 ID 和商品列表是必需的'
    });
  }
  
  const newOrder = {
    id: `order_${Date.now()}`,
    customerId,
    items,
    total: total || 0,
    status: 'pending',
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString()
  };
  
  orders.push(newOrder);
  
  res.status(201).json({
    success: true,
    data: newOrder
  });
});

// 更新订单状态
router.put('/:id/status', (req: Request, res: Response) => {
  const order = orders.find(o => o.id === req.params.id);
  
  if (!order) {
    return res.status(404).json({
      success: false,
      error: '订单不存在'
    });
  }
  
  const { status } = req.body;
  order.status = status;
  order.updatedAt = new Date().toISOString();
  
  res.json({
    success: true,
    data: order
  });
});

export default router;
