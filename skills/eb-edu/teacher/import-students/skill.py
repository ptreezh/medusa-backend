#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 批量导入学生

Usage:
    stigmergy skill call eb-edu-import-students --file "./students.xlsx"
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
from pathlib import Path


def build_command(args):
    cmd = "stigmergy eb-edu student import-batch"
    if hasattr(args, 'file') and args.file:
        cmd += f' --file "{args.file}"'
    if hasattr(args, 'school_id') and args.school_id:
        cmd += f' --school-id "{args.school_id}"'
    return cmd


def execute_command(cmd):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120)
        if result.returncode == 0:
            try:
                data = json.loads(result.stdout)
                success_count = data.get('success_count', 0)
                fail_count = data.get('fail_count', 0)
                return {
                    "success": True,
                    "data": data,
                    "message": f"成功导入{success_count}名学生，失败{fail_count}名"
                }
            except:
                return {"success": True, "data": result.stdout, "message": "导入成功"}
        else:
            return {"success": False, "error": result.stderr, "message": "导入失败"}
    except Exception as e:
        return {"success": False, "error": str(e), "message": "执行异常"}


def format_output(result, args):
    if result["success"]:
        data = result["data"] if isinstance(result["data"], dict) else {}
        output = ["✅ 批量导入完成\n", "### 导入结果"]
        output.append(f"- **成功**: {data.get('success_count', 0)}名")
        output.append(f"- **失败**: {data.get('fail_count', 0)}名")
        
        if data.get('failed_students'):
            output.append("\n### 失败列表")
            for s in data['failed_students'][:5]:
                output.append(f"- {s.get('name', 'N/A')}: {s.get('error', '未知错误')}")
        
        return "\n".join(output)
    else:
        return f"❌ 导入失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="批量导入学生")
    parser.add_argument("--file", type=str, required=True, help="Excel 文件路径")
    parser.add_argument("--school-id", type=str, help="学校 ID")
    
    args = parser.parse_args()
    cmd = build_command(args)
    result = execute_command(cmd)
    cross_platform_print(format_output(result, args))
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
