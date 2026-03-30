#!/bin/bash
# 智能配置启动器 - macOS/Linux
# 使用方法: ./run_smart_config.sh

cd "$(dirname "$0")"

echo "========================================"
echo "🛠️  电商API智能配置助手"
echo "========================================"
echo ""
echo "请选择平台:"
echo "  1) Jungle Scout"
echo "  2) Helium 10"
echo "  3) 卖家精灵"
echo "  4) 遨虾(AOS)"
echo "  5) 交互式配置"
echo ""
read -p "请输入选项: " choice

case $choice in
    1) python scripts/smart_config.py 1 ;;
    2) python scripts/smart_config.py 2 ;;
    3) python scripts/smart_config.py 3 ;;
    4) python scripts/smart_config.py 4 ;;
    5) python -c "import asyncio; from scripts.smart_config import interactive_config; asyncio.run(interactive_config())" ;;
    *) echo "无效选项" ;;
esac
