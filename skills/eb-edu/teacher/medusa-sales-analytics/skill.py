#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 Skill - 销售统计

调用方式:
    stigmergy skill call eb-edu-medusa-sales-analytics \\
        --start-date "2026-03-01" \\
        --end-date "2026-03-31" \\
        --group-by "day"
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
    cmd = "stigmergy eb-edu medusa analytics sales"
    
    if args.start_date:
        cmd += f' --start-date "{args.start_date}"'
    if args.end_date:
        cmd += f' --end-date "{args.end_date}"'
    if args.group_by:
        cmd += f' --group-by "{args.group_by}"'
    
    return cmd


def execute_command(cmd):
    """执行 CLI 命令"""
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
        analytics = result["data"]
        if isinstance(analytics, str):
            try:
                analytics = json.loads(analytics)
            except:
                pass
        
        if isinstance(analytics, dict):
            analytics = analytics.get("data", analytics)
        
        output = ["## 📊 销售统计\n"]
        output.append(f"**统计期间**: {analytics.get('start_date', 'N/A')} 至 {analytics.get('end_date', 'N/A')}")
        output.append("")
        output.append("### 核心指标")
        output.append(f"- **总销售额**: ¥{analytics.get('total_sales', 0) / 100}")
        output.append(f"- **总订单数**: {analytics.get('total_orders', 0)}")
        output.append(f"- **平均客单价**: ¥{analytics.get('average_order_value', 0) / 100}")
        output.append(f"- **总商品数**: {analytics.get('total_items_sold', 0)}")
        
        if analytics.get('top_products'):
            output.append("\n### 畅销商品")
            for i, product in enumerate(analytics['top_products'][:5], 1):
                output.append(f"{i}. {product.get('title', 'N/A')}: {product.get('quantity_sold', 0)}件")
        
        return "\n".join(output)
    else:
        return f"❌ 查询失败\n\n**错误**: {result.get('error', '未知错误')}"


def main():
    parser = argparse.ArgumentParser(description="销售统计")
    parser.add_argument("--start-date", type=str, help="开始日期 (YYYY-MM-DD)")
    parser.add_argument("--end-date", type=str, help="结束日期 (YYYY-MM-DD)")
    parser.add_argument("--group-by", type=str, choices=["day", "week", "month", "product"], help="分组统计")
    
    args = parser.parse_args()
    
    cmd = build_command(args)
    result = execute_command(cmd)
    output = format_output(result, args)
    cross_platform_print(output)
    
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
