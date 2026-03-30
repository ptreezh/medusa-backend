#!/usr/bin/env node
/**
 * 快速创建电商 API 路由并重启服务
 */

const fs = require('fs');
const path = require('path');

const routesDir = path.join(__dirname, 'src', 'routes');

// 创建商品路由
const productsRoute = `import { Router, Request, Response } from 'express';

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
    id: \`prod_\${Date.now()}\`,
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
`;

// 创建订单路由
const ordersRoute = `import { Router, Request, Response } from 'express';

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
    id: \`order_\${Date.now()}\`,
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
`;

// 创建客户路由
const customersRoute = `import { Router, Request, Response } from 'express';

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
    id: \`cust_\${Date.now()}\`,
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
`;

// 写入文件
fs.writeFileSync(path.join(routesDir, 'products.ts'), productsRoute);
fs.writeFileSync(path.join(routesDir, 'orders.ts'), ordersRoute);
fs.writeFileSync(path.join(routesDir, 'customers.ts'), customersRoute);

console.log('✅ 电商 API 路由创建完成:');
console.log('  - products.ts (商品管理)');
console.log('  - orders.ts (订单管理)');
console.log('  - customers.ts (客户管理)');

// 更新 index.ts 导入路由
const indexPath = path.join(__dirname, 'src', 'index.ts');
let indexContent = fs.readFileSync(indexPath, 'utf-8');

// 添加导入
if (!indexContent.includes("import productRoutes")) {
  indexContent = indexContent.replace(
    "import userRoutes from './routes/users';",
    `import userRoutes from './routes/users';
import productRoutes from './routes/products';
import orderRoutes from './routes/orders';
import customerRoutes from './routes/customers';`
  );
}

// 添加路由注册
if (!indexContent.includes("app.use('/api/v1/products'")) {
  indexContent = indexContent.replace(
    "app.use('/api/v1/users', userRoutes);",
    `app.use('/api/v1/users', userRoutes);
app.use('/api/v1/products', productRoutes);
app.use('/api/v1/orders', orderRoutes);
app.use('/api/v1/customers', customerRoutes);`
  );
}

// 更新 API 端点日志
if (!indexContent.includes('products:')) {
  indexContent = indexContent.replace(
    "logger.info(\`  - POST /api/v1/users/students/import\`);",
    `logger.info(\`  - POST /api/v1/users/students/import\`);
    logger.info(\`  - GET/POST /api/v1/products\`);
    logger.info(\`  - GET/POST /api/v1/orders\`);
    logger.info(\`  - GET/POST /api/v1/customers\`);`
  );
}

fs.writeFileSync(indexPath, indexContent);

console.log('✅ index.ts 已更新');
console.log('');
console.log('请重启服务以应用更改:');
console.log('  npm run dev');
