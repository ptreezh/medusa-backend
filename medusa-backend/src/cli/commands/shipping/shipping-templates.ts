#!/usr/bin/env node
/**
 * Medusa CLI - 运费模板管理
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
      const response = await axios.get(`${API_BASE_URL}/api/v1/shipping-options`);
      const options = response.data.shipping_options || response.data.data;
      
      if (json) {
        console.log(JSON.stringify(options, null, 2));
      } else {
        formatOptions(options);
      }
    } else {
      printHelp();
      process.exit(1);
    }
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function formatOptions(options: any[]): void {
  console.log('\n📦 运费模板\n');
  console.log('='.repeat(60));
  
  if (options.length === 0) {
    console.log('暂无运费模板');
    return;
  }
  
  options.forEach((option, index) => {
    console.log(`${index + 1}. **${option.name}**`);
    console.log(`   ID: ${option.id}`);
    console.log(`   价格：¥${option.amount / 100}`);
    console.log(`   区域：${option.region?.name || '全局'}`);
    console.log('');
  });
  
  console.log(`共 ${options.length} 个运费模板`);
}

function printHelp() {
  console.log(`
Medusa CLI - 运费模板管理

Usage:
  stigmergy eb-edu medusa shipping templates <action>

Actions:
  list               查看运费模板列表

Options:
  --json             输出 JSON 格式
  --help             显示帮助信息

Examples:
  stigmergy eb-edu medusa shipping templates list
`);
}

main();
