#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 客户分组管理

调用方式:
    stigmergy skill call eb-edu-medusa-customer-groups --action list
    stigmergy skill call eb-edu-medusa-customer-groups --action create --name "VIP 客户"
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
    if not args.action:
        return None
    
    cmd = f"stigmergy eb-edu medusa customer groups {args.action}"
    
    if args.name:
        cmd += f' --name "{args.name}"'
    
    return cmd


def execute_command(cmd):
    """执行 CLI 命令"""
    if not cmd:
        return {"success": False, "error": "缺少动作参数", "message": "参数错误"}
    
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
        if args.action == "list":
            groups = result["data"]
            if isinstance(groups, str):
                try:
                    groups = json.loads(groups)
                except:
                    pass
            if isinstance(groups, dict):
                groups = groups.get("customer_groups", groups.get("data", []))
            
            output = ["## 👥 客户分组\n"]
            if not groups:
                output.append("暂无客户分组")
            else:
                for i, group in enumerate(groups[:10], 1):
                    output.append(f"{i}. **{group.get('name', 'N/A')}**")
                    output.append(f"   ID: {group.get('id', 'N/A')}")
                    output.append(f"   客户数：{len(group.get('customers', []))}")
                    output.append("")
            output.append(f"\n共 {len(groups)} 个分组")
            return "\n".join(output)
        
        elif args.action == "create":
            return f"## ✅ 客户分组已创建\n\n**分组名称**: {args.name}"
        else:
            return f"## ✅ 操作成功\n\n{result['data']}"
    else:
        return f"❌ 操作失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="客户分组管理")
    parser.add_argument("--action", type=str, required=True, choices=["list", "create"], help="动作（list=查看，create=创建）")
    parser.add_argument("--name", type=str, help="分组名称（create 动作必需）")
    args = parser.parse_args()
    
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
