#!/usr/bin/env node
/**
 * Medusa CLI - 销售统计
 * 
 * Usage:
 *   stigmergy eb-edu medusa analytics sales [options]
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
    
    if (options.start_date) {
      params.append('start_date', options.start_date);
    }
    if (options.end_date) {
      params.append('end_date', options.end_date);
    }
    if (options.group_by) {
      params.append('group_by', options.group_by);
    }
    
    const response = await axios.get(
      `${API_BASE_URL}/api/v1/analytics/sales?${params.toString()}`
    );
    
    const analytics = response.data.data || response.data;
    
    if (options.json) {
      console.log(JSON.stringify(analytics, null, 2));
    } else {
      formatSalesAnalytics(analytics);
    }
    
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function parseArgs(args: string[]): any {
  const options: any = { json: false, help: false };
  
  for (let i = 0; i < args.length; i++) {
    switch (args[i]) {
      case '--start-date': options.start_date = args[++i]; break;
      case '--end-date': options.end_date = args[++i]; break;
      case '--group-by': options.group_by = args[++i]; break;
      case '--json': options.json = true; break;
      case '--help': options.help = true; break;
    }
  }
  
  return options;
}

function formatSalesAnalytics(analytics: any): void {
  console.log('\n📊 销售统计\n');
  console.log('='.repeat(60));
  
  console.log(`统计期间：${analytics.start_date} 至 ${analytics.end_date}`);
  console.log('');
  
  console.log('核心指标:');
  console.log(`  总销售额：¥${analytics.total_sales / 100 || 0}`);
  console.log(`  总订单数：${analytics.total_orders || 0}`);
  console.log(`  平均客单价：¥${analytics.average_order_value / 100 || 0}`);
  console.log(`  总商品数：${analytics.total_items_sold || 0}`);
  console.log('');
  
  if (analytics.by_period) {
    console.log('按时间统计:');
    analytics.by_period.forEach((period: any) => {
      console.log(`  ${period.period}: ¥${period.sales / 100} (${period.orders}单)`);
    });
    console.log('');
  }
  
  if (analytics.top_products) {
    console.log('畅销商品:');
    analytics.top_products.slice(0, 5).forEach((product: any, index: number) => {
      console.log(`  ${index + 1}. ${product.title}: ${product.quantity_sold}件`);
    });
    console.log('');
  }
  
  console.log('='.repeat(60));
}

function printHelp() {
  console.log(`
Medusa CLI - 销售统计

Usage:
  stigmergy eb-edu medusa analytics sales [options]

Options:
  --start-date <date>  开始日期 (YYYY-MM-DD)
  --end-date <date>    结束日期 (YYYY-MM-DD)
  --group-by <field>   分组统计 (day, week, month, product)
  --json               输出 JSON 格式
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa analytics sales
  stigmergy eb-edu medusa analytics sales --start-date 2026-03-01 --end-date 2026-03-31
  stigmergy eb-edu medusa analytics sales --group-by day
`);
}

main();
