#!/usr/bin/env node
/**
 * Medusa CLI - 更新商品信息
 * 
 * Usage:
 *   stigmergy eb-edu medusa product update <product-id> [options]
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0 || args[0] === '--help') {
    printHelp();
    process.exit(args[0] === '--help' ? 0 : 1);
  }
  
  const productId = args[0];
  const updates: any = {};
  
  for (let i = 1; i < args.length; i++) {
    switch (args[i]) {
      case '--title':
        updates.title = args[++i];
        break;
      case '--description':
        updates.description = args[++i];
        break;
      case '--price':
        updates.price = parseInt(args[++i], 10);
        break;
      case '--inventory':
        updates.inventory_quantity = parseInt(args[++i], 10);
        break;
      case '--status':
        updates.status = args[++i];
        break;
      case '--category':
        updates.category = args[++i];
        break;
      case '--json':
        updates.json = true;
        break;
    }
  }
  
  if (Object.keys(updates).length === 0) {
    console.error('Error: 至少需要一个更新参数');
    printHelp();
    process.exit(1);
  }
  
  try {
    const response = await axios.post(
      `${API_BASE_URL}/api/v1/products/${productId}`,
      updates
    );
    
    const product = response.data.product || response.data.data;
    
    if (updates.json) {
      console.log(JSON.stringify(product, null, 2));
    } else {
      console.log('\n✅ 商品已更新\n');
      console.log(`标题：${product.title}`);
      console.log(`价格：¥${product.price}`);
      console.log(`库存：${product.inventory_quantity}件`);
      console.log(`状态：${product.status}`);
    }
    
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function printHelp() {
  console.log(`
Medusa CLI - 更新商品信息

Usage:
  stigmergy eb-edu medusa product update <product-id> [options]

Arguments:
  product-id           商品 ID

Options:
  --title <text>       更新标题
  --description <text> 更新描述
  --price <number>     更新价格
  --inventory <number> 更新库存
  --status <status>    更新状态 (draft, published)
  --category <id>      更新分类
  --json               输出 JSON 格式
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa product update prod_123 --title "新款连衣裙"
  stigmergy eb-edu medusa product update prod_123 --price 199 --inventory 100
`);
}

main();
