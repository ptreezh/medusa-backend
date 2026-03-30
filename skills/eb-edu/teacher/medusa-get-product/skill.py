#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 查看商品详情

调用方式:
    stigmergy skill call eb-edu-medusa-get-product \\
        --product-id "prod_123"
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
    if not args.product_id:
        return None
    cmd = f"stigmergy eb-edu medusa product get {args.product_id}"
    if args.include_variants:
        cmd += " --include-variants"
    if args.json:
        cmd += " --json"
    return cmd


def execute_command(cmd):
    """执行 CLI 命令"""
    if not cmd:
        return {"success": False, "error": "缺少商品 ID", "message": "参数错误"}
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            try:
                data = json.loads(result.stdout)
                return {"success": True, "data": data, "message": "查询成功"}
            except:
                return {"success": True, "data": result.stdout, "message": "查询成功"}
        else:
            return {"success": False, "error": result.stderr, "message": "查询失败"}
    
    except Exception as e:
        return {"success": False, "error": str(e), "message": "执行异常"}


def format_output(result, args):
    """格式化输出结果"""
    if result["success"]:
        product = result["data"]
        
        if isinstance(product, str):
            try:
                product = json.loads(product)
            except:
                pass
        
        if isinstance(product, dict):
            product = product.get("product", product.get("data", {}))
        
        output = ["## 📦 商品详情\n"]
        output.append(f"**标题**: {product.get('title', 'N/A')}")
        output.append(f"**ID**: {product.get('id', 'N/A')}")
        output.append(f"**描述**: {product.get('description', '无')}")
        output.append(f"**状态**: {product.get('status', 'N/A')}")
        output.append(f"**价格**: ¥{product.get('price', 0)}")
        output.append(f"**库存**: {product.get('inventory_quantity', 0)}件")
        
        if product.get('variants') and args.include_variants:
            output.append("\n### 商品变体")
            for variant in product['variants'][:5]:
                output.append(f"- {variant.get('title', 'N/A')}: ¥{variant.get('prices', [{}])[0].get('amount', 0) / 100} (库存：{variant.get('inventory_quantity', 0)})")
        
        return "\n".join(output)
    else:
        return f"❌ 查询失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="查看商品详情")
    parser.add_argument("--product-id", type=str, required=True, help="商品 ID")
    parser.add_argument("--include-variants", action="store_true", help="包含商品变体")
    parser.add_argument("--json", action="store_true", help="输出 JSON 格式")
    
    args = parser.parse_args()
    
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
