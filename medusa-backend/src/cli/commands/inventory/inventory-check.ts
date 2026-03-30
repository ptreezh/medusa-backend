#!/usr/bin/env node
/**
 * Medusa CLI - 查询库存
 * 
 * Usage:
 *   stigmergy eb-edu medusa inventory check [options]
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

async function main() {
  const args = process.argv.slice(2);
  const options = parseArgs(args);
  
  if (options.help) {
    printHelp();
    process.exit(0);
  }
  
  try {
    const params = new URLSearchParams();
    
    if (options.product) {
      params.append('product_id', options.product);
    }
    if (options.variant) {
      params.append('variant_id', options.variant);
    }
    if (options.warehouse) {
      params.append('warehouse_id', options.warehouse);
    }
    if (options.low_stock) {
      params.append('low_stock_threshold', options.low_stock.toString());
    }
    
    const response = await axios.get(
      `${API_BASE_URL}/api/v1/inventory?${params.toString()}`
    );
    
    const items = response.data.items || response.data.data?.items || [];
    
    if (options.json) {
      console.log(JSON.stringify(items, null, 2));
    } else {
      formatInventoryList(items, options.low_stock || 0);
    }
    
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function parseArgs(args: string[]): any {
  const options: any = { json: false, help: false };
  
  for (let i = 0; i < args.length; i++) {
    switch (args[i]) {
      case '--product': options.product = args[++i]; break;
      case '--variant': options.variant = args[++i]; break;
      case '--warehouse': options.warehouse = args[++i]; break;
      case '--low-stock': options.low_stock = parseInt(args[++i], 10); break;
      case '--json': options.json = true; break;
      case '--help': options.help = true; break;
    }
  }
  
  return options;
}

function formatInventoryList(items: any[], lowStockThreshold: number): void {
  console.log('\n📦 库存查询\n');
  console.log('='.repeat(60));
  
  if (items.length === 0) {
    console.log('暂无库存数据');
    return;
  }
  
  let lowStockCount = 0;
  
  items.forEach((item, index) => {
    const quantity = item.inventory_quantity || 0;
    const isLowStock = quantity <= lowStockThreshold;
    
    if (isLowStock) lowStockCount++;
    
    console.log(`${index + 1}. ${item.product_title || item.title}`);
    console.log(`   SKU: ${item.sku || 'N/A'}`);
    console.log(`   库存：${quantity}件${isLowStock ? ' ⚠️ 库存不足' : ''}`);
    console.log(`   仓库：${item.warehouse_name || '主仓库'}`);
    console.log('');
  });
  
  console.log(`共 ${items.length} 件商品`);
  if (lowStockCount > 0) {
    console.log(`⚠️  ${lowStockCount} 件商品库存不足（≤${lowStockThreshold}件）`);
  }
}

function printHelp() {
  console.log(`
Medusa CLI - 查询库存

Usage:
  stigmergy eb-edu medusa inventory check [options]

Options:
  --product <id>       按商品 ID 筛选
  --variant <id>       按变体 ID 筛选
  --warehouse <id>     按仓库 ID 筛选
  --low-stock <number> 显示库存低于此值的商品
  --json               输出 JSON 格式
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa inventory check
  stigmergy eb-edu medusa inventory check --low-stock 10
  stigmergy eb-edu medusa inventory check --product prod_123
`);
}

main();
