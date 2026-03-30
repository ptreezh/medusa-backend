#!/usr/bin/env node
/**
 * Medusa CLI - 库存预警
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0 || args[0] === '--help') {
    printHelp();
    process.exit(args[0] === '--help' ? 0 : 1);
  }
  
  const threshold = args.includes('--threshold') ? parseInt(args[args.indexOf('--threshold') + 1], 10) : 10;
  const json = args.includes('--json');
  
  try {
    const response = await axios.get(`${API_BASE_URL}/api/v1/inventory?low_stock_threshold=${threshold}`);
    const items = response.data.items || response.data.data;
    
    if (json) {
      console.log(JSON.stringify(items, null, 2));
    } else {
      formatWarning(items, threshold);
    }
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function formatWarning(items: any[], threshold: number): void {
  console.log('\n⚠️ 库存预警\n');
  console.log('='.repeat(60));
  
  if (items.length === 0) {
    console.log(`✅ 所有商品库存充足（库存 > ${threshold}件）`);
    return;
  }
  
  console.log(`以下商品库存不足（≤ ${threshold}件），需要及时补货：\n`);
  
  items.forEach((item, index) => {
    const qty = item.inventory_quantity || 0;
    const status = qty <= 5 ? '🔴 严重不足' : '🟡 库存不足';
    
    console.log(`${index + 1}. ${status} ${item.product_title || item.title}`);
    console.log(`   SKU: ${item.sku || 'N/A'}`);
    console.log(`   当前库存：${qty}件`);
    console.log(`   建议补货：${threshold * 2 - qty}件`);
    console.log('');
  });
  
  console.log(`共 ${items.length} 件商品需要补货`);
}

function printHelp() {
  console.log(`
Medusa CLI - 库存预警

Usage:
  stigmergy eb-edu medusa inventory warning [options]

Options:
  --threshold <number> 库存预警阈值 (默认：10)
  --json               输出 JSON 格式
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa inventory warning
  stigmergy eb-edu medusa inventory warning --threshold 20
`);
}

main();
