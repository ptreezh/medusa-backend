#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 创建实训项目

Usage:
    stigmergy skill call eb-edu-create-project \\
        --title "商品上架实训" \\
        --deadline "2026-04-10 23:59" \\
        --description "完成 10 件商品上架"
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
from datetime import datetime


def build_command(args):
    """构建 CLI 命令"""
    cmd = "stigmergy eb-edu project create"
    cmd += f' --title "{args.title}"'
    cmd += f' --deadline "{args.deadline}"'
    
    if hasattr(args, 'class_id') and args.class_id:
        cmd += f' --class-id "{args.class_id}"'
    
    if hasattr(args, 'type') and args.type:
        cmd += f' --type "{args.type}"'
    
    if hasattr(args, 'description') and args.description:
        cmd += f' --description "{args.description}"'
    
    if hasattr(args, 'requirements') and args.requirements:
        cmd += f' --requirements "{args.requirements}"'
    
    if hasattr(args, 'max_score') and args.max_score:
        cmd += f' --max-score {args.max_score}'
    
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
                    "message": "实训项目创建成功"
                }
            except json.JSONDecodeError:
                return {
                    "success": True,
                    "data": result.stdout,
                    "message": "实训项目创建成功"
                }
        else:
            return {
                "success": False,
                "error": result.stderr,
                "message": "创建失败"
            }
    
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "error": "命令执行超时",
            "message": "请稍后重试"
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
        output.append("✅ 实训项目已创建")
        output.append("")
        output.append("### 项目信息")
        output.append(f"- **项目 ID**: {data.get('id', 'N/A')}")
        output.append(f"- **标题**: {args.title}")
        output.append(f"- **类型**: {getattr(args, 'type', 'individual')}")
        output.append(f"- **截止日期**: {args.deadline}")
        output.append(f"- **满分**: {getattr(args, 'max_score', 100)}分")
        
        if hasattr(args, 'description') and args.description:
            output.append("")
            output.append("### 描述")
            output.append(args.description)
        
        if hasattr(args, 'requirements') and args.requirements:
            output.append("")
            output.append("### 要求")
            output.append(args.requirements)
        
        output.append("")
        output.append("---")
        output.append("**下一步**:")
        output.append("- 通知学生查看实训任务")
        output.append("- 监控学生完成进度")
        output.append("- 准备批改实训成果")
        
        return "\n".join(output)
    else:
        output = []
        output.append("❌ 创建失败")
        output.append("")
        output.append(f"**错误**: {result.get('error', '未知错误')}")
        output.append("")
        output.append("**建议**:")
        output.append("1. 检查认证状态：`stigmergy auth status`")
        output.append("2. 检查班级 ID 是否正确")
        output.append("3. 检查截止时间格式 (YYYY-MM-DD HH:MM)")
        
        return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(description="创建实训项目")
    parser.add_argument("--title", type=str, required=True, help="实训项目标题")
    parser.add_argument("--deadline", type=str, required=True, help="截止时间")
    parser.add_argument("--class-id", type=str, default="auto", help="班级 ID")
    parser.add_argument("--type", type=str, default="individual", choices=["individual", "group"], help="项目类型")
    parser.add_argument("--description", type=str, default="", help="项目描述")
    parser.add_argument("--requirements", type=str, default="", help="项目要求")
    parser.add_argument("--max-score", type=int, default=100, help="满分")
    
    args = parser.parse_args()
    
    # 构建命令
    cmd = build_command(args)
    
    # 执行
    result = execute_command(cmd)
    
    # 输出
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
