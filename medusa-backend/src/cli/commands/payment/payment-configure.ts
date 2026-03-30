#!/usr/bin/env node
/**
 * Medusa CLI - 支付配置管理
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
      const response = await axios.get(`${API_BASE_URL}/api/v1/payment-providers`);
      const providers = response.data.payment_providers || response.data.data;
      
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
  console.log('\n💳 支付配置\n');
  console.log('='.repeat(60));
  
  if (providers.length === 0) {
    console.log('暂无支付配置');
    return;
  }
  
  providers.forEach((provider, index) => {
    console.log(`${index + 1}. **${provider.name}**`);
    console.log(`   ID: ${provider.id}`);
    console.log(`   状态：${provider.is_enabled ? '✅ 已启用' : '❌ 已禁用'}`);
    console.log('');
  });
  
  console.log(`共 ${providers.length} 个支付方式`);
}

function printHelp() {
  console.log(`
Medusa CLI - 支付配置管理

Usage:
  stigmergy eb-edu medusa payment configure <action>

Actions:
  list               查看支付配置列表

Options:
  --json             输出 JSON 格式
  --help             显示帮助信息

Examples:
  stigmergy eb-edu medusa payment configure list
`);
}

main();
