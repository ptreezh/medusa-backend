#!/usr/bin/env node
/**
 * Medusa CLI - 商品变体管理
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0 || args[0] === '--help') {
    printHelp();
    process.exit(args[0] === '--help' ? 0 : 1);
  }
  
  const productId = args[0];
  const json = args.includes('--json');
  
  try {
    const response = await axios.get(`${API_BASE_URL}/api/v1/products/${productId}/variants`);
    const variants = response.data.variants || response.data.data;
    
    if (json) {
      console.log(JSON.stringify(variants, null, 2));
    } else {
      formatVariants(variants);
    }
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function formatVariants(variants: any[]): void {
  console.log('\n📦 商品变体\n');
  console.log('='.repeat(60));
  
  if (variants.length === 0) {
    console.log('暂无变体');
    return;
  }
  
  variants.forEach((variant, index) => {
    console.log(`${index + 1}. ${variant.title || variant.name}`);
    console.log(`   SKU: ${variant.sku || 'N/A'}`);
    console.log(`   价格：¥${variant.prices?.[0]?.amount / 100 || 0}`);
    console.log(`   库存：${variant.inventory_quantity || 0}件`);
    console.log('');
  });
  
  console.log(`共 ${variants.length} 个变体`);
}

function printHelp() {
  console.log(`
Medusa CLI - 商品变体管理

Usage:
  stigmergy eb-edu medusa product variants <product-id> [options]

Arguments:
  product-id           商品 ID

Options:
  --json               输出 JSON 格式
  --help               显示帮助信息

Examples:
  stigmergy eb-edu medusa product variants prod_123
  stigmergy eb-edu medusa product variants prod_123 --json
`);
}

main();
