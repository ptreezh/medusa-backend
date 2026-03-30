import { Router, Request, Response } from 'express';

const router = Router();

// 模拟商品数据
let products = [
  {
    id: 'prod_001',
    title: '夏季连衣裙',
    description: '2026 年夏季新款，法式复古设计',
    price: 199,
    cost: 80,
    inventory: 100,
    status: 'published',
    images: [],
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString()
  }
];

// 获取商品列表
router.get('/', (req: Request, res: Response) => {
  const { status, q } = req.query;
  let result = products;
  
  if (status) {
    result = products.filter(p => p.status === status);
  }
  
  if (q) {
    result = products.filter(p => 
      p.title.toLowerCase().includes(String(q).toLowerCase())
    );
  }
  
  res.json({
    success: true,
    data: result,
    count: result.length
  });
});

// 获取商品详情
router.get('/:id', (req: Request, res: Response) => {
  const product = products.find(p => p.id === req.params.id);
  
  if (!product) {
    return res.status(404).json({
      success: false,
      error: '商品不存在'
    });
  }
  
  res.json({
    success: true,
    data: product
  });
});

// 创建商品
router.post('/', (req: Request, res: Response) => {
  const { title, description, price, cost, inventory } = req.body;
  
  if (!title || !price) {
    return res.status(400).json({
      success: false,
      error: '标题和价格是必需的'
    });
  }
  
  const newProduct = {
    id: `prod_${Date.now()}`,
    title,
    description: description || '',
    price: Number(price),
    cost: cost ? Number(cost) : 0,
    inventory: inventory ? Number(inventory) : 0,
    status: 'draft',
    images: [],
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString()
  };
  
  products.push(newProduct);
  
  res.status(201).json({
    success: true,
    data: newProduct
  });
});

// 更新商品
router.put('/:id', (req: Request, res: Response) => {
  const product = products.find(p => p.id === req.params.id);
  
  if (!product) {
    return res.status(404).json({
      success: false,
      error: '商品不存在'
    });
  }
  
  const { title, description, price, cost, inventory, status } = req.body;
  
  if (title) product.title = title;
  if (description) product.description = description;
  if (price) product.price = Number(price);
  if (cost) product.cost = Number(cost);
  if (inventory !== undefined) product.inventory = Number(inventory);
  if (status) product.status = status;
  product.updatedAt = new Date().toISOString();
  
  res.json({
    success: true,
    data: product
  });
});

// 删除商品
router.delete('/:id', (req: Request, res: Response) => {
  const index = products.findIndex(p => p.id === req.params.id);
  
  if (index === -1) {
    return res.status(404).json({
      success: false,
      error: '商品不存在'
    });
  }
  
  products.splice(index, 1);
  
  res.json({
    success: true,
    message: '商品已删除'
  });
});

export default router;
