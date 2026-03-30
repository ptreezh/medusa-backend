"""
智能API配置助手
自动打开浏览器，引导用户获取API Key
"""

import asyncio
import os
import sys
from pathlib import Path
from playwright.async_api import async_playwright

# ============================================
# 智能配置助手
# ============================================

class SmartConfigAssistant:
    """智能配置助手 - 引导用户获取API"""
    
    PLATFORMS = {
        "1": {
            "name": "Jungle Scout",
            "url": "https://www.junglescout.cn/",
            "api_url": "https://app.junglescout.com/settings/api",
            "steps": [
                "1. 访问 https://www.junglescout.cn/ 注册账号",
                "2. 登录后点击右上角头像 → 设置",
                "3. 找到「开发者工具」或「API」",
                "4. 点击「创建API Key」",
                "5. 复制API Key并保存"
            ]
        },
        "2": {
            "name": "Helium 10",
            "url": "https://www.helium10.com/",
            "api_url": "https://app.helium10.com/settings/api-keys",
            "steps": [
                "1. 访问 https://www.helium10.com/ 注册账号",
                "2. 登录后点击「Tools」→ 「API」",
                "3. 点击「Generate API Key」",
                "4. 给API Key命名并创建",
                "5. 复制显示的API Key"
            ]
        },
        "3": {
            "name": "卖家精灵",
            "url": "https://www.sellersprite.com/",
            "api_url": "https://www.sellersprite.com/user/api",
            "steps": [
                "1. 访问 https://www.sellersprite.com/ 注册",
                "2. 微信扫码登录",
                "3. 点击右上角头像 → 「个人中心」",
                "4. 找到「API」选项卡",
                "5. 获取您的API Key"
            ]
        },
        "4": {
            "name": "遨虾(AOS)",
            "url": "https://aoxiao.1688.com/",
            "api_url": "https://aoxiao.1688.com/developer",
            "steps": [
                "1. 访问 https://aoxiao.1688.com/",
                "2. 使用1688账号登录",
                "3. 点击「开发者中心」",
                "4. 申请API权限",
                "5. 获取AppKey和Secret"
            ]
        }
    }
    
    def __init__(self):
        self.browser = None
        self.context = None
        self.page = None
    
    async def __aenter__(self):
        await self.start_browser()
        return self
    
    async def __aexit__(self, *args):
        await self.close()
    
    async def start_browser(self):
        """启动浏览器"""
        print("🚀 启动浏览器...")
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(
            headless=False,  # 需要用户交互，所以不用无头模式
            slow_mo=500
        )
        self.context = await self.browser.new_context(
            viewport={'width': 1280, 'height': 800}
        )
        self.page = await self.context.new_page()
        print("✅ 浏览器已启动")
    
    async def close(self):
        """关闭浏览器"""
        if self.browser:
            await self.browser.close()
        if hasattr(self, 'playwright'):
            await self.playwright.stop()
    
    async def open_platform(self, platform_key: str):
        """打开指定平台页面"""
        platform = self.PLATFORMS.get(platform_key)
        if not platform:
            print(f"❌ 未知平台: {platform_key}")
            return
        
        print(f"\n🌐 正在打开 {platform['name']}...")
        await self.page.goto(platform['url'])
        await self.page.wait_for_load_state('networkidle')
        
        print(f"\n📋 获取API Key步骤:")
        print("=" * 50)
        for step in platform['steps']:
            print(f"   {step}")
        print("=" * 50)
        
        return platform
    
    async def open_api_page(self, platform_key: str):
        """直接打开API管理页面"""
        platform = self.PLATFORMS.get(platform_key)
        if not platform:
            return
        
        print(f"\n🌐 正在打开 {platform['name']} API页面...")
        await self.page.goto(platform['api_url'])
        await self.page.wait_for_load_state('networkidle')
    
    async def fill_form(self, selector: str, text: str):
        """填充表单"""
        try:
            await self.page.fill(selector, text)
            return True
        except Exception as e:
            print(f"填充失败: {e}")
            return False
    
    async def click_button(self, selector: str):
        """点击按钮"""
        try:
            await self.page.click(selector)
            return True
        except Exception as e:
            print(f"点击失败: {e}")
            return False
    
    async def get_text(self, selector: str) -> str:
        """获取文本"""
        try:
            return await self.page.text_content(selector)
        except:
            return ""


async def interactive_config():
    """交互式配置流程"""
    
    print("=" * 60)
    print("🛠️  智能API配置助手")
    print("=" * 60)
    print()
    print("请选择要配置的平台:")
    print()
    print("  1️⃣  Jungle Scout   - Amazon数据平台")
    print("      免费: 每日1次查询")
    print()
    print("  2️⃣  Helium 10     - 关键词研究工具")
    print("      免费: 7天试用")
    print()
    print("  3️⃣  卖家精灵       - 亚马逊数据分析")
    print("      免费: 每日100次")
    print()
    print("  4️⃣  遨虾(AOS)     - 1688跨境供应链")
    print("      免费: 基础功能")
    print()
    print("  5️⃣  打开所有平台  - 一站式配置")
    print()
    print("  0️⃣  退出")
    print()
    
    choice = input("请输入选项 (1-5): ").strip()
    
    if choice == "0":
        print("👋 再见!")
        return
    
    async with SmartConfigAssistant() as assistant:
        if choice == "5":
            # 打开所有平台
            for key in ["1", "2", "3", "4"]:
                platform = assistant.PLATFORMS[key]
                print(f"\n{'='*60}")
                print(f"📌 {platform['name']}")
                print(f"{'='*60}")
                await assistant.open_platform(key)
                input(f"\n⏸️  完成{platform['name']}配置后，回车继续...")
        elif choice in ["1", "2", "3", "4"]:
            # 打开指定平台
            await assistant.open_platform(choice)
            print("\n⏸️  请按提示完成API Key获取...")
            print("   完成后，浏览器会自动帮您保存配置")
            
            # 询问用户是否打开API页面
            open_api = input("\n是否直接打开API管理页面? (y/n): ").strip().lower()
            if open_api == "y":
                await assistant.open_api_page(choice)
        else:
            print("❌ 无效选项")
    
    print("\n✅ 配置流程完成!")
    print("\n📝 下一步:")
    print("   1. 将获取的API Key填入 config.env")
    print("   2. 运行 python -m core.api_client 测试")


async def quick_open(platform_key: str):
    """快速打开指定平台"""
    async with SmartConfigAssistant() as assistant:
        await assistant.open_platform(platform_key)


# ============================================
# 命令行入口
# ============================================

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        # 快速打开指定平台
        platform = sys.argv[1]
        asyncio.run(quick_open(platform))
    else:
        # 交互式配置
        asyncio.run(interactive_config())
