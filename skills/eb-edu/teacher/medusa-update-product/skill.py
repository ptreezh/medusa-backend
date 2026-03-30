#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 更新商品信息

调用方式:
    stigmergy skill call eb-edu-medusa-update-product \\
        --product-id "prod_123" \\
        --title "新款连衣裙" \\
        --price 199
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
    
    cmd = f"stigmergy eb-edu medusa product update {args.product_id}"
    
    if args.title:
        cmd += f' --title "{args.title}"'
    if args.description:
        cmd += f' --description "{args.description}"'
    if args.price:
        cmd += f' --price {args.price}'
    if args.inventory:
        cmd += f' --inventory {args.inventory}'
    if args.status:
        cmd += f' --status "{args.status}"'
    
    return cmd


def execute_command(cmd):
    """执行 CLI 命令"""
    if not cmd:
        return {"success": False, "error": "缺少商品 ID", "message": "参数错误"}
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            return {"success": True, "data": result.stdout, "message": "更新成功"}
        else:
            return {"success": False, "error": result.stderr, "message": "更新失败"}
    
    except Exception as e:
        return {"success": False, "error": str(e), "message": "执行异常"}


def format_output(result, args):
    """格式化输出结果"""
    if result["success"]:
        output = ["## ✅ 商品已更新\n"]
        output.append(f"**商品 ID**: {args.product_id}")
        if args.title:
            output.append(f"**新标题**: {args.title}")
        if args.price:
            output.append(f"**新价格**: ¥{args.price}")
        if args.inventory:
            output.append(f"**新库存**: {args.inventory}件")
        if args.status:
            output.append(f"**状态**: {args.status}")
        return "\n".join(output)
    else:
        return f"❌ 更新失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="更新商品信息")
    parser.add_argument("--product-id", type=str, required=True, help="商品 ID")
    parser.add_argument("--title", type=str, help="新标题")
    parser.add_argument("--description", type=str, help="新描述")
    parser.add_argument("--price", type=int, help="新价格")
    parser.add_argument("--inventory", type=int, help="新库存")
    parser.add_argument("--status", type=str, choices=["draft", "published"], help="状态")
    
    args = parser.parse_args()
    
    # 至少需要一个更新参数
    if not any([args.title, args.description, args.price, args.inventory, args.status]):
        cross_platform_print("❌ 错误：至少需要一个更新参数")
        cross_platform_print("\n可用参数：--title, --description, --price, --inventory, --status")
        return 1
    
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
