#!/usr/bin/env node
/**
 * Medusa CLI - 创建客户
 * 
 * Usage:
 *   stigmergy eb-edu medusa customer create [options]
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

async function main() {
  const args = process.argv.slice(2);
  const customer = parseArgs(args);
  
  if (args.includes('--help') || !customer.email) {
    printHelp();
    process.exit(args.includes('--help') ? 0 : 1);
  }
  
  try {
    const response = await axios.post(
      `${API_BASE_URL}/api/v1/customers`,
      customer
    );
    
    const created = response.data.customer || response.data.data;
    
    if (args.includes('--json')) {
      console.log(JSON.stringify(created, null, 2));
    } else {
      console.log('\n✅ 客户已创建\n');
      console.log(`客户 ID: ${created.id}`);
      console.log(`姓名：${created.first_name || ''} ${created.last_name || ''}`);
      console.log(`邮箱：${created.email}`);
      console.log(`手机：${created.phone || '未填写'}`);
    }
    
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function parseArgs(args: string[]): any {
  const customer: any = {};
  
  for (let i = 0; i < args.length; i++) {
    switch (args[i]) {
      case '--email':
        customer.email = args[++i];
        break;
      case '--first-name':
        customer.first_name = args[++i];
        break;
      case '--last-name':
        customer.last_name = args[++i];
        break;
      case '--phone':
        customer.phone = args[++i];
        break;
    }
  }
  
  return customer;
}

function printHelp() {
  console.log(`
Medusa CLI - 创建客户

Usage:
  stigmergy eb-edu medusa customer create [options]

Options:
  --email <email>      客户邮箱 (必需)
  --first-name <name>  名字
  --last-name <name>   姓氏
  --phone <phone>      手机号
  --json               输出 JSON 格式
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa customer create --email "zhangsan@example.com" --first-name "张三"
  stigmergy eb-edu medusa customer create --email "lisi@example.com" --phone "13800138000"
`);
}

main();
