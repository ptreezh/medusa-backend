#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""清理所有技能文件中的重复补充内容"""

import re
from pathlib import Path

SKILLS_DIR = Path("F:/aa/stigmergy-eb-edu/skills")

def clean_supplementary_content(file_path: Path) -> bool:
    """清理单个文件中的重复补充内容"""
    try:
        content = file_path.read_text(encoding='utf-8')
        original = content
        
        # 移除 "补充内容 2" 及其后的内容（直到下一个 ### 或文件结束）
        content = re.sub(r'### 补充内容 2\s*\n.*?(?=###|\Z)', '', content, flags=re.DOTALL)
        content = re.sub(r'### 补充内容 3\s*\n.*?(?=###|\Z)', '', content, flags=re.DOTALL)
        
        if content != original:
            file_path.write_text(content, encoding='utf-8')
            return True
        return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    count = 0
    for md_file in SKILLS_DIR.rglob("*.md"):
        if "补充内容" in md_file.read_text(encoding='utf-8'):
            if clean_supplementary_content(md_file):
                print(f"✅ Cleaned: {md_file}")
                count += 1
    
    print(f"\n总计清理 {count} 个文件")

if __name__ == "__main__":
    main()