#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 创建考试

Usage:
    stigmergy skill call eb-edu-create-exam \\
        --title "期末考试" \\
        --start-time "2026-06-20 09:00" \\
        --end-time "2026-06-20 11:00"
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
    cmd = "stigmergy eb-edu exam create"
    cmd += f' --title "{args.title}"'
    cmd += f' --start-time "{args.start_time}"'
    cmd += f' --end-time "{args.end_time}"'
    if hasattr(args, 'type') and args.type:
        cmd += f' --type "{args.type}"'
    return cmd


def execute_command(cmd):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            try:
                return {"success": True, "data": json.loads(result.stdout), "message": "考试创建成功"}
            except:
                return {"success": True, "data": result.stdout, "message": "考试创建成功"}
        else:
            return {"success": False, "error": result.stderr, "message": "创建失败"}
    except Exception as e:
        return {"success": False, "error": str(e), "message": "执行异常"}


def format_output(result, args):
    if result["success"]:
        data = result["data"] if isinstance(result["data"], dict) else {}
        return f"""✅ 考试已创建

### 考试信息
- **考试 ID**: {data.get('id', 'N/A')}
- **标题**: {args.title}
- **开始时间**: {args.start_time}
- **结束时间**: {args.end_time}
- **类型**: {getattr(args, 'type', 'practical')}"""
    else:
        return f"❌ 创建失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="创建考试")
    parser.add_argument("--title", type=str, required=True, help="考试标题")
    parser.add_argument("--start-time", type=str, required=True, help="开始时间")
    parser.add_argument("--end-time", type=str, required=True, help="结束时间")
    parser.add_argument("--type", type=str, default="practical", help="考试类型")
    
    args = parser.parse_args()
    cmd = build_command(args)
    result = execute_command(cmd)
    cross_platform_print(format_output(result, args))
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
