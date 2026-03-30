#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 更新订单状态

调用方式:
    stigmergy skill call eb-edu-medusa-update-order \\
        --order-id "order_123" \\
        --status "shipped"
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
    if not args.order_id or not args.status:
        return None
    
    cmd = f"stigmergy eb-edu medusa order update-status {args.order_id} --status {args.status}"
    return cmd


def execute_command(cmd):
    """执行 CLI 命令"""
    if not cmd:
        return {"success": False, "error": "缺少订单 ID 或状态", "message": "参数错误"}
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            return {"success": True, "data": result.stdout, "message": "更新成功"}
        else:
            return {"success": False, "error": result.stderr}
    
    except Exception as e:
        return {"success": False, "error": str(e)}


def format_output(result, args):
    """格式化输出结果"""
    if result["success"]:
        output = ["## ✅ 订单状态已更新\n"]
        output.append(f"**订单号**: {args.order_id}")
        output.append(f"**新状态**: {args.status}")
        return "\n".join(output)
    else:
        return f"❌ 更新失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="更新订单状态")
    parser.add_argument("--order-id", type=str, required=True, help="订单 ID")
    parser.add_argument("--status", type=str, required=True, 
                       choices=["pending", "processing", "shipped", "delivered", "cancelled"],
                       help="新状态")
    
    args = parser.parse_args()
    
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
