#!/usr/bin/env node
/**
 * Medusa CLI - 更新订单状态
 * 
 * Usage:
 *   stigmergy eb-edu medusa order update-status <order-id> --status <status>
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

const VALID_STATUSES = ['pending', 'processing', 'shipped', 'delivered', 'cancelled'];

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length < 3 || args[0] === '--help') {
    printHelp();
    process.exit(args[0] === '--help' ? 0 : 1);
  }
  
  const orderId = args[0];
  let newStatus = '';
  
  for (let i = 1; i < args.length; i++) {
    if (args[i] === '--status' && args[i + 1]) {
      newStatus = args[i + 1];
      break;
    }
  }
  
  if (!newStatus) {
    console.error('Error: 必须指定 --status 参数');
    printHelp();
    process.exit(1);
  }
  
  if (!VALID_STATUSES.includes(newStatus)) {
    console.error(`Error: 无效的状态 "${newStatus}"`);
    console.error(`有效状态：${VALID_STATUSES.join(', ')}`);
    process.exit(1);
  }
  
  try {
    const response = await axios.post(
      `${API_BASE_URL}/api/v1/orders/${orderId}/fulfillment`,
      { status: newStatus }
    );
    
    const order = response.data.order || response.data.data;
    
    console.log('\n✅ 订单状态已更新\n');
    console.log(`订单号：${order.display_id || order.id}`);
    console.log(`新状态：${order.fulfillment_status}`);
    console.log(`更新时间：${order.updated_at}`);
    
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function printHelp() {
  console.log(`
Medusa CLI - 更新订单状态

Usage:
  stigmergy eb-edu medusa order update-status <order-id> --status <status>

Arguments:
  order-id             订单 ID

Options:
  --status <status>    新状态 (pending, processing, shipped, delivered, cancelled)
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa order update-status order_123 --status shipped
  stigmergy eb-edu medusa order update-status order_123 --status cancelled
`);
}

main();
