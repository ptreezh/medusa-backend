#!/usr/bin/env node
/**
 * Medusa CLI - 删除商品
 * 
 * Usage:
 *   stigmergy eb-edu medusa product delete <product-id> [--force]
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
  const force = args.includes('--force');
  
  if (!force) {
    console.log(`⚠️  即将删除商品：${productId}`);
    console.log('此操作不可恢复！');
    console.log('\n如需确认删除，请添加 --force 参数');
    process.exit(0);
  }
  
  try {
    await axios.delete(`${API_BASE_URL}/api/v1/products/${productId}`);
    
    console.log('\n✅ 商品已删除\n');
    console.log(`商品 ID: ${productId}`);
    
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function printHelp() {
  console.log(`
Medusa CLI - 删除商品

Usage:
  stigmergy eb-edu medusa product delete <product-id> [options]

Arguments:
  product-id           商品 ID

Options:
  --force              确认删除（不提示）
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa product delete prod_123
  stigmergy eb-edu medusa product delete prod_123 --force
`);
}

main();
