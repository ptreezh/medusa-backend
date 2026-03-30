#!/usr/bin/env node
/**
 * Medusa CLI - 发货管理
 * 
 * Usage:
 *   stigmergy eb-edu medusa shipping fulfill <order-id> [options]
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
  const items: any[] = [];
  let trackingNumber = '';
  let carrier = '';
  
  for (let i = 1; i < args.length; i++) {
    if (args[i] === '--items' && args[i + 1]) {
      // 格式：item_id:qty,item_id:qty
      const itemStr = args[i + 1];
      itemStr.split(',').forEach((item: string) => {
        const [id, qty] = item.split(':');
        items.push({ item_id: id, quantity: parseInt(qty, 10) });
      });
      i++;
    }
    if (args[i] === '--tracking' && args[i + 1]) {
      trackingNumber = args[i + 1];
      i++;
    }
    if (args[i] === '--carrier' && args[i + 1]) {
      carrier = args[i + 1];
      i++;
    }
  }
  
  try {
    const response = await axios.post(
      `${API_BASE_URL}/api/v1/orders/${orderId}/fulfillment`,
      { items, tracking_number: trackingNumber, carrier }
    );
    
    const fulfillment = response.data.fulfillment || response.data.data;
    
    console.log('\n✅ 发货已完成\n');
    console.log(`订单号：${orderId}`);
    console.log(`发货单号：${fulfillment.id}`);
    if (trackingNumber) {
      console.log(`物流单号：${trackingNumber}`);
    }
    if (carrier) {
      console.log(`物流公司：${carrier}`);
    }
    
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function printHelp() {
  console.log(`
Medusa CLI - 发货管理

Usage:
  stigmergy eb-edu medusa shipping fulfill <order-id> [options]

Arguments:
  order-id             订单 ID

Options:
  --items <items>      发货商品 (格式：item_id:qty,item_id:qty)
  --tracking <number>  物流单号
  --carrier <name>     物流公司
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa shipping fulfill order_123 --items "item_1:2,item_2:1"
  stigmergy eb-edu medusa shipping fulfill order_123 --tracking "SF123456789" --carrier "顺丰速运"
`);
}

main();
