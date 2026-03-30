#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 查看客户详情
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
    if not args.customer_id:
        return None
    cmd = f"stigmergy eb-edu medusa customer get {args.customer_id}"
    return cmd


def execute_command(cmd):
    if not cmd:
        return {"success": False, "error": "缺少客户 ID", "message": "参数错误"}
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
    if result["success"]:
        customer = result["data"]
        if isinstance(customer, str):
            try:
                customer = json.loads(customer)
            except:
                pass
        if isinstance(customer, dict):
            customer = customer.get("customer", customer.get("data", {}))
        
        output = ["## 👥 客户详情\n"]
        output.append(f"**客户 ID**: {customer.get('id', 'N/A')}")
        output.append(f"**姓名**: {customer.get('first_name', '')} {customer.get('last_name', '')}")
        output.append(f"**邮箱**: {customer.get('email', 'N/A')}")
        if customer.get('phone'):
            output.append(f"**手机**: {customer.get('phone', 'N/A')}")
        output.append(f"**注册日期**: {customer.get('created_at', 'N/A')}")
        return "\n".join(output)
    else:
        return f"❌ 查询失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="查看客户详情")
    parser.add_argument("--customer-id", type=str, required=True, help="客户 ID")
    args = parser.parse_args()
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
