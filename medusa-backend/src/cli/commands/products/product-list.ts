#!/usr/bin/env node
/**
 * Medusa CLI - 查看商品列表
 * 
 * Usage:
 *   stigmergy eb-edu medusa product list [options]
 * 
 * Options:
 *   --page <number>      页码 (默认：1)
 *   --limit <number>     每页数量 (默认：20)
 *   --category <id>      按分类筛选
 *   --status <status>    按状态筛选 (draft, published)
 *   --q <query>          搜索关键词
 *   --json               输出 JSON 格式
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

interface ProductListOptions {
  page?: number;
  limit?: number;
  category?: string;
  status?: string;
  q?: string;
  json?: boolean;
}

interface Product {
  id: string;
  title: string;
  description: string;
  price: number;
  inventory_quantity: number;
  status: string;
  created_at: string;
}

async function parseArgs(args: string[]): Promise<ProductListOptions> {
  const options: ProductListOptions = {
    page: 1,
    limit: 20,
    json: false,
  };

  for (let i = 0; i < args.length; i++) {
    switch (args[i]) {
      case '--page':
        options.page = parseInt(args[++i], 10);
        break;
      case '--limit':
        options.limit = parseInt(args[++i], 10);
        break;
      case '--category':
        options.category = args[++i];
        break;
      case '--status':
        options.status = args[++i];
        break;
      case '--q':
        options.q = args[++i];
        break;
      case '--json':
        options.json = true;
        break;
      case '--help':
      case '-h':
        printHelp();
        process.exit(0);
    }
  }

  return options;
}

function printHelp() {
  console.log(`
Medusa CLI - 查看商品列表

Usage:
  stigmergy eb-edu medusa product list [options]

Options:
  --page <number>      页码 (默认：1)
  --limit <number>     每页数量 (默认：20)
  --category <id>      按分类筛选
  --status <status>    按状态筛选 (draft, published)
  --q <query>          搜索关键词
  --json               输出 JSON 格式
  --help, -h           显示帮助信息

Examples:
  stigmergy eb-edu medusa product list
  stigmergy eb-edu medusa product list --page 2 --limit 10
  stigmergy eb-edu medusa product list --status published --q "连衣裙"
  stigmergy eb-edu medusa product list --json
`);
}

function formatProductList(products: Product[]): void {
  console.log('\n📦 商品列表\n');
  console.log('='.repeat(60));
  
  if (products.length === 0) {
    console.log('暂无商品');
    return;
  }

  products.forEach((product, index) => {
    console.log(`${index + 1}. ${product.title}`);
    console.log(`   ID: ${product.id}`);
    console.log(`   价格：¥${product.price}`);
    console.log(`   库存：${product.inventory_quantity}件`);
    console.log(`   状态：${product.status}`);
    console.log(`   创建时间：${product.created_at}`);
    console.log('');
  });

  console.log(`共 ${products.length} 件商品`);
}

async function main() {
  const args = process.argv.slice(2);
  const options = await parseArgs(args);

  try {
    // 构建查询参数
    const params = new URLSearchParams();
    params.append('page', options.page!.toString());
    params.append('limit', options.limit!.toString());
    
    if (options.category) {
      params.append('category_id', options.category);
    }
    if (options.status) {
      params.append('status', options.status);
    }
    if (options.q) {
      params.append('q', options.q);
    }

    // 调用 API
    const response = await axios.get(
      `${API_BASE_URL}/api/v1/products?${params.toString()}`
    );

    const products = response.data.products || response.data.data?.products || [];

    if (options.json) {
      console.log(JSON.stringify(products, null, 2));
    } else {
      formatProductList(products);
    }

  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

main();
