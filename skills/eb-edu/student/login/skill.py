#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 登录

Usage:
    stigmergy skill call eb-edu-login \\
        --username "zhangsan" \\
        --password "******"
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
    cmd = "stigmergy eb-edu auth login"
    cmd += f' --username "{args.username}"'
    cmd += f' --password "{args.password}"'
    if hasattr(args, 'school_id') and args.school_id:
        cmd += f' --school-id "{args.school_id}"'
    return cmd


def execute_command(cmd):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            try:
                data = json.loads(result.stdout)
                # 保存 Token
                if 'data' in data and 'token' in data['data']:
                    auth_dir = Path.home() / ".stigmergy" / "auth"
                    auth_dir.mkdir(parents=True, exist_ok=True)
                    with open(auth_dir / "tokens.json", 'w') as f:
                        json.dump(data['data'], f)
                return {"success": True, "data": data, "message": "登录成功"}
            except:
                return {"success": True, "data": result.stdout, "message": "登录成功"}
        else:
            return {"success": False, "error": result.stderr, "message": "登录失败"}
    except Exception as e:
        return {"success": False, "error": str(e), "message": "执行异常"}


def format_output(result, args):
    if result["success"]:
        return """✅ 登录成功

### 认证信息
- Token 已保存
- 所有 AI CLI 共享认证"""
    else:
        return f"❌ 登录失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="登录")
    parser.add_argument("--username", type=str, required=True, help="用户名")
    parser.add_argument("--password", type=str, required=True, help="密码")
    parser.add_argument("--school-id", type=str, help="学校 ID")
    
    args = parser.parse_args()
    cmd = build_command(args)
    result = execute_command(cmd)
    cross_platform_print(format_output(result, args))
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
