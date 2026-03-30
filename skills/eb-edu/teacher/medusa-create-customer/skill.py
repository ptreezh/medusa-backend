#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 创建客户

调用方式:
    stigmergy skill call eb-edu-medusa-create-customer \\
        --email "zhangsan@example.com" \\
        --first-name "张三"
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
    cmd = "stigmergy eb-edu medusa customer create"
    
    if args.email:
        cmd += f' --email "{args.email}"'
    if args.first_name:
        cmd += f' --first-name "{args.first_name}"'
    if args.last_name:
        cmd += f' --last-name "{args.last_name}"'
    if args.phone:
        cmd += f' --phone "{args.phone}"'
    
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
        customer = result["data"]
        if isinstance(customer, str):
            try:
                customer = json.loads(customer)
            except:
                pass
        
        if isinstance(customer, dict):
            customer = customer.get("customer", customer.get("data", {}))
        
        output = ["## ✅ 客户已创建\n"]
        output.append(f"**客户 ID**: {customer.get('id', 'N/A')}")
        output.append(f"**姓名**: {customer.get('first_name', '')} {customer.get('last_name', '')}")
        output.append(f"**邮箱**: {customer.get('email', args.email)}")
        if customer.get('phone'):
            output.append(f"**手机**: {customer.get('phone')}")
        
        return "\n".join(output)
    else:
        return f"❌ 创建失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="创建客户")
    parser.add_argument("--email", type=str, required=True, help="客户邮箱")
    parser.add_argument("--first-name", type=str, help="名字")
    parser.add_argument("--last-name", type=str, help="姓氏")
    parser.add_argument("--phone", type=str, help="手机号")
    
    args = parser.parse_args()
    
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
