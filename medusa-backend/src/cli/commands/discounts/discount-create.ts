#!/usr/bin/env node
/**
 * Medusa CLI - 创建优惠券
 * 
 * Usage:
 *   stigmergy eb-edu medusa discount create [options]
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

async function main() {
  const args = process.argv.slice(2);
  const discount = parseArgs(args);
  
  if (args.includes('--help') || !discount.code) {
    printHelp();
    process.exit(args.includes('--help') ? 0 : 1);
  }
  
  try {
    const response = await axios.post(
      `${API_BASE_URL}/api/v1/discounts`,
      discount
    );
    
    const created = response.data.discount || response.data.data;
    
    if (args.includes('--json')) {
      console.log(JSON.stringify(created, null, 2));
    } else {
      console.log('\n✅ 优惠券已创建\n');
      console.log(`代码：${created.code}`);
      console.log(`类型：${created.rule.type}`);
      console.log(`价值：${created.rule.value}`);
      console.log(`有效期：${created.starts_at} 至 ${created.ends_at || '无'}`);
    }
    
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function parseArgs(args: string[]): any {
  const discount: any = {};
  
  for (let i = 0; i < args.length; i++) {
    switch (args[i]) {
      case '--code':
        discount.code = args[++i];
        break;
      case '--type':
        discount.rule = discount.rule || {};
        discount.rule.type = args[++i];
        break;
      case '--value':
        discount.rule = discount.rule || {};
        discount.rule.value = parseInt(args[++i], 10);
        break;
      case '--starts-at':
        discount.starts_at = args[++i];
        break;
      case '--ends-at':
        discount.ends_at = args[++i];
        break;
      case '--usage-limit':
        discount.usage_limit = parseInt(args[++i], 10);
        break;
    }
  }
  
  // 默认值
  if (!discount.rule) {
    discount.rule = { type: 'percentage', value: 10 };
  }
  if (!discount.starts_at) {
    discount.starts_at = new Date().toISOString();
  }
  
  return discount;
}

function printHelp() {
  console.log(`
Medusa CLI - 创建优惠券

Usage:
  stigmergy eb-edu medusa discount create [options]

Options:
  --code <code>        优惠券代码 (必需)
  --type <type>        优惠类型 (percentage, fixed) 默认：percentage
  --value <number>     优惠值 默认：10
  --starts-at <date>   开始时间 (ISO 格式)
  --ends-at <date>     结束时间 (ISO 格式)
  --usage-limit <num>  使用次数限制
  --json               输出 JSON 格式
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa discount create --code SUMMER20 --type percentage --value 20
  stigmergy eb-edu medusa discount create --code SAVE50 --type fixed --value 50 --usage-limit 100
`);
}

main();
