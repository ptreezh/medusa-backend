#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 删除商品

调用方式:
    stigmergy skill call eb-edu-medusa-delete-product \\
        --product-id "prod_123" \\
        --force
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
    
    cmd = f"stigmergy eb-edu medusa product delete {args.product_id}"
    
    if args.force:
        cmd += " --force"
    
    return cmd


def execute_command(cmd):
    """执行 CLI 命令"""
    if not cmd:
        return {"success": False, "error": "缺少商品 ID", "message": "参数错误"}
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            return {"success": True, "data": result.stdout, "message": "删除成功"}
        else:
            return {"success": False, "error": result.stderr, "message": "删除失败"}
    
    except Exception as e:
        return {"success": False, "error": str(e), "message": "执行异常"}


def format_output(result, args):
    """格式化输出结果"""
    if result["success"]:
        return f"## ✅ 商品已删除\n\n**商品 ID**: {args.product_id}"
    else:
        return f"❌ 删除失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="删除商品")
    parser.add_argument("--product-id", type=str, required=True, help="商品 ID")
    parser.add_argument("--force", action="store_true", help="确认删除（不提示）")
    
    args = parser.parse_args()
    
    if not args.force:
        cross_platform_print(f"⚠️  即将删除商品：{args.product_id}")
        cross_platform_print("此操作不可恢复！")
        cross_platform_print("\n如需确认删除，请添加 --force 参数")
        return 0
    
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
