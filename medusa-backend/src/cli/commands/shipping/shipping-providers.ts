#!/usr/bin/env node
/**
 * Medusa CLI - 物流公司管理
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
      const response = await axios.get(`${API_BASE_URL}/api/v1/shipping-providers`);
      const providers = response.data.shipping_providers || response.data.data;
      
      if (json) {
        console.log(JSON.stringify(providers, null, 2));
      } else {
        formatProviders(providers);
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

function formatProviders(providers: any[]): void {
  console.log('\n🚚 物流公司\n');
  console.log('='.repeat(60));
  
  if (providers.length === 0) {
    console.log('暂无物流公司');
    return;
  }
  
  providers.forEach((provider, index) => {
    console.log(`${index + 1}. **${provider.name}**`);
    console.log(`   ID: ${provider.id}`);
    console.log(`   代码：${provider.code}`);
    console.log(`   网址：${provider.url || '无'}`);
    console.log('');
  });
  
  console.log(`共 ${providers.length} 个物流公司`);
}

function printHelp() {
  console.log(`
Medusa CLI - 物流公司管理

Usage:
  stigmergy eb-edu medusa shipping providers <action>

Actions:
  list               查看物流公司列表

Options:
  --json             输出 JSON 格式
  --help             显示帮助信息

Examples:
  stigmergy eb-edu medusa shipping providers list
`);
}

main();
