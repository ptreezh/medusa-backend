#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 查看统计

Usage:
    stigmergy skill call eb-edu-view-stats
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
    cmd = "stigmergy eb-edu report school-stats"
    if hasattr(args, 'school_id') and args.school_id:
        cmd += f' --school-id "{args.school_id}"'
    return cmd


def execute_command(cmd):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            try:
                return {"success": True, "data": json.loads(result.stdout), "message": "查询成功"}
            except:
                return {"success": True, "data": result.stdout, "message": "查询成功"}
        else:
            return {"success": False, "error": result.stderr, "message": "查询失败"}
    except Exception as e:
        return {"success": False, "error": str(e), "message": "执行异常"}


def format_output(result, args):
    if result["success"]:
        data = result["data"] if isinstance(result["data"], dict) else {}
        output = ["## 📊 学校统计\n", "### 基本信息"]
        output.append(f"- **学校**: {data.get('school_name', 'N/A')}")
        output.append(f"- **教师总数**: {data.get('teacher_count', 0)}人")
        output.append(f"- **学生总数**: {data.get('student_count', 0)}人")
        output.append(f"- **班级总数**: {data.get('class_count', 0)}个")
        
        if data.get('stats'):
            output.append("\n### 详细统计")
            for k, v in data['stats'].items():
                output.append(f"- **{k}**: {v}")
        
        return "\n".join(output)
    else:
        return f"❌ 查询失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="查看统计")
    parser.add_argument("--school-id", type=str, help="学校 ID")
    
    args = parser.parse_args()
    cmd = build_command(args)
    result = execute_command(cmd)
    cross_platform_print(format_output(result, args))
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
