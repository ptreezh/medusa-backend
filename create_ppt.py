#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
电商 AI 实训平台产品宣传 PPT 生成脚本
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_title_slide(prs):
    """创建封面幻灯片"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    
    # 背景渐变（使用紫色填充）
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(102, 126, 234)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1.5))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "电商 AI 实训平台"
    title_para.font.size = Pt(72)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(255, 255, 255)
    title_para.alignment = PP_ALIGN.CENTER
    
    # 副标题
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(8), Inches(0.8))
    subtitle_frame = subtitle_box.text_frame
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.text = "基于 Stigmergy 的智能化电商人才培养解决方案"
    subtitle_para.font.size = Pt(32)
    subtitle_para.font.color.rgb = RGBColor(255, 255, 255)
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    # 特性标签
    features_box = slide.shapes.add_textbox(Inches(1.5), Inches(5.2), Inches(7), Inches(0.8))
    features_frame = features_box.text_frame
    features_para = features_frame.paragraphs[0]
    features_para.text = "🤖 AI 驱动 · 🛒 全流程覆盖 · 🌐 跨境电商 · 📊 数据驱动"
    features_para.font.size = Pt(28)
    features_para.font.color.rgb = RGBColor(255, 215, 0)
    features_para.alignment = PP_ALIGN.CENTER
    
    return slide

def create_pain_points_slide(prs):
    """创建市场痛点幻灯片"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.3), Inches(8.4), Inches(0.8))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "市场痛点"
    title_para.font.size = Pt(54)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(28, 40, 51)
    
    # 四个痛点卡片
    pains = [
        ("❌", "理论与实践脱节", "传统教学缺乏真实电商环境，学生毕业后难以快速上手"),
        ("⚠️", "技能培养碎片化", "课程内容分散，缺乏系统化的技能体系和渐进式培养路径"),
        ("💰", "平台建设成本高", "商业软件授权费用昂贵，学校预算有限难以承担"),
        ("📉", "教学效果难评估", "缺乏数据驱动的教学评估体系，无法精准掌握学生学习效果")
    ]
    
    colors = [
        (RGBColor(231, 76, 60), RGBColor(192, 57, 43)),
        (RGBColor(243, 156, 18), RGBColor(230, 126, 34)),
        (RGBColor(52, 152, 219), RGBColor(41, 128, 185)),
        (RGBColor(155, 89, 182), RGBColor(142, 68, 173))
    ]
    
    positions = [(0.5, 1.5), (5, 1.5), (0.5, 4.2), (5, 4.2)]
    
    for i, (icon, title, desc) in enumerate(pains):
        left, top = positions[i]
        color1, color2 = colors[i]
        
        # 卡片背景
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(4.3), Inches(2.3))
        shape.fill.solid()
        shape.fill.fore_color.rgb = color1
        shape.line.fill.background()
        
        # 图标
        icon_box = slide.shapes.add_textbox(Inches(left + 0.3), Inches(top + 0.2), Inches(1), Inches(0.8))
        icon_frame = icon_box.text_frame
        icon_para = icon_frame.paragraphs[0]
        icon_para.text = icon
        icon_para.font.size = Pt(48)
        
        # 标题
        title_box = slide.shapes.add_textbox(Inches(left + 0.3), Inches(top + 0.9), Inches(3.8), Inches(0.5))
        title_frame = title_box.text_frame
        title_para = title_frame.paragraphs[0]
        title_para.text = title
        title_para.font.size = Pt(24)
        title_para.font.bold = True
        title_para.font.color.rgb = RGBColor(255, 255, 255)
        
        # 描述
        desc_box = slide.shapes.add_textbox(Inches(left + 0.3), Inches(top + 1.4), Inches(3.8), Inches(0.8))
        desc_frame = desc_box.text_frame
        desc_frame.word_wrap = True
        desc_para = desc_frame.paragraphs[0]
        desc_para.text = desc
        desc_para.font.size = Pt(16)
        desc_para.font.color.rgb = RGBColor(255, 255, 255)
    
    return slide

