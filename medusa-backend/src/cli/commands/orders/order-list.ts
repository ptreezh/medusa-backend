#!/usr/bin/env node
/**
 * Medusa CLI - 查看订单列表
 * 
 * Usage:
 *   stigmergy eb-edu medusa order list [options]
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
    params.append('page', options.page.toString());
    params.append('limit', options.limit.toString());
    
    if (options.status) {
      params.append('status', options.status);
    }
    if (options.customer) {
      params.append('customer_id', options.customer);
    }
    
    const response = await axios.get(
      `${API_BASE_URL}/api/v1/orders?${params.toString()}`
    );
    
    const orders = response.data.orders || response.data.data?.orders || [];
    
    if (options.json) {
      console.log(JSON.stringify(orders, null, 2));
    } else {
      formatOrderList(orders);
    }
    
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function parseArgs(args: string[]): any {
  const options: any = { page: 1, limit: 20, json: false, help: false };
  
  for (let i = 0; i < args.length; i++) {
    switch (args[i]) {
      case '--page': options.page = parseInt(args[++i], 10); break;
      case '--limit': options.limit = parseInt(args[++i], 10); break;
      case '--status': options.status = args[++i]; break;
      case '--customer': options.customer = args[++i]; break;
      case '--json': options.json = true; break;
      case '--help': options.help = true; break;
    }
  }
  
  return options;
}

function formatOrderList(orders: any[]): void {
  console.log('\n📦 订单列表\n');
  console.log('='.repeat(60));
  
  if (orders.length === 0) {
    console.log('暂无订单');
    return;
  }
  
  orders.forEach((order, index) => {
    console.log(`${index + 1}. 订单 ${order.display_id || order.id}`);
    console.log(`   客户：${order.email || 'N/A'}`);
    console.log(`   总额：¥${order.total / 100 || 0}`);
    console.log(`   状态：${order.fulfillment_status || 'N/A'}`);
    console.log(`   创建时间：${order.created_at}`);
    console.log('');
  });
  
  console.log(`共 ${orders.length} 个订单`);
}

function printHelp() {
  console.log(`
Medusa CLI - 查看订单列表

Usage:
  stigmergy eb-edu medusa order list [options]

Options:
  --page <number>      页码 (默认：1)
  --limit <number>     每页数量 (默认：20)
  --status <status>    按状态筛选 (pending, completed, cancelled)
  --customer <id>      按客户筛选
  --json               输出 JSON 格式
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa order list
  stigmergy eb-edu medusa order list --status pending
  stigmergy eb-edu medusa order list --customer cust_123
`);
}

main();
