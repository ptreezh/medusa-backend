#!/usr/bin/env node
/**
 * Medusa CLI - 查看订单详情
 * 
 * Usage:
 *   stigmergy eb-edu medusa order get <order-id> [options]
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0 || args[0] === '--help') {
    printHelp();
    process.exit(args[0] === '--help' ? 0 : 1);
  }
  
  const orderId = args[0];
  const json = args.includes('--json');
  
  try {
    const response = await axios.get(`${API_BASE_URL}/api/v1/orders/${orderId}`);
    const order = response.data.order || response.data.data;
    
    if (json) {
      console.log(JSON.stringify(order, null, 2));
    } else {
      formatOrderDetail(order);
    }
    
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function formatOrderDetail(order: any): void {
  console.log('\n📦 订单详情\n');
  console.log('='.repeat(60));
  console.log(`订单号：${order.display_id || order.id}`);
  console.log(`客户：${order.email}`);
  console.log(`状态：${order.fulfillment_status}`);
  console.log(`支付状态：${order.payment_status}`);
  console.log(`总额：¥${order.total / 100}`);
  console.log(`创建时间：${order.created_at}`);
  
  if (order.items) {
    console.log('\n商品明细:');
    order.items.forEach((item: any, index: number) => {
      console.log(`  ${index + 1}. ${item.title} x ${item.quantity}`);
    });
  }
  
  if (order.shipping_address) {
    console.log('\n收货地址:');
    console.log(`  ${order.shipping_address.address_1}`);
    console.log(`  ${order.shipping_address.city}, ${order.shipping_address.province}`);
    console.log(`  ${order.shipping_address.postal_code}`);
  }
  
  console.log('');
}

function printHelp() {
  console.log(`
Medusa CLI - 查看订单详情

Usage:
  stigmergy eb-edu medusa order get <order-id> [options]

Arguments:
  order-id             订单 ID

Options:
  --json               输出 JSON 格式
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa order get order_123
  stigmergy eb-edu medusa order get order_123 --json
`);
}

main();