def create_solution_slide(prs):
    """创建解决方案幻灯片"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(177, 101, 251)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.3), Inches(8.4), Inches(0.7))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "我们的解决方案"
    title_para.font.size = Pt(54)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(255, 255, 255)
    
    # 三个统计卡片
    stats = [("15+", "核心技能模块"), ("4", "渐进式学习阶段"), ("100%", "开源技术栈")]
    stat_positions = [0.5, 3.3, 6.1]
    
    for i, (num, label) in enumerate(stats):
        left = stat_positions[i]
        
        # 卡片背景
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(1.3), Inches(2.5), Inches(1.8))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(255, 255, 255)
        shape.line.fill.background()
        
        # 数字
        num_box = slide.shapes.add_textbox(Inches(left + 0.2), Inches(1.5), Inches(2.1), Inches(0.8))
        num_frame = num_box.text_frame
        num_para = num_frame.paragraphs[0]
        num_para.text = num
        num_para.font.size = Pt(56)
        num_para.font.bold = True
        num_para.font.color.rgb = RGBColor(102, 126, 234)
        num_para.alignment = PP_ALIGN.CENTER
        
        # 标签
        label_box = slide.shapes.add_textbox(Inches(left + 0.2), Inches(2.3), Inches(2.1), Inches(0.5))
        label_frame = label_box.text_frame
        label_para = label_frame.paragraphs[0]
        label_para.text = label
        label_para.font.size = Pt(18)
        label_para.font.color.rgb = RGBColor(127, 140, 141)
        label_para.alignment = PP_ALIGN.CENTER
    
    # 解决方案列表
    solutions = [
        "AI 智能教学：利用 qwen、codebuddy、claude 等 CLI 内置 LLM，提供个性化学习路径",
        "电商全流程覆盖：从商品上架到订单处理，从数据分析到营销推广",
        "跨境电商支持：多语言、多货币、国际物流、海外营销",
        "数据驱动决策：销售分析、流量分析、转化分析、决策支持",
        "教学效果优化：智能路由、个性化学习、实时诊断、自动评估"
    ]
    
    y_pos = 3.4
    for solution in solutions:
        text_box = slide.shapes.add_textbox(Inches(0.5), Inches(y_pos), Inches(9), Inches(0.5))
        text_frame = text_box.text_frame
        text_para = text_frame.paragraphs[0]
        text_para.text = "• " + solution
        text_para.font.size = Pt(22)
        text_para.font.color.rgb = RGBColor(255, 255, 255)
        y_pos += 0.55
    
    return slide

def create_features_slide(prs):
    """创建核心特性幻灯片"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(94, 168, 167)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.3), Inches(8.4), Inches(0.7))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "核心特性"
    title_para.font.size = Pt(54)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(255, 255, 255)
    
    # 四个特性卡片
    features = [
        ("🎯", "三位一体能力培养", "店铺运营 + 数据运营 + 跨境电商，全方位覆盖电商核心岗位"),
        ("📚", "四阶段渐进式教学", "理论讲解→实践操作→项目实践→反思提升，科学的学习路径"),
        ("🔗", "技能生态系统", "15 个技能形成完整的关联矩阵和整合路径，协同发展"),
        ("💻", "Medusa 开源基座", "基于成熟的开源电商平台，无授权费用，可定制扩展")
    ]
    
    positions = [(0.5, 1.4), (5, 1.4), (0.5, 4.2), (5, 4.2)]
    
    for i, (icon, title, desc) in enumerate(features):
        left, top = positions[i]
        
        # 卡片背景
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(4.3), Inches(2.3))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(255, 255, 255)
        shape.fill.transparency = 0.8
        shape.line.fill.background()
        
        # 图标
        icon_box = slide.shapes.add_textbox(Inches(left + 0.3), Inches(top + 0.2), Inches(1), Inches(0.6))
        icon_frame = icon_box.text_frame
        icon_para = icon_frame.paragraphs[0]
        icon_para.text = icon
        icon_para.font.size = Pt(42)
        
        # 标题
        title_box = slide.shapes.add_textbox(Inches(left + 0.3), Inches(top + 0.8), Inches(3.7), Inches(0.5))
        title_frame = title_box.text_frame
        title_para = title_frame.paragraphs[0]
        title_para.text = title
        title_para.font.size = Pt(24)
        title_para.font.bold = True
        title_para.font.color.rgb = RGBColor(255, 255, 255)
        
        # 描述
        desc_box = slide.shapes.add_textbox(Inches(left + 0.3), Inches(top + 1.3), Inches(3.7), Inches(0.9))
        desc_frame = desc_box.text_frame
        desc_frame.word_wrap = True
        desc_para = desc_frame.paragraphs[0]
        desc_para.text = desc
        desc_para.font.size = Pt(16)
        desc_para.font.color.rgb = RGBColor(255, 255, 255)
    
    return slide

