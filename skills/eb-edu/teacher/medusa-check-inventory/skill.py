#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 查询库存

调用方式:
    stigmergy skill call eb-edu-medusa-check-inventory \\
        --low-stock 10
"""

import json

# 导入跨平台工具
import os
import sys

# 添加 skill_utils 到路径
script_dir = os.path.dirname(os.path.abspath(__file__))
utils_path = os.path.join(script_dir, "..", "..")
if utils_path not in sys.path:
    sys.path.insert(0, utils_path)

try:
    from skill_utils import (
        cross_platform_print,
        cross_platform_input,
        safe_json_loads,
        run_command_safe,
        get_resource_path
    )
except ImportError:
    # 备用函数
    def cross_platform_cross_platform_print(text):
        cross_platform_print(text)
    def cross_platform_cross_platform_input(prompt):
        cross_platform_print(prompt)
        return cross_platform_input()
    def safe_json_loads(json_str):
        import json
        try:
            return json.loads(json_str)
        except:
            return {}
    def run_command_safe(command, timeout=30):
        import subprocess
        try:
            result = subprocess.run(
                command, shell=True, capture_output=True,
                text=True, timeout=timeout, encoding='utf-8'
            )
            return (result.returncode == 0, result.stdout, result.stderr)
        except:
            return (False, "", "Error")
    def get_resource_path(relative_path):
        return os.path.join(script_dir, relative_path)

import sys
import subprocess
import argparse


def build_command(args):
    """构建 CLI 命令"""
    cmd = "stigmergy eb-edu medusa inventory check"
    
    if args.product:
        cmd += f" --product {args.product}"
    if args.warehouse:
        cmd += f" --warehouse {args.warehouse}"
    if args.low_stock:
        cmd += f" --low-stock {args.low_stock}"
    
    return cmd


def execute_command(cmd):
    """执行 CLI 命令"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            try:
                return {"success": True, "data": json.loads(result.stdout)}
            except:
                return {"success": True, "data": result.stdout}
        else:
            return {"success": False, "error": result.stderr}
    
    except Exception as e:
        return {"success": False, "error": str(e)}


def format_output(result, args):
    """格式化输出结果"""
    if result["success"]:
        items = result["data"]
        if isinstance(items, str):
            try:
                items = json.loads(items)
            except:
                pass
        
        if isinstance(items, dict):
            items = items.get("items", items.get("data", {}).get("items", []))
        
        output = ["## 📦 库存查询\n"]
        
        if not items:
            output.append("暂无库存数据")
        else:
            low_stock_count = 0
            threshold = args.low_stock or 0
            
            for i, item in enumerate(items[:10], 1):
                qty = item.get("inventory_quantity", 0)
                is_low = qty <= threshold
                if is_low:
                    low_stock_count += 1
                
                output.append(f"{i}. {item.get('product_title', item.get('title', 'N/A'))}")
                output.append(f"   SKU: {item.get('sku', 'N/A')}")
                output.append(f"   库存：{qty}件{' ⚠️ 库存不足' if is_low else ''}")
                output.append("")
            
            output.append(f"\n共 {len(items)} 件商品")
            if low_stock_count > 0:
                output.append(f"⚠️  {low_stock_count} 件商品库存不足（≤{threshold}件）")
        
        return "\n".join(output)
    else:
        return f"❌ 查询失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="查询库存")
    parser.add_argument("--product", type=str, help="商品 ID")
    parser.add_argument("--warehouse", type=str, help="仓库 ID")
    parser.add_argument("--low-stock", type=int, help="显示库存低于此值的商品")
    
    args = parser.parse_args()
    
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
