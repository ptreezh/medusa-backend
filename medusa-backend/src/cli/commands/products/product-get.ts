#!/usr/bin/env node
/**
 * Medusa CLI - 查看商品详情
 * 
 * Usage:
 *   stigmergy eb-edu medusa product get <product-id> [options]
 */

import axios from 'axios';

const API_BASE_URL = process.env.MEDUSA_API_URL || 'http://localhost:9000';

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0 || args[0] === '--help' || args[0] === '-h') {
    printHelp();
    process.exit(args[0] === '--help' ? 0 : 1);
  }
  
  const productId = args[0];
  const includeVariants = args.includes('--include-variants');
  const json = args.includes('--json');
  
  try {
    const response = await axios.get(
      `${API_BASE_URL}/api/v1/products/${productId}`
    );
    
    const product = response.data.product || response.data.data;
    
    if (json) {
      console.log(JSON.stringify(product, null, 2));
    } else {
      formatProductDetail(product, includeVariants);
    }
    
  } catch (error: any) {
    console.error('Error:', error.response?.data?.message || error.message);
    process.exit(1);
  }
}

function formatProductDetail(product: any, includeVariants: boolean = false): void {
  console.log('\n📦 商品详情\n');
  console.log('='.repeat(60));
  console.log(`标题：${product.title}`);
  console.log(`ID: ${product.id}`);
  console.log(`描述：${product.description || '无'}`);
  console.log(`状态：${product.status}`);
  console.log(`创建时间：${product.created_at}`);
  console.log(`更新时间：${product.updated_at}`);
  
  if (product.variants && includeVariants) {
    console.log('\n商品变体:');
    product.variants.forEach((variant: any, index: number) => {
      console.log(`  ${index + 1}. ${variant.title}`);
      console.log(`     SKU: ${variant.sku || 'N/A'}`);
      console.log(`     价格：¥${variant.prices?.[0]?.amount / 100 || 0}`);
      console.log(`     库存：${variant.inventory_quantity || 0}`);
    });
  }
  
  if (product.images) {
    console.log(`\n图片：${product.images.length} 张`);
  }
  
  if (product.categories) {
    console.log(`分类：${product.categories.map((c: any) => c.name).join(', ')}`);
  }
  
  console.log('');
}

function printHelp() {
  console.log(`
Medusa CLI - 查看商品详情

Usage:
  stigmergy eb-edu medusa product get <product-id> [options]

Arguments:
  product-id           商品 ID

Options:
  --include-variants   包含商品变体信息
  --json               输出 JSON 格式
  --help, -h           显示帮助信息

Examples:
  stigmergy eb-edu medusa product get prod_123
  stigmergy eb-edu medusa product get prod_123 --include-variants
  stigmergy eb-edu medusa product get prod_123 --json
`);
}

main();
