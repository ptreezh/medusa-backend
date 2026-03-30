#!/usr/bin/env node
/**
 * Medusa CLI - 客户分组管理
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0 || args[0] === '--help') {
    printHelp();
    process.exit(args[0] === '--help' ? 0 : 1);
  }
  
  const action = args[0];
  const json = args.includes('--json');
  
  try {
    if (action === 'list') {
      const response = await axios.get(`${API_BASE_URL}/api/v1/customer-groups`);
      const groups = response.data.customer_groups || response.data.data;
      
      if (json) {
        console.log(JSON.stringify(groups, null, 2));
      } else {
        formatGroups(groups);
      }
    } else if (action === 'create') {
      const name = args[args.indexOf('--name') + 1];
      if (!name) {
        console.error('Error: 需要指定分组名称 --name');
        process.exit(1);
      }
      const response = await axios.post(`${API_BASE_URL}/api/v1/customer-groups`, { name });
      const group = response.data.customer_group || response.data.data;
      console.log(`✅ 客户分组已创建：${group.name} (ID: ${group.id})`);
    } else {
      printHelp();
      process.exit(1);
    }
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function formatGroups(groups: any[]): void {
  console.log('\n👥 客户分组\n');
  console.log('='.repeat(60));
  
  if (groups.length === 0) {
    console.log('暂无客户分组');
    return;
  }
  
  groups.forEach((group, index) => {
    console.log(`${index + 1}. ${group.name}`);
    console.log(`   ID: ${group.id}`);
    console.log(`   客户数：${group.customers?.length || 0}`);
    console.log('');
  });
  
  console.log(`共 ${groups.length} 个分组`);
}

function printHelp() {
  console.log(`
Medusa CLI - 客户分组管理

Usage:
  stigmergy eb-edu medusa customer groups <action> [options]

Actions:
  list               查看客户分组列表
  create             创建客户分组

Options:
  --name <name>      分组名称 (create 动作必需)
  --json             输出 JSON 格式
  --help             显示帮助信息

Examples:
  stigmergy eb-edu medusa customer groups list
  stigmergy eb-edu medusa customer groups create --name "VIP 客户"
`);
}

main();
