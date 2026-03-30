#!/usr/bin/env node
/**
 * Medusa CLI - 订单退款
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
  let amount = 0;
  let reason = '';
  
  for (let i = 1; i < args.length; i++) {
    if (args[i] === '--amount' && args[i + 1]) {
      amount = parseInt(args[i + 1], 10);
      i++;
    }
    if (args[i] === '--reason' && args[i + 1]) {
      reason = args[i + 1];
      i++;
    }
  }
  
  try {
    const response = await axios.post(
      `${API_BASE_URL}/api/v1/orders/${orderId}/refund`,
      { amount: amount * 100, reason }
    );
    
    const refund = response.data.refund || response.data.data;
    
    console.log('\n✅ 退款已处理\n');
    console.log(`订单号：${orderId}`);
    console.log(`退款金额：¥${amount}`);
    console.log(`退款原因：${reason}`);
    console.log(`退款时间：${new Date().toISOString()}`);
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function printHelp() {
  console.log(`
Medusa CLI - 订单退款

Usage:
  stigmergy eb-edu medusa order refund <order-id> [options]

Arguments:
  order-id             订单 ID

Options:
  --amount <number>    退款金额 (元)
  --reason <text>      退款原因
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa order refund order_123 --amount 199 --reason "质量问题"
  stigmergy eb-edu medusa order refund order_123 --amount 199
`);
}

main();
