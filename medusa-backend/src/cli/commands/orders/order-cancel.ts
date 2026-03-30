#!/usr/bin/env node
/**
 * Medusa CLI - 取消订单
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length < 2 || args[0] === '--help') {
    printHelp();
    process.exit(args[0] === '--help' ? 0 : 1);
  }
  
  const orderId = args[0];
  const reason = args.includes('--reason') ? args[args.indexOf('--reason') + 1] : '客户取消';
  
  try {
    const response = await axios.post(
      `${API_BASE_URL}/api/v1/orders/${orderId}/cancel`,
      { reason }
    );
    
    const order = response.data.order || response.data.data;
    
    console.log('\n✅ 订单已取消\n');
    console.log(`订单号：${order.display_id || order.id}`);
    console.log(`取消原因：${reason}`);
    console.log(`取消时间：${new Date().toISOString()}`);
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function printHelp() {
  console.log(`
Medusa CLI - 取消订单

Usage:
  stigmergy eb-edu medusa order cancel <order-id> [options]

Arguments:
  order-id             订单 ID

Options:
  --reason <text>      取消原因 (默认：客户取消)
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa order cancel order_123
  stigmergy eb-edu medusa order cancel order_123 --reason "缺货"
`);
}

main();
