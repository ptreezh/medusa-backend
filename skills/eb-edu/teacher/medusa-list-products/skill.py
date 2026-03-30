#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 查看商品列表

调用方式:
    stigmergy skill call eb-edu-medusa-list-products \\
        --page 1 \\
        --limit 20 \\
        --q "连衣裙"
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
    cmd = "stigmergy eb-edu medusa product list"
    
    if args.page and args.page != 1:
        cmd += f" --page {args.page}"
    if args.limit and args.limit != 20:
        cmd += f" --limit {args.limit}"
    if args.category:
        cmd += f" --category {args.category}"
    if args.status:
        cmd += f" --status {args.status}"
    if args.q:
        cmd += f" --q \"{args.q}\""
    if args.json:
        cmd += " --json"
    
    return cmd


def execute_command(cmd):
    """执行 CLI 命令"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            try:
                data = json.loads(result.stdout)
                return {
                    "success": True,
                    "data": data,
                    "message": "查询成功"
                }
            except json.JSONDecodeError:
                return {
                    "success": True,
                    "data": result.stdout,
                    "message": "查询成功"
                }
        else:
            return {
                "success": False,
                "error": result.stderr,
                "message": "查询失败"
            }
    
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "error": "命令执行超时",
            "message": "timeout"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "执行异常"
        }


def format_output(result, args):
    """格式化输出结果"""
    if result["success"]:
        products = result["data"]
        
        # 如果是字符串，尝试解析
        if isinstance(products, str):
            try:
                products = json.loads(products)
            except:
                pass
        
        # 从不同格式中提取商品列表
        if isinstance(products, dict):
            products = products.get("products", products.get("data", {}).get("products", []))
        
        if not isinstance(products, list):
            products = [products]
        
        output = ["## 📦 商品列表\n"]
        
        if not products:
            output.append("暂无商品")
        else:
            for i, product in enumerate(products[:10], 1):
                title = product.get("title", "N/A")
                price = product.get("price", product.get("variants", [{}])[0].get("prices", [{}])[0].get("amount", 0) / 100 if product.get("variants") else 0)
                inventory = product.get("inventory_quantity", 0)
                status = product.get("status", "N/A")
                
                output.append(f"{i}. **{title}**")
                output.append(f"   - 价格：¥{price}")
                output.append(f"   - 库存：{inventory}件")
                output.append(f"   - 状态：{status}")
                output.append("")
            
            if len(products) > 10:
                output.append(f"... 还有 {len(products) - 10} 件商品")
        
        output.append(f"\n共 {len(products)} 件商品")
        
        return "\n".join(output)
    else:
        output = ["❌ 查询失败\n"]
        output.append(f"**错误**: {result.get('error', '未知错误')}")
        return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(description="查看商品列表")
    
    parser.add_argument("--page", type=int, default=1, help="页码")
    parser.add_argument("--limit", type=int, default=20, help="每页数量")
    parser.add_argument("--category", type=str, help="分类 ID")
    parser.add_argument("--status", type=str, help="状态 (draft, published)")
    parser.add_argument("--q", type=str, help="搜索关键词")
    parser.add_argument("--json", action="store_true", help="输出 JSON 格式")
    
    args = parser.parse_args()
    
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
