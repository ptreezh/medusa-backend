#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 创建订单

Usage:
    stigmergy skill call eb-edu-medusa-create-order \\
        --customer-id "cust_001" \\
        --items "prod_001:2,prod_002:1"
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
    cmd = "stigmergy eb-edu medusa order create"
    if hasattr(args, 'customer_id') and args.customer_id:
        cmd += f' --customer-id "{args.customer_id}"'
    if hasattr(args, 'items') and args.items:
        cmd += f' --items "{args.items}"'
    if hasattr(args, 'shipping_address') and args.shipping_address:
        cmd += f' --shipping-address "{args.shipping_address}"'
    return cmd


def execute_command(cmd):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            try:
                return {"success": True, "data": json.loads(result.stdout), "message": "订单创建成功"}
            except:
                return {"success": True, "data": result.stdout, "message": "订单创建成功"}
        else:
            return {"success": False, "error": result.stderr, "message": "创建失败"}
    except Exception as e:
        return {"success": False, "error": str(e), "message": "执行异常"}


def format_output(result, args):
    if result["success"]:
        data = result["data"] if isinstance(result["data"], dict) else {}
        output = ["✅ 订单创建成功\n", "### 订单信息"]
        output.append(f"- **订单 ID**: {data.get('id', 'N/A')}")
        output.append(f"- **客户**: {data.get('customer_id', getattr(args, 'customer_id', 'N/A'))}")
        output.append(f"- **总额**: ¥{data.get('total', 0)}")
        output.append(f"- **状态**: {data.get('status', 'pending')}")
        return "\n".join(output)
    else:
        return f"❌ 创建失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="创建订单")
    parser.add_argument("--customer-id", type=str, required=True, help="客户 ID")
    parser.add_argument("--items", type=str, required=True, help="商品列表 (prod_id:qty,...)")
    parser.add_argument("--shipping-address", type=str, help="收货地址")
    
    args = parser.parse_args()
    cmd = build_command(args)
    result = execute_command(cmd)
    cross_platform_print(format_output(result, args))
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
