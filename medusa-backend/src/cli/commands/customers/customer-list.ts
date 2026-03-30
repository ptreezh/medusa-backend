#!/usr/bin/env node
/**
 * Medusa CLI - 查看客户列表
 * 
 * Usage:
 *   stigmergy eb-edu medusa customer list [options]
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
    
    if (options.q) {
      params.append('q', options.q);
    }
    
    const response = await axios.get(
      `${API_BASE_URL}/api/v1/customers?${params.toString()}`
    );
    
    const customers = response.data.customers || response.data.data?.customers || [];
    
    if (options.json) {
      console.log(JSON.stringify(customers, null, 2));
    } else {
      formatCustomerList(customers);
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
      case '--q': options.q = args[++i]; break;
      case '--json': options.json = true; break;
      case '--help': options.help = true; break;
    }
  }
  
  return options;
}

function formatCustomerList(customers: any[]): void {
  console.log('\n👥 客户列表\n');
  console.log('='.repeat(60));
  
  if (customers.length === 0) {
    console.log('暂无客户');
    return;
  }
  
  customers.forEach((customer, index) => {
    console.log(`${index + 1}. ${customer.first_name || ''} ${customer.last_name || ''}`);
    console.log(`   邮箱：${customer.email}`);
    console.log(`   手机：${customer.phone || '未填写'}`);
    console.log(`   注册日期：${customer.created_at}`);
    console.log('');
  });
  
  console.log(`共 ${customers.length} 个客户`);
}

function printHelp() {
  console.log(`
Medusa CLI - 查看客户列表

Usage:
  stigmergy eb-edu medusa customer list [options]

Options:
  --page <number>      页码 (默认：1)
  --limit <number>     每页数量 (默认：20)
  --q <query>          搜索关键词
  --json               输出 JSON 格式
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa customer list
  stigmergy eb-edu medusa customer list --q "张三"
`);
}

main();