def create_skills_slide(prs):
    """创建技能体系幻灯片"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.2), Inches(8.4), Inches(0.7))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "完整技能体系"
    title_para.font.size = Pt(48)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(28, 40, 51)
    
    # 核心基础技能标题
    section1 = slide.shapes.add_textbox(Inches(0.5), Inches(1), Inches(9), Inches(0.4))
    section1_frame = section1.text_frame
    section1_para = section1_frame.paragraphs[0]
    section1_para.text = "核心基础技能"
    section1_para.font.size = Pt(28)
    section1_para.font.bold = True
    section1_para.font.color.rgb = RGBColor(46, 64, 83)
    
    # 六个技能卡片
    skills = [
        ("AI 客户服务", "智能客服对话、问题解答、客户关系维护"),
        ("电商数据爬虫", "竞品数据采集、市场趋势分析、价格监控"),
        ("Medusa 店铺运营", "商品管理、订单处理、营销活动、客户服务"),
        ("AI 智能营销", "营销策略制定、广告投放优化、ROI 分析"),
        ("跨境电商运营", "多平台入驻、国际支付、跨境物流、海外营销"),
        ("直播电商运营", "直播策划、互动营销、主播培训、转化提升")
    ]
    
    positions = [(0.5, 1.5), (3.3, 1.5), (6.1, 1.5), (0.5, 3.2), (3.3, 3.2), (6.1, 3.2)]
    
    for i, (name, desc) in enumerate(skills):
        left, top = positions[i]
        
        # 卡片背景
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(2.6), Inches(1.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(255, 255, 255)
        shape.line.color.rgb = RGBColor(102, 126, 234)
        shape.line.width = Pt(3)
        
        # 技能名称
        name_box = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.2), Inches(2.2), Inches(0.5))
        name_frame = name_box.text_frame
        name_para = name_frame.paragraphs[0]
        name_para.text = name
        name_para.font.size = Pt(18)
        name_para.font.bold = True
        name_para.font.color.rgb = RGBColor(44, 62, 80)
        name_para.alignment = PP_ALIGN.CENTER
        
        # 技能描述
        desc_box = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.7), Inches(2.2), Inches(0.7))
        desc_frame = desc_box.text_frame
        desc_frame.word_wrap = True
        desc_para = desc_frame.paragraphs[0]
        desc_para.text = desc
        desc_para.font.size = Pt(14)
        desc_para.font.color.rgb = RGBColor(127, 140, 141)
        desc_para.alignment = PP_ALIGN.CENTER
    
    return slide

def create_pricing_slide(prs):
    """创建产品定价幻灯片"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(102, 126, 234)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.3), Inches(8.4), Inches(0.7))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "产品方案与定价"
    title_para.font.size = Pt(54)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(255, 255, 255)
    
    # 三个定价卡片
    tiers = [
        ("基础版", "¥30 万", ["单平台店铺运营", "基础运营课程包", "单一技能模块", "1 年内容更新服务", "远程技术支持"]),
        ("专业版", "¥60 万", ["多平台店铺运营", "专业技能课程包", "全部 15 个技能模块", "2 年内容更新服务", "优先技术支持", "师资培训课程"], True),
        ("企业版", "¥100 万+", ["全平台 + 独立站", "定制化课程开发", "技能模块定制", "终身内容更新", "驻场技术服务", "联合实验室建设"])
    ]
    
    positions = [0.3, 3.3, 6.3]
    
    for i, tier_data in enumerate(tiers):
        name, price, features, is_featured = tier_data if len(tier_data) == 4 else (*tier_data, False)
        left = positions[i]
        
        # 卡片背景
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(1.3), Inches(2.8), Inches(5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(255, 255, 255)
        if is_featured:
            shape.line.color.rgb = RGBColor(102, 126, 234)
            shape.line.width = Pt(4)
        else:
            shape.line.fill.background()
        
        # 套餐名称
        name_box = slide.shapes.add_textbox(Inches(left + 0.2), Inches(1.5), Inches(2.4), Inches(0.5))
        name_frame = name_box.text_frame
        name_para = name_frame.paragraphs[0]
        name_para.text = name
        name_para.font.size = Pt(32)
        name_para.font.bold = True
        name_para.font.color.rgb = RGBColor(44, 62, 80)
        name_para.alignment = PP_ALIGN.CENTER
        
        # 价格
        price_box = slide.shapes.add_textbox(Inches(left + 0.2), Inches(2), Inches(2.4), Inches(0.6))
        price_frame = price_box.text_frame
        price_para = price_frame.paragraphs[0]
        price_para.text = price
        price_para.font.size = Pt(42)
        price_para.font.bold = True
        price_para.font.color.rgb = RGBColor(102, 126, 234)
        price_para.alignment = PP_ALIGN.CENTER
        
        # 功能列表
        y_pos = 2.7
        for feature in features:
            feature_box = slide.shapes.add_textbox(Inches(left + 0.2), Inches(y_pos), Inches(2.4), Inches(0.4))
            feature_frame = feature_box.text_frame
            feature_para = feature_frame.paragraphs[0]
            feature_para.text = "✓ " + feature
            feature_para.font.size = Pt(16)
            feature_para.font.color.rgb = RGBColor(52, 152, 219)
            y_pos += 0.4
    
    return slide

def create_advantages_slide(prs):
    """创建核心优势幻灯片"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(177, 101, 251)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.3), Inches(8.4), Inches(0.7))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "为什么选择我们？"
    title_para.font.size = Pt(54)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(255, 255, 255)
    
    # 三个统计卡片
    stats = [("100%", "开源技术栈"), ("15+", "核心技能"), ("4", "学习阶段")]
    stat_positions = [0.5, 3.3, 6.1]
    
    for i, (num, label) in enumerate(stats):
        left = stat_positions[i]
        
        # 卡片背景
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(1.3), Inches(2.5), Inches(1.8))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(255, 255, 255)
        shape.line.fill.background()
        
        # 数字
        num_box = slide.shapes.add_textbox(Inches(left + 0.2), Inches(1.5), Inches(2.1), Inches(0.8))
        num_frame = num_box.text_frame
        num_para = num_frame.paragraphs[0]
        num_para.text = num
        num_para.font.size = Pt(56)
        num_para.font.bold = True
        num_para.font.color.rgb = RGBColor(177, 101, 251)
        num_para.alignment = PP_ALIGN.CENTER
        
        # 标签
        label_box = slide.shapes.add_textbox(Inches(left + 0.2), Inches(2.3), Inches(2.1), Inches(0.5))
        label_frame = label_box.text_frame
        label_para = label_frame.paragraphs[0]
        label_para.text = label
        label_para.font.size = Pt(18)
        label_para.font.color.rgb = RGBColor(127, 140, 141)
        label_para.alignment = PP_ALIGN.CENTER
    
    # 优势列表
    advantages = [
        "成本优势：基于 Medusa 开源电商平台，无授权费用，大幅降低建设成本",
        "技术领先：AI 驱动的智能化教学系统，个性化学习路径，实时学习效果评估",
        "体系完整：15 个技能模块形成完整的生态系统，覆盖电商全产业链",
        "持续进化：持久化进化架构，自动跟踪行业趋势，持续更新课程内容",
        "灵活部署：支持多高校独立部署，数据隔离，可根据需求灵活配置"
    ]
    
    y_pos = 3.4
    for advantage in advantages:
        text_box = slide.shapes.add_textbox(Inches(0.5), Inches(y_pos), Inches(9), Inches(0.5))
        text_frame = text_box.text_frame
        text_para = text_frame.paragraphs[0]
        text_para.text = "✓ " + advantage
        text_para.font.size = Pt(22)
        text_para.font.color.rgb = RGBColor(255, 255, 255)
        y_pos += 0.55
    
    # 底部标语
    slogan_box = slide.shapes.add_textbox(Inches(1), Inches(5.8), Inches(8), Inches(0.6))
    slogan_frame = slogan_box.text_frame
    slogan_para = slogan_frame.paragraphs[0]
    slogan_para.text = "🎯 打造电商专业 AI 实训平台标杆"
    slogan_para.font.size = Pt(28)
    slogan_para.font.bold = True
    slogan_para.font.color.rgb = RGBColor(255, 215, 0)
    slogan_para.alignment = PP_ALIGN.CENTER
    
    return slide

def create_contact_slide(prs):
    """创建联系我们幻灯片"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(94, 168, 167)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.3), Inches(8.4), Inches(0.7))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "联系我们"
    title_para.font.size = Pt(54)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(255, 255, 255)
    
    # 主标语
    slogan_box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(0.8))
    slogan_frame = slogan_box.text_frame
    slogan_para = slogan_frame.paragraphs[0]
    slogan_para.text = "期待与您合作，共创电商教育新未来！"
    slogan_para.font.size = Pt(36)
    slogan_para.font.color.rgb = RGBColor(255, 255, 255)
    slogan_para.alignment = PP_ALIGN.CENTER
    
    # 联系方式框
    contact_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2), Inches(2.5), Inches(6), Inches(2.5))
    contact_box.fill.solid()
    contact_box.fill.fore_color.rgb = RGBColor(255, 255, 255)
    contact_box.fill.transparency = 0.9
    contact_box.line.fill.background()
    
    # 联系方式
    contacts = [
        "📧 邮箱：contact@stigmergy-eb-edu.com",
        "📱 电话：400-XXX-XXXX",
        "🌐 官网：www.stigmergy-eb-edu.com",
        "💬 微信：stigmergy_edu"
    ]
    
    y_pos = 2.7
    for contact in contacts:
        contact_text = slide.shapes.add_textbox(Inches(2.2), Inches(y_pos), Inches(5.6), Inches(0.5))
        contact_frame = contact_text.text_frame
        contact_para = contact_frame.paragraphs[0]
        contact_para.text = contact
        contact_para.font.size = Pt(24)
        contact_para.font.color.rgb = RGBColor(44, 62, 80)
        y_pos += 0.55
    
    # 行动号召
    cta_box = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(8), Inches(0.6))
    cta_frame = cta_box.text_frame
    cta_para = cta_frame.paragraphs[0]
    cta_para.text = "立即预约演示，开启智能化电商教学之旅！"
    cta_para.font.size = Pt(28)
    cta_para.font.bold = True
    cta_para.font.color.rgb = RGBColor(255, 255, 255)
    cta_para.alignment = PP_ALIGN.CENTER
    
    return slide

def main():
    """主函数：创建完整的 PPT 演示文稿"""
    print("开始创建电商 AI 实训平台产品宣传 PPT...")
    
    # 创建演示文稿
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # 添加幻灯片
    slides = [
        ("封面", create_title_slide),
        ("市场痛点", create_pain_points_slide),
        ("解决方案", create_solution_slide),
        ("核心特性", create_features_slide),
        ("技能体系", create_skills_slide),
        ("产品定价", create_pricing_slide),
        ("核心优势", create_advantages_slide),
        ("联系我们", create_contact_slide)
    ]
    
    for slide_name, slide_func in slides:
        print(f"正在创建：{slide_name}")
        slide_func(prs)
    
    # 保存文件
    output_path = "F:\\aa\\stigmergy-eb-edu\\电商 AI 实训平台产品宣传.pptx"
    prs.save(output_path)
    print(f"\n✅ PPT 创建完成！保存位置：{output_path}")
    print(f"共包含 {len(prs.slides)} 张幻灯片")

if __name__ == "__main__":
    main()
