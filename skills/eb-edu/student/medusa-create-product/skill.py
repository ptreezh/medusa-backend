#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 在 Medusa 平台创建商品

Usage:
    stigmergy skill call eb-edu-medusa-create-product \\
        --title "夏季连衣裙" \\
        --price 199 \\
        --category "女装"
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
    cmd = "stigmergy eb-edu medusa product create"
    cmd += f' --title "{args.title}"'
    cmd += f' --price {args.price}'
    
    if hasattr(args, 'category') and args.category:
        cmd += f' --category "{args.category}"'
    
    if hasattr(args, 'description') and args.description:
        cmd += f' --description "{args.description}"'
    
    if hasattr(args, 'inventory') and args.inventory:
        cmd += f' --inventory {args.inventory}'
    
    if hasattr(args, 'sku') and args.sku:
        cmd += f' --sku "{args.sku}"'
    
    return cmd


def execute_command(cmd):
    """执行 CLI 命令"""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            try:
                data = json.loads(result.stdout)
                return {
                    "success": True,
                    "data": data,
                    "message": "商品创建成功"
                }
            except json.JSONDecodeError:
                return {
                    "success": True,
                    "data": result.stdout,
                    "message": "商品创建成功"
                }
        else:
            return {
                "success": False,
                "error": result.stderr,
                "message": "创建失败"
            }
    
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "执行异常"
        }


def format_output(result, args):
    """格式化输出"""
    if result["success"]:
        data = result["data"] if isinstance(result["data"], dict) else {}
        
        output = []
        output.append("✅ 商品创建成功")
        output.append("")
        output.append("### 商品信息")
        output.append(f"- **商品 ID**: {data.get('id', 'N/A')}")
        output.append(f"- **标题**: {args.title}")
        output.append(f"- **价格**: ¥{args.price}")
        
        if hasattr(args, 'category') and args.category:
            output.append(f"- **类别**: {args.category}")
        
        if hasattr(args, 'inventory') and args.inventory:
            output.append(f"- **库存**: {args.inventory}件")
        
        return "\n".join(output)
    else:
        output = []
        output.append("❌ 创建失败")
        output.append("")
        output.append(f"**错误**: {result.get('error', '未知错误')}")
        return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(description="创建商品")
    parser.add_argument("--title", type=str, required=True, help="商品标题")
    parser.add_argument("--price", type=float, required=True, help="商品价格")
    parser.add_argument("--category", type=str, default="", help="商品类别")
    parser.add_argument("--description", type=str, default="", help="商品描述")
    parser.add_argument("--inventory", type=int, default=100, help="库存数量")
    parser.add_argument("--sku", type=str, default="", help="SKU 编码")
    
    args = parser.parse_args()
    
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
