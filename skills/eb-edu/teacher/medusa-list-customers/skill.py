#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 查看客户列表

调用方式:
    stigmergy skill call eb-edu-medusa-list-customers \\
        --page 1 \\
        --limit 20 \\
        --q "张三"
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
    cmd = "stigmergy eb-edu medusa customer list"
    
    if args.page and args.page != 1:
        cmd += f" --page {args.page}"
    if args.limit and args.limit != 20:
        cmd += f" --limit {args.limit}"
    if args.q:
        cmd += f' --q "{args.q}"'
    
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
        customers = result["data"]
        if isinstance(customers, str):
            try:
                customers = json.loads(customers)
            except:
                pass
        
        if isinstance(customers, dict):
            customers = customers.get("customers", customers.get("data", {}).get("customers", []))
        
        output = ["## 👥 客户列表\n"]
        
        if not customers:
            output.append("暂无客户")
        else:
            for i, customer in enumerate(customers[:10], 1):
                name = f"{customer.get('first_name', '')} {customer.get('last_name', '')}".strip() or "N/A"
                email = customer.get('email', 'N/A')
                phone = customer.get('phone', '未填写')
                
                output.append(f"{i}. {name}")
                output.append(f"   邮箱：{email}")
                output.append(f"   手机：{phone}")
                output.append("")
        
        output.append(f"\n共 {len(customers)} 个客户")
        return "\n".join(output)
    else:
        return f"❌ 查询失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="查看客户列表")
    parser.add_argument("--page", type=int, default=1, help="页码")
    parser.add_argument("--limit", type=int, default=20, help="每页数量")
    parser.add_argument("--q", type=str, help="搜索关键词")
    
    args = parser.parse_args()
    
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
