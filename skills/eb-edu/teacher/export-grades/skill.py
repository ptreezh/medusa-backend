#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 导出成绩

Usage:
    stigmergy skill call eb-edu-export-grades --file "./grades.xlsx"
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
    cmd = "stigmergy eb-edu grade export"
    if hasattr(args, 'file') and args.file:
        cmd += f' --file "{args.file}"'
    if hasattr(args, 'class_id') and args.class_id:
        cmd += f' --class-id "{args.class_id}"'
    if hasattr(args, 'format') and args.format:
        cmd += f' --format "{args.format}"'
    return cmd


def execute_command(cmd):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=60)
        if result.returncode == 0:
            try:
                data = json.loads(result.stdout)
                return {
                    "success": True,
                    "data": data,
                    "message": f"成绩已导出到 {data.get('file', '未知文件')}"
                }
            except:
                return {"success": True, "data": result.stdout, "message": "导出成功"}
        else:
            return {"success": False, "error": result.stderr, "message": "导出失败"}
    except Exception as e:
        return {"success": False, "error": str(e), "message": "执行异常"}


def format_output(result, args):
    if result["success"]:
        data = result["data"] if isinstance(result["data"], dict) else {}
        return f"""✅ 成绩导出成功

### 导出信息
- **文件**: {data.get('file', getattr(args, 'file', 'N/A'))}
- **格式**: {getattr(args, 'format', 'xlsx')}
- **记录数**: {data.get('count', 0)}条"""
    else:
        return f"❌ 导出失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="导出成绩")
    parser.add_argument("--file", type=str, required=True, help="导出文件路径")
    parser.add_argument("--class-id", type=str, help="班级 ID")
    parser.add_argument("--format", type=str, default="xlsx", choices=["xlsx", "csv"], help="导出格式")
    
    args = parser.parse_args()
    cmd = build_command(args)
    result = execute_command(cmd)
    cross_platform_print(format_output(result, args))
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
