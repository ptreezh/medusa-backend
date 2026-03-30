#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 批改实训项目

Usage:
    stigmergy skill call eb-edu-grade-project \\
        --student-name "张三" \\
        --score 95 \\
        --comment "优秀！"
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
    cmd = "stigmergy eb-edu project grade"
    
    if hasattr(args, 'project') and args.project:
        cmd += f' --project "{args.project}"'
    if hasattr(args, 'project_id') and args.project_id:
        cmd += f' --project-id "{args.project_id}"'
    if hasattr(args, 'student_name') and args.student_name:
        cmd += f' --student-name "{args.student_name}"'
    if hasattr(args, 'student_id') and args.student_id:
        cmd += f' --student-id "{args.student_id}"'
    if hasattr(args, 'score') and args.score:
        cmd += f' --score {args.score}'
    if hasattr(args, 'comment') and args.comment:
        cmd += f' --comment "{args.comment}"'
    
    return cmd


def execute_command(cmd):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            try:
                return {"success": True, "data": json.loads(result.stdout), "message": "批改成功"}
            except:
                return {"success": True, "data": result.stdout, "message": "批改成功"}
        else:
            return {"success": False, "error": result.stderr, "message": "批改失败"}
    except Exception as e:
        return {"success": False, "error": str(e), "message": "执行异常"}


def format_output(result, args):
    if result["success"]:
        return f"""✅ 批改成功

### 评分信息
- **学生**: {getattr(args, 'student_name', 'N/A')}
- **分数**: {args.score}/100
- **评语**: {getattr(args, 'comment', '无')}"""
    else:
        return f"❌ 批改失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="批改实训项目")
    parser.add_argument("--project", type=str, help="实训项目名称")
    parser.add_argument("--project-id", type=str, help="实训项目 ID")
    parser.add_argument("--student-name", type=str, help="学生姓名")
    parser.add_argument("--student-id", type=str, help="学生 ID")
    parser.add_argument("--score", type=int, required=True, help="分数")
    parser.add_argument("--comment", type=str, default="", help="评语")
    
    args = parser.parse_args()
    cmd = build_command(args)
    result = execute_command(cmd)
    cross_platform_print(format_output(result, args))
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
