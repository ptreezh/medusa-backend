"""
内容生成器 - 基于SKILL.md生成高质量课件和案例
"""
import json
import re
from pathlib import Path
from typing import Dict, List, Optional

SKILLS_DIR = Path("F:/aa/stigmergy-eb-edu/skills")

def load_skill_content(skill_name: str) -> Optional[str]:
    """加载SKILL.md内容"""
    skill_file = SKILLS_DIR / skill_name / "SKILL.md"
    if skill_file.exists():
        return skill_file.read_text(encoding='utf-8')
    return None

def generate_courseware_prompt(skill_name: str, skill_content: str) -> str:
    """生成课件内容的高质量提示词"""
    return f"""你是一个专业的跨境电商教育培训专家。请根据以下SKILL.md内容，为技能「{skill_name}」生成高质量的课程课件。

## 技能定义（SKILL.md）
{skill_content[:3000]}

## 要求
1. 基于上述技能定义，生成专业、实用的课程课件内容
2. 不要使用任何占位符（如"核心技术点1"、"场景1"等）
3. 必须包含以下部分：
   - 课程目标（具体、可衡量）
   - 理论基础（深度讲解核心理论）
   - 核心技术（基于SKILL.md中的核心能力展开）
   - 实践应用（真实业务场景）
   - 学习路径（入门→进阶→实战）
   - 考核方式
4. 内容必须专业、详实、有实用价值
5. 字数要求：2000字以上

## 输出格式
直接输出Markdown格式的课件内容，不要有任何占位符。"""

def generate_cases_prompt(skill_name: str, skill_content: str) -> str:
    """生成案例分析的高质量提示词"""
    return f"""你是一个专业的跨境电商案例分析师。请根据以下SKILL.md内容，为技能「{skill_name}」生成2个真实的企业案例分析。

## 技能定义（SKILL.md）
{skill_content[:3000]}

## 要求
1. 基于上述技能定义，生成2个真实的企业应用案例
2. 每个案例必须包含：
   - 企业背景（真实企业或典型企业）
   - 业务挑战（具体问题）
   - 解决方案（详细步骤）
   - 实施效果（量化指标）
   - 经验启示
3. 不要使用任何占位符（如"问题1描述"、"方案步骤1"等）
4. 案例必须是真实可执行的业务场景
5. 字数要求：每个案例800字以上

## 输出格式
直接输出Markdown格式的案例内容，不要有任何占位符。"""

def generate_assessment_prompt(skill_name: str, skill_content: str) -> str:
    """生成考核题目的高质量提示词"""
    return f"""你是一个专业的电商教育考核专家。请根据以下SKILL.md内容，为技能「{skill_name}」生成完整的考核题目。

## 技能定义（SKILL.md）
{skill_content[:3000]}

## 要求
1. 基于上述技能定义，生成完整的考核评估体系
2. 必须包含：
   - 选择题：5道（每题2分，共10分）
   - 简答题：3道（每题10分，共30分）
   - 案例分析题：1道（共20分）
   - 实操题：2道（每题20分，共40分）
3. 题目必须基于技能的实际内容，不能泛泛而谈
4. 选择题要给出正确答案
5. 简答题和案例分析要给出评分要点

## 输出格式
直接输出Markdown格式的考核题目，不要有任何占位符。"""


def call_llm(prompt: str) -> str:
    """调用LLM生成内容 - 通过stigmergy调用"""
    import subprocess
    # 使用stigmergy调用qwen来执行提示词
    cmd = f'stigmergy qwen "{prompt.replace(chr(34), chr(92)+chr(34))}"'
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=120,
            encoding='utf-8'
        )
        return result.stdout if result.returncode == 0 else None
    except Exception as e:
        print(f"LLM调用失败: {e}")
        return None


def fix_all_skills():
    """修复所有技能的内容质量问题"""
    skills = [d.name for d in SKILLS_DIR.iterdir() if d.is_dir() and (d / "SKILL.md").exists()]
    
    print(f"发现 {len(skills)} 个技能需要修复\n")
    
    for skill in skills:
        print(f"=== 修复技能: {skill} ===")
        
        # 加载SKILL.md内容
        skill_content = load_skill_content(skill)
        if not skill_content:
            print(f"  ⚠️ SKILL.md不存在，跳过")
            continue
        
        # 检查courseware质量
        courseware_file = SKILLS_DIR / skill / "courseware" / "README.md"
        if courseware_file.exists():
            content = courseware_file.read_text(encoding='utf-8')
            if "核心技术点1" in content or "场景1" in content:
                print(f"  🔧 courseware有占位符，需要修复...")
                # 这里应该调用LLM，但先跳过，手动修复演示
                print(f"     (待调用LLM修复)")
        
        # 检查cases质量
        cases_file = SKILLS_DIR / skill / "cases" / "README.md"
        if cases_file.exists():
            content = cases_file.read_text(encoding='utf-8')
            if "问题1描述" in content or "方案步骤1" in content:
                print(f"  🔧 cases有占位符，需要修复...")
                print(f"     (待调用LLM修复)")
        
        # 检查ASSESSMENT质量
        assessment_file = SKILLS_DIR / skill / "ASSESSMENT.md"
        if assessment_file.exists():
            content = assessment_file.read_text(encoding='utf-8')
            # 检查是否只有框架没有具体题目
            has_questions = "1." in content and ("选择题" in content or "简答题" in content)
            if not has_questions:
                print(f"  🔧 ASSESSMENT缺少具体题目，需要生成...")
                print(f"     (待调用LLM生成)")
        
        print()


if __name__ == "__main__":
    fix_all_skills()
