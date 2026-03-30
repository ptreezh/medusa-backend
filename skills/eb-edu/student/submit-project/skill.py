#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 提交实训项目

Usage:
    stigmergy skill call eb-edu-submit-project \\
        --project "商品上架实训" \\
        --comment "老师，我完成了 10 件商品上架"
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
    cmd = "stigmergy eb-edu project submit"
    
    if hasattr(args, 'project') and args.project:
        cmd += f' --project "{args.project}"'
    
    if hasattr(args, 'project_id') and args.project_id:
        cmd += f' --project-id "{args.project_id}"'
    
    if hasattr(args, 'files') and args.files:
        for f in args.files:
            cmd += f' --file "{f}"'
    
    if hasattr(args, 'comment') and args.comment:
        cmd += f' --comment "{args.comment}"'
    
    return cmd


def execute_command(cmd):
    """执行 CLI 命令"""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            try:
                data = json.loads(result.stdout)
                return {
                    "success": True,
                    "data": data,
                    "message": "实训提交成功"
                }
            except json.JSONDecodeError:
                return {
                    "success": True,
                    "data": result.stdout,
                    "message": "实训提交成功"
                }
        else:
            return {
                "success": False,
                "error": result.stderr,
                "message": "提交失败"
            }
    
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "执行异常"
        }


def format_output(result, args):
    """格式化输出"""
    if result["success"]:
        data = result["data"] if isinstance(result["data"], dict) else {}
        
        output = []
        output.append("✅ 实训提交成功")
        output.append("")
        output.append("### 提交信息")
        output.append(f"- **提交时间**: {data.get('submitted_at', 'N/A')}")
        output.append(f"- **状态**: 待评分")
        
        if hasattr(args, 'comment') and args.comment:
            output.append("")
            output.append("### 备注")
            output.append(args.comment)
        
        output.append("")
        output.append("---")
        output.append("**下一步**:")
        output.append("- 等待教师批改")
        output.append("- 查看成绩")
        
        return "\n".join(output)
    else:
        output = []
        output.append("❌ 提交失败")
        output.append("")
        output.append(f"**错误**: {result.get('error', '未知错误')}")
        return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(description="提交实训项目")
    parser.add_argument("--project", type=str, help="实训项目名称")
    parser.add_argument("--project-id", type=str, help="实训项目 ID")
    parser.add_argument("--files", type=str, nargs='*', help="提交的文件")
    parser.add_argument("--comment", type=str, default="", help="备注说明")
    
    args = parser.parse_args()
    
    if not args.project and not args.project_id:
        cross_platform_print("❌ 错误：必须提供项目名称或项目 ID")
        return 1
    
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
