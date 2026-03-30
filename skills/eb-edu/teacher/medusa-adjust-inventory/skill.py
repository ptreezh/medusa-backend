#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 调整库存

调用方式:
    stigmergy skill call eb-edu-medusa-adjust-inventory \\
        --item-id "inv_123" \\
        --quantity 50 \\
        --reason "新到货"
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
    if not args.item_id:
        return None
    
    cmd = f"stigmergy eb-edu medusa inventory adjust {args.item_id}"
    
    if args.quantity:
        cmd += f" --quantity {args.quantity}"
    if args.reason:
        cmd += f' --reason "{args.reason}"'
    
    return cmd


def execute_command(cmd):
    """执行 CLI 命令"""
    if not cmd:
        return {"success": False, "error": "缺少库存项 ID", "message": "参数错误"}
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            return {"success": True, "data": result.stdout, "message": "调整成功"}
        else:
            return {"success": False, "error": result.stderr}
    
    except Exception as e:
        return {"success": False, "error": str(e)}


def format_output(result, args):
    """格式化输出结果"""
    if result["success"]:
        output = ["## ✅ 库存已调整\n"]
        output.append(f"**库存项 ID**: {args.item_id}")
        qty = args.quantity or 0
        output.append(f"**调整数量**: {'+' if qty > 0 else ''}{qty}")
        if args.reason:
            output.append(f"**原因**: {args.reason}")
        return "\n".join(output)
    else:
        return f"❌ 调整失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="调整库存")
    parser.add_argument("--item-id", type=str, required=True, help="库存项 ID")
    parser.add_argument("--quantity", type=int, required=True, help="调整数量（正数增加，负数减少）")
    parser.add_argument("--reason", type=str, help="调整原因")
    
    args = parser.parse_args()
    
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
