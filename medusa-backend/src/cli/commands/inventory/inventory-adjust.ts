#!/usr/bin/env node
/**
 * Medusa CLI - 调整库存
 * 
 * Usage:
 *   stigmergy eb-edu medusa inventory adjust <item-id> --quantity <number>
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length < 3 || args[0] === '--help') {
    printHelp();
    process.exit(args[0] === '--help' ? 0 : 1);
  }
  
  const itemId = args[0];
  let quantity = 0;
  let reason = '';
  
  for (let i = 1; i < args.length; i++) {
    if (args[i] === '--quantity' && args[i + 1]) {
      quantity = parseInt(args[i + 1], 10);
      i++;
    }
    if (args[i] === '--reason' && args[i + 1]) {
      reason = args[i + 1];
      i++;
    }
  }
  
  try {
    const response = await axios.post(
      `${API_BASE_URL}/api/v1/inventory/${itemId}/adjust`,
      { quantity, reason }
    );
    
    const item = response.data.item || response.data.data;
    
    console.log('\n✅ 库存已调整\n');
    console.log(`库存项 ID: ${itemId}`);
    console.log(`调整数量：${quantity > 0 ? '+' : ''}${quantity}`);
    console.log(`新库存：${item.inventory_quantity}`);
    if (reason) {
      console.log(`原因：${reason}`);
    }
    
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function printHelp() {
  console.log(`
Medusa CLI - 调整库存

Usage:
  stigmergy eb-edu medusa inventory adjust <item-id> [options]

Arguments:
  item-id              库存项 ID

Options:
  --quantity <number>  调整数量 (正数增加，负数减少)
  --reason <text>      调整原因
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa inventory adjust inv_123 --quantity 50 --reason "新到货"
  stigmergy eb-edu medusa inventory adjust inv_123 --quantity -5 --reason "损坏报损"
`);
}

main();
