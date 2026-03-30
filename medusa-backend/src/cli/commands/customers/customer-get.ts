#!/usr/bin/env node
/**
 * Medusa CLI - 查看客户详情
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0 || args[0] === '--help') {
    printHelp();
    process.exit(args[0] === '--help' ? 0 : 1);
  }
  
  const customerId = args[0];
  const json = args.includes('--json');
  
  try {
    const response = await axios.get(`${API_BASE_URL}/api/v1/customers/${customerId}`);
    const customer = response.data.customer || response.data.data;
    
    if (json) {
      console.log(JSON.stringify(customer, null, 2));
    } else {
      formatCustomer(customer);
    }
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function formatCustomer(customer: any): void {
  console.log('\n👥 客户详情\n');
  console.log('='.repeat(60));
  console.log(`客户 ID: ${customer.id}`);
  console.log(`姓名：${customer.first_name || ''} ${customer.last_name || ''}`);
  console.log(`邮箱：${customer.email}`);
  console.log(`手机：${customer.phone || '未填写'}`);
  console.log(`注册日期：${customer.created_at}`);
  
  if (customer.orders) {
    console.log(`\n订单数：${customer.orders.length}`);
  }
  
  console.log('');
}

function printHelp() {
  console.log(`
Medusa CLI - 查看客户详情

Usage:
  stigmergy eb-edu medusa customer get <customer-id> [options]

Arguments:
  customer-id          客户 ID

Options:
  --json               输出 JSON 格式
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa customer get cust_123
  stigmergy eb-edu medusa customer get cust_123 --json
`);
}

main();
