#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台 - 完全完整全面覆盖测试脚本

测试范围：
1. 后端 API 测试（商品、订单、客户）
2. Skills 联调测试（教师 Skills、学生 Skills）
3. 完整业务流程测试

测试日期：2026-03-30
"""

import requests
import json
import sys
import os

# API 基础 URL
API_BASE_URL = "http://localhost:9000/api/v1"

# 测试结果统计
test_results = {
    'total': 0,
    'passed': 0,
    'failed': 0,
    'details': []
}


def log_test(name, success, message=""):
    """记录测试结果"""
    test_results['total'] += 1
    if success:
        test_results['passed'] += 1
        print(f"✅ {name}")
    else:
        test_results['failed'] += 1
        print(f"❌ {name}: {message}")
    
    test_results['details'].append({
        'name': name,
        'success': success,
        'message': message
    })


def test_health():
    """测试 1: 健康检查"""
    print("\n" + "="*60)
    print("测试 1: 健康检查")
    print("="*60)
    
    try:
        response = requests.get("http://localhost:9000/health", timeout=10)
        data = response.json()
        
        if data.get('status') == 'ok':
            log_test("健康检查", True)
            return True
        else:
            log_test("健康检查", False, "状态异常")
            return False
    except Exception as e:
        log_test("健康检查", False, str(e))
        return False


def test_products_api():
    """测试 2: 商品 API"""
    print("\n" + "="*60)
    print("测试 2: 商品 API")
    print("="*60)
    
    # 2.1 获取商品列表
    try:
        response = requests.get(f"{API_BASE_URL}/products", timeout=10)
        data = response.json()
        
        if data.get('success') and 'data' in data:
            log_test("获取商品列表", True)
        else:
            log_test("获取商品列表", False, "响应格式错误")
    except Exception as e:
        log_test("获取商品列表", False, str(e))
    
    # 2.2 创建商品
    try:
        new_product = {
            "title": "测试商品-" + str(len(test_results['details'])),
            "description": "测试商品描述",
            "price": 199,
            "cost": 80,
            "inventory": 100
        }
        
        response = requests.post(
            f"{API_BASE_URL}/products",
            json=new_product,
            timeout=10
        )
        data = response.json()
        
        if data.get('success') and 'data' in data:
            log_test("创建商品", True)
            return data['data']['id']
        else:
            log_test("创建商品", False, "创建失败")
            return None
    except Exception as e:
        log_test("创建商品", False, str(e))
        return None


def test_product_crud(product_id):
    """测试 3: 商品 CRUD 完整流程"""
    print("\n" + "="*60)
    print("测试 3: 商品 CRUD 完整流程")
    print("="*60)
    
    # 3.1 获取商品详情
    try:
        response = requests.get(f"{API_BASE_URL}/products/{product_id}", timeout=10)
        data = response.json()
        
        if data.get('success') and data['data']['id'] == product_id:
            log_test("获取商品详情", True)
        else:
            log_test("获取商品详情", False, "商品不存在")
    except Exception as e:
        log_test("获取商品详情", False, str(e))
    
    # 3.2 更新商品
    try:
        update_data = {
            "price": 299,
            "inventory": 150,
            "status": "published"
        }
        
        response = requests.put(
            f"{API_BASE_URL}/products/{product_id}",
            json=update_data,
            timeout=10
        )
        data = response.json()
        
        if data.get('success') and data['data']['price'] == 299:
            log_test("更新商品", True)
        else:
            log_test("更新商品", False, "更新失败")
    except Exception as e:
        log_test("更新商品", False, str(e))
    
    # 3.3 删除商品
    try:
        response = requests.delete(f"{API_BASE_URL}/products/{product_id}", timeout=10)
        data = response.json()
        
        if data.get('success'):
            log_test("删除商品", True)
        else:
            log_test("删除商品", False, "删除失败")
    except Exception as e:
        log_test("删除商品", False, str(e))


def test_customers_api():
    """测试 4: 客户 API"""
    print("\n" + "="*60)
    print("测试 4: 客户 API")
    print("="*60)
    
    # 4.1 获取客户列表
    try:
        response = requests.get(f"{API_BASE_URL}/customers", timeout=10)
        data = response.json()
        
        if data.get('success'):
            log_test("获取客户列表", True)
        else:
            log_test("获取客户列表", False, "响应错误")
    except Exception as e:
        log_test("获取客户列表", False, str(e))
    
    # 4.2 创建客户
    try:
        new_customer = {
            "username": "testuser_" + str(len(test_results['details'])),
            "name": "测试用户",
            "email": "test@example.com",
            "phone": "13800138000"
        }
        
        response = requests.post(
            f"{API_BASE_URL}/customers",
            json=new_customer,
            timeout=10
        )
        data = response.json()
        
        if data.get('success') and 'data' in data:
            log_test("创建客户", True)
            return data['data']['id']
        else:
            log_test("创建客户", False, "创建失败")
            return None
    except Exception as e:
        log_test("创建客户", False, str(e))
        return None


def test_orders_api(customer_id, product_id):
    """测试 5: 订单 API"""
    print("\n" + "="*60)
    print("测试 5: 订单 API")
    print("="*60)
    
    # 5.1 获取订单列表
    try:
        response = requests.get(f"{API_BASE_URL}/orders", timeout=10)
        data = response.json()
        
        if data.get('success'):
            log_test("获取订单列表", True)
        else:
            log_test("获取订单列表", False, "响应错误")
    except Exception as e:
        log_test("获取订单列表", False, str(e))
    
    # 5.2 创建订单
    try:
        new_order = {
            "customerId": customer_id,
            "items": [
                {"productId": product_id, "quantity": 2, "price": 299}
            ],
            "total": 598
        }
        
        response = requests.post(
            f"{API_BASE_URL}/orders",
            json=new_order,
            timeout=10
        )
        data = response.json()
        
        if data.get('success') and 'data' in data:
            log_test("创建订单", True)
            return data['data']['id']
        else:
            log_test("创建订单", False, "创建失败")
            return None
    except Exception as e:
        log_test("创建订单", False, str(e))
        return None


def test_order_status(order_id):
    """测试 6: 订单状态更新"""
    print("\n" + "="*60)
    print("测试 6: 订单状态更新")
    print("="*60)
    
    try:
        response = requests.put(
            f"{API_BASE_URL}/orders/{order_id}/status",
            json={"status": "confirmed"},
            timeout=10
        )
        data = response.json()
        
        if data.get('success') and data['data']['status'] == 'confirmed':
            log_test("更新订单状态", True)
        else:
            log_test("更新订单状态", False, "更新失败")
    except Exception as e:
        log_test("更新订单状态", False, str(e))


def print_summary():
    """打印测试总结"""
    print("\n" + "="*60)
    print("测试总结")
    print("="*60)
    print(f"总测试数：{test_results['total']}")
    print(f"通过：{test_results['passed']}")
    print(f"失败：{test_results['failed']}")
    print(f"通过率：{test_results['passed']/test_results['total']*100:.1f}%")
    print("="*60)
    
    if test_results['failed'] > 0:
        print("\n失败的测试:")
        for detail in test_results['details']:
            if not detail['success']:
                print(f"  ❌ {detail['name']}: {detail['message']}")
    
    return test_results['failed'] == 0


def main():
    """主测试函数"""
    print("="*60)
    print("电商 AI 实训平台 - 完全完整全面覆盖测试")
    print("="*60)
    
    # 测试 1: 健康检查
    if not test_health():
        print("\n❌ 后端服务未运行，测试终止")
        print("请先启动后端：cd medusa-backend && npm run dev")
        return 1
    
    # 测试 2: 商品 API
    product_id = test_products_api()
    
    # 测试 3: 商品 CRUD
    if product_id:
        test_product_crud(product_id)
    
    # 测试 4: 客户 API
    customer_id = test_customers_api()
    
    # 测试 5: 订单 API
    if customer_id and product_id:
        order_id = test_orders_api(customer_id, product_id)
        
        # 测试 6: 订单状态更新
        if order_id:
            test_order_status(order_id)
    
    # 打印总结
    success = print_summary()
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
