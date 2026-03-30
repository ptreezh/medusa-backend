#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 取消订单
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
    if not args.order_id:
        return None
    cmd = f"stigmergy eb-edu medusa order cancel {args.order_id}"
    if args.reason:
        cmd += f' --reason "{args.reason}"'
    return cmd


def execute_command(cmd):
    if not cmd:
        return {"success": False, "error": "缺少订单 ID", "message": "参数错误"}
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            return {"success": True, "data": result.stdout, "message": "取消成功"}
        else:
            return {"success": False, "error": result.stderr}
    except Exception as e:
        return {"success": False, "error": str(e)}


def format_output(result, args):
    if result["success"]:
        return f"## ✅ 订单已取消\n\n**订单号**: {args.order_id}\n**取消原因**: {args.reason or '客户取消'}"
    else:
        return f"❌ 取消失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="取消订单")
    parser.add_argument("--order-id", type=str, required=True, help="订单 ID")
    parser.add_argument("--reason", type=str, default="客户取消", help="取消原因")
    args = parser.parse_args()
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
