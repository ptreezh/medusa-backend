from pptx import Presentation
from pptx.util import Inches, Pt, Cm
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# 创建演示文稿 - 16:9 比例
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# 定义配色方案 - 现代渐变紫蓝
COLORS = {
    'primary_dark': RGBColor(15, 23, 42),
    'primary': RGBColor(99, 102, 241),
    'secondary': RGBColor(168, 85, 247),
    'accent': RGBColor(236, 72, 153),
    'success': RGBColor(34, 197, 94),
    'warning': RGBColor(234, 179, 8),
    'white': RGBColor(255, 255, 255),
    'light_gray': RGBColor(243, 244, 246),
    'medium_gray': RGBColor(156, 163, 175),
    'dark_gray': RGBColor(75, 85, 99),
}

def add_title_slide(prs, title, subtitle, logo_text=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS['primary_dark']
    shape.line.fill.background()
    
    circle1 = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10), Inches(-2), Inches(5), Inches(5))
    circle1.fill.solid()
    circle1.fill.fore_color.rgb = COLORS['primary']
    circle1.fill.transparency = 0.3
    circle1.line.fill.background()
    
    circle2 = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(-1), Inches(5), Inches(4), Inches(4))
    circle2.fill.solid()
    circle2.fill.fore_color.rgb = COLORS['accent']
    circle2.fill.transparency = 0.2
    circle2.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11), Inches(2))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = title
    title_para.font.size = Pt(64)
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['white']
    title_para.alignment = PP_ALIGN.CENTER
    
    subtitle_box = slide.shapes.add_textbox(Inches(1.5), Inches(4.2), Inches(10), Inches(1))
    sub_frame = subtitle_box.text_frame
    sub_para = sub_frame.paragraphs[0]
    sub_para.text = subtitle
    sub_para.font.size = Pt(28)
    sub_para.font.color.rgb = COLORS['light_gray']
    sub_para.alignment = PP_ALIGN.CENTER
    
    if logo_text:
        logo_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(3), Inches(0.5))
        logo_frame = logo_box.text_frame
        logo_para = logo_frame.paragraphs[0]
        logo_para.text = logo_text
        logo_para.font.size = Pt(20)
        logo_para.font.bold = True
        logo_para.font.color.rgb = COLORS['white']
    
    return slide

def add_section_slide(prs, title, icon="📊"):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS['white']
    shape.line.fill.background()
    
    left_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.3), prs.slide_height)
    left_bar.fill.solid()
    left_bar.fill.fore_color.rgb = COLORS['primary']
    left_bar.line.fill.background()
    
    icon_box = slide.shapes.add_textbox(Inches(1.5), Inches(2.5), Inches(2), Inches(2))
    icon_frame = icon_box.text_frame
    icon_para = icon_frame.paragraphs[0]
    icon_para.text = icon
    icon_para.font.size = Pt(120)
    icon_para.alignment = PP_ALIGN.CENTER
    
    title_box = slide.shapes.add_textbox(Inches(4), Inches(3), Inches(8), Inches(1.5))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = title
    title_para.font.size = Pt(54)
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary_dark']
    
    return slide

def add_content_slide(prs, title, content_items, show_bullets=True):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS['white']
    shape.line.fill.background()
    
    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.25))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = COLORS['primary']
    top_bar.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.5), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = title
    title_para.font.size = Pt(40)
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary_dark']
    
    if isinstance(content_items, list):
        content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.5), Inches(5))
        content_frame = content_box.text_frame
        content_frame.word_wrap = True
        
        for i, item in enumerate(content_items):
            if i == 0:
                para = content_frame.paragraphs[0]
            else:
                para = content_frame.add_paragraph()
            para.text = "•  " + item if show_bullets and isinstance(item, str) else item
            para.font.size = Pt(24)
            para.font.color.rgb = COLORS['dark_gray']
            para.space_after = Pt(16)
            para.line_spacing = 1.5
    
    return slide

def add_stats_slide(prs, title, stats_data):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS['white']
    shape.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.5), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = title
    title_para.font.size = Pt(40)
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary_dark']
    
    card_width = (prs.slide_width - Inches(2)) / len(stats_data) - Inches(0.3)
    
    for i, stat in enumerate(stats_data):
        left = Inches(1) + i * (card_width + Inches(0.3))
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(2.2), card_width, Inches(3.5))
        card.fill.solid()
        card.fill.fore_color.rgb = COLORS['primary_dark']
        card.line.fill.background()
        
        num_box = slide.shapes.add_textbox(left, Inches(2.5), card_width, Inches(1.5))
        num_frame = num_box.text_frame
        num_para = num_frame.paragraphs[0]
        num_para.text = stat['number']
        num_para.font.size = Pt(64)
        num_para.font.bold = True
        num_para.font.color.rgb = COLORS['secondary']
        num_para.alignment = PP_ALIGN.CENTER
        
        label_box = slide.shapes.add_textbox(left, Inches(3.8), card_width, Inches(0.8))
        label_frame = label_box.text_frame
        label_para = label_frame.paragraphs[0]
        label_para.text = stat['label']
        label_para.font.size = Pt(20)
        label_para.font.color.rgb = COLORS['light_gray']
        label_para.alignment = PP_ALIGN.CENTER
    
    return slide

def add_comparison_slide(prs, title, items):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS['white']
    shape.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.5), Inches(0.8))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = title
    title_para.font.size = Pt(40)
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary_dark']
    
    card_width = Inches(5.8)
    card_height = Inches(2.8)
    positions = [(Inches(0.8), Inches(1.8)), (Inches(6.9), Inches(1.8)), (Inches(0.8), Inches(4.8)), (Inches(6.9), Inches(4.8))]
    colors = [COLORS['primary'], COLORS['secondary'], COLORS['accent'], COLORS['success']]
    
    for i, item in enumerate(items[:4]):
        left, top = positions[i]
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, card_width, card_height)
        card.fill.solid()
        card.fill.fore_color.rgb = colors[i]
        card.line.fill.background()
        
        icon_box = slide.shapes.add_textbox(left + Inches(0.3), top + Inches(0.3), Inches(1), Inches(1))
        icon_frame = icon_box.text_frame
        icon_para = icon_frame.paragraphs[0]
        icon_para.text = item.get('icon', '★')
        icon_para.font.size = Pt(40)
        icon_para.font.color.rgb = COLORS['white']
        
        title_card = slide.shapes.add_textbox(left + Inches(1.3), top + Inches(0.3), card_width - Inches(1.6), Inches(0.8))
        title_frame = title_card.text_frame
        title_para = title_frame.paragraphs[0]
        title_para.text = item['title']
        title_para.font.size = Pt(22)
        title_para.font.bold = True
        title_para.font.color.rgb = COLORS['white']
        
        desc_box = slide.shapes.add_textbox(left + Inches(0.3), top + Inches(1.1), card_width - Inches(0.6), Inches(1.5))
        desc_frame = desc_box.text_frame
        desc_frame.word_wrap = True
        desc_para = desc_frame.paragraphs[0]
        desc_para.text = item['description']
        desc_para.font.size = Pt(16)
        desc_para.font.color.rgb = COLORS['white']
        desc_para.line_spacing = 1.4
    
    return slide

def add_pricing_slide(prs, title, pricing_tiers):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS['white']
    shape.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.5), Inches(0.8))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = title
    title_para.font.size = Pt(40)
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary_dark']
    
    card_width = Inches(3.8)
    card_height = Inches(5.2)
    positions = [(Inches(0.6), False), (Inches(4.7), True), (Inches(8.8), False)]
    
    for i, (left, is_featured) in enumerate(positions):
        tier = pricing_tiers[i]
        
        if is_featured:
            card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left - Inches(0.1), Inches(1.5), card_width + Inches(0.2), card_height + Inches(0.3))
            card.fill.solid()
            card.fill.fore_color.rgb = COLORS['primary']
            card.line.width = Pt(3)
            card.line.color.rgb = COLORS['secondary']
            
            badge = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left + Inches(2.5), Inches(1.2), Inches(1.5), Inches(0.8))
            badge.fill.solid()
            badge.fill.fore_color.rgb = COLORS['accent']
            badge.line.fill.background()
            badge_text = slide.shapes.add_textbox(left + Inches(2.7), Inches(1.35), Inches(1.1), Inches(0.5))
            badge_frame = badge_text.text_frame
            badge_para = badge_frame.paragraphs[0]
            badge_para.text = "推荐"
            badge_para.font.size = Pt(14)
            badge_para.font.bold = True
            badge_para.font.color.rgb = COLORS['white']
            badge_para.alignment = PP_ALIGN.CENTER
        else:
            card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(1.5), card_width, card_height)
            card.fill.solid()
            card.fill.fore_color.rgb = COLORS['white']
            card.line.width = Pt(2)
            card.line.color.rgb = COLORS['medium_gray']
        
        name_y = Inches(1.8) if is_featured else Inches(1.7)
        name_box = slide.shapes.add_textbox(left + Inches(0.3), name_y, card_width - Inches(0.6), Inches(0.6))
        name_frame = name_box.text_frame
        name_para = name_frame.paragraphs[0]
        name_para.text = tier['name']
        name_para.font.size = Pt(28)
        name_para.font.bold = True
        name_para.font.color.rgb = COLORS['primary_dark'] if not is_featured else COLORS['white']
        name_para.alignment = PP_ALIGN.CENTER
        
        price_y = Inches(2.4) if is_featured else Inches(2.3)
        price_box = slide.shapes.add_textbox(left + Inches(0.3), price_y, card_width - Inches(0.6), Inches(1))
        price_frame = price_box.text_frame
        price_para = price_frame.paragraphs[0]
        price_para.text = tier['price']
        price_para.font.size = Pt(42)
        price_para.font.bold = True
        price_para.font.color.rgb = COLORS['secondary'] if not is_featured else COLORS['white']
        price_para.alignment = PP_ALIGN.CENTER
        
        features_y = Inches(3.2) if is_featured else Inches(3.1)
        features_box = slide.shapes.add_textbox(left + Inches(0.3), features_y, card_width - Inches(0.6), Inches(2.5))
        features_frame = features_box.text_frame
        features_frame.word_wrap = True
        
        for j, feature in enumerate(tier['features']):
            if j == 0:
                para = features_frame.paragraphs[0]
            else:
                para = features_frame.add_paragraph()
            para.text = "✓  " + feature
            para.font.size = Pt(16)
            para.font.color.rgb = COLORS['dark_gray'] if not is_featured else COLORS['white']
            para.space_after = Pt(8)
    
    return slide

def add_roadmap_slide(prs, title, stages):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS['white']
    shape.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.5), Inches(0.8))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = title
    title_para.font.size = Pt(40)
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['primary_dark']
    
    timeline_y = Inches(3)
    line_start = Inches(1)
    line_end = prs.slide_width - Inches(1)
    
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, line_start, timeline_y + Inches(0.35), line_end - line_start, Inches(0.1))
    line.fill.solid()
    line.fill.fore_color.rgb = COLORS['primary']
    line.line.fill.background()
    
    stage_width = (line_end - line_start) / len(stages)
    colors = [COLORS['primary'], COLORS['secondary'], COLORS['accent'], COLORS['success']]
    
    for i, stage in enumerate(stages):
        center_x = line_start + i * stage_width + stage_width / 2
        
        circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, center_x - Inches(0.4), timeline_y, Inches(0.8), Inches(0.8))
        circle.fill.solid()
        circle.fill.fore_color.rgb = colors[i % len(colors)]
        circle.line.fill.background()
        
        num_box = slide.shapes.add_textbox(center_x - Inches(0.3), timeline_y + Inches(0.15), Inches(0.6), Inches(0.5))
        num_frame = num_box.text_frame
        num_para = num_frame.paragraphs[0]
        num_para.text = str(i + 1)
        num_para.font.size = Pt(28)
        num_para.font.bold = True
        num_para.font.color.rgb = COLORS['white']
        num_para.alignment = PP_ALIGN.CENTER
        
        title_box = slide.shapes.add_textbox(center_x - Inches(1.2), timeline_y + Inches(1), Inches(2.4), Inches(0.6))
        title_frame = title_box.text_frame
        title_para = title_frame.paragraphs[0]
        title_para.text = stage['title']
        title_para.font.size = Pt(18)
        title_para.font.bold = True
        title_para.font.color.rgb = COLORS['primary_dark']
        title_para.alignment = PP_ALIGN.CENTER
        
        desc_box = slide.shapes.add_textbox(center_x - Inches(1.3), timeline_y + Inches(1.5), Inches(2.6), Inches(1.2))
        desc_frame = desc_box.text_frame
        desc_frame.word_wrap = True
        desc_para = desc_frame.paragraphs[0]
        desc_para.text = stage['description']
        desc_para.font.size = Pt(13)
        desc_para.font.color.rgb = COLORS['dark_gray']
        desc_para.alignment = PP_ALIGN.CENTER
    
    return slide

def add_contact_slide(prs, title, contact_info):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS['primary_dark']
    shape.line.fill.background()
    
    circle1 = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10), Inches(-2), Inches(5), Inches(5))
    circle1.fill.solid()
    circle1.fill.fore_color.rgb = COLORS['primary']
    circle1.fill.transparency = 0.3
    circle1.line.fill.background()
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(11), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = title
    title_para.font.size = Pt(48)
    title_para.font.bold = True
    title_para.font.color.rgb = COLORS['white']
    title_para.alignment = PP_ALIGN.CENTER
    
    info_box = slide.shapes.add_textbox(Inches(2), Inches(3), Inches(9), Inches(3))
    info_frame = info_box.text_frame
    info_frame.word_wrap = True
    
    for i, info in enumerate(contact_info):
        if i == 0:
            para = info_frame.paragraphs[0]
        else:
            para = info_frame.add_paragraph()
        para.text = info
        para.font.size = Pt(26)
        para.font.color.rgb = COLORS['light_gray']
        para.alignment = PP_ALIGN.CENTER
        para.space_after = Pt(20)
    
    return slide

# ==================== 创建 PPT ====================
print("开始创建电商 AI 实训平台产品宣传 PPT v2...")

# Slide 1: 封面
print("正在创建：封面页")
slide1 = add_title_slide(prs, "电商 AI 实训平台", "基于 Stigmergy 的智能化电商人才培养解决方案", "stigmergy-eb-edu")

# Slide 2: 市场痛点
print("正在创建：市场痛点")
slide2 = add_section_slide(prs, "市场痛点", "⚠️")

# Slide 3: 痛点详情
print("正在创建：痛点分析")
pain_points = [
    {'icon': '❌', 'title': '理论与实践脱节', 'description': '传统教学缺乏真实电商环境，学生毕业后难以快速上手'},
    {'icon': '⚙️', 'title': '技能培养碎片化', 'description': '课程内容分散，缺乏系统化的技能体系和渐进式培养路径'},
    {'icon': '💰', 'title': '平台建设成本高', 'description': '商业软件授权费用昂贵，学校预算有限难以承担'},
    {'icon': '📉', 'title': '教学效果难评估', 'description': '缺乏数据驱动的教学评估体系，无法精准掌握学生学习效果'},
]
slide3 = add_comparison_slide(prs, "传统电商教育面临的四大挑战", pain_points)

# Slide 4: 解决方案
print("正在创建：解决方案")
slide4 = add_stats_slide(prs, "我们的解决方案", [
    {'number': '15+', 'label': '核心技能模块'},
    {'number': '4', 'label': '渐进式学习阶段'},
    {'number': '100%', 'label': '开源技术栈'},
])

solution_box = slide4.shapes.add_textbox(Inches(0.8), Inches(5.8), Inches(11.5), Inches(1.5))
solution_frame = solution_box.text_frame
solution_frame.word_wrap = True
solutions = [
    "AI 智能教学：利用 qwen、codebuddy、claude 等 CLI 内置 LLM，提供个性化学习路径",
    "电商全流程覆盖：从商品上架到订单处理，从数据分析到营销推广",
    "跨境电商支持：多语言、多货币、国际物流、海外营销",
]
for i, sol in enumerate(solutions):
    if i == 0:
        para = solution_frame.paragraphs[0]
    else:
        para = solution_frame.add_paragraph()
    para.text = "✓  " + sol
    para.font.size = Pt(18)
    para.font.color.rgb = COLORS['dark_gray']
    para.space_after = Pt(10)

# Slide 5: 核心特性
print("正在创建：核心特性")
features = [
    {'icon': '🎯', 'title': '三位一体能力培养', 'description': '店铺运营 + 数据运营 + 跨境电商\n全方位覆盖电商核心岗位'},
    {'icon': '📚', 'title': '四阶段渐进式教学', 'description': '理论讲解→实践操作→项目实践→反思提升\n科学的学习路径'},
    {'icon': '🔗', 'title': '技能生态系统', 'description': '15 个技能形成完整的关联矩阵\n和整合路径，协同发展'},
    {'icon': '💻', 'title': 'Medusa 开源基座', 'description': '基于成熟的开源电商平台\n无授权费用，可定制扩展'},
]
slide5 = add_comparison_slide(prs, "核心特性", features)

# Slide 6: 技能体系
print("正在创建：技能体系")
skills_content = [
    "核心基础技能：",
    "AI 客户服务 - 智能客服对话、问题解答、客户关系维护",
    "电商数据爬虫 - 竞品数据采集、市场趋势分析、价格监控",
    "Medusa 店铺运营 - 商品管理、订单处理、营销活动、客户服务",
    "",
    "专业运营技能：",
    "AI 智能营销 - 营销策略制定、广告投放优化、ROI 分析",
    "跨境电商运营 - 多平台入驻、国际支付、跨境物流、海外营销",
    "直播电商运营 - 直播策划、互动营销、主播培训、转化提升",
    "",
    "数据分析技能：",
    "Medusa 数据运营 - 销售分析、流量分析、转化分析、决策支持",
    "",
    "系统管理技能：",
    "跨境物流管理 - 国际物流方案、成本优化、供应链管理",
    "Evolution 自动化进化 - 系统监控、自动化评估、持续优化",
]
slide6 = add_content_slide(prs, "完整技能体系（15 个核心模块）", skills_content, show_bullets=False)

# Slide 7: 课程体系
print("正在创建：课程体系")
roadmap_stages = [
    {'title': '基础课程', 'description': '4 周 · 144 学时\n电商基础理论\nAI 客服入门\n数据采集基础\n店铺运营实践'},
    {'title': '运营进阶', 'description': '6 周 · 240 学时\nAI 营销策略\n跨境电商实务\n直播运营技巧\n全渠道策划'},
    {'title': '深度运营', 'description': '8 周 · 256 学时\n私域流量构建\n社交电商实战\n数据分析决策\n数据驱动优化'},
    {'title': '系统管理', 'description': '4 周 · 176 学时\n跨境物流管理\n系统自动化\n项目综合管理\n跨境电商实训'},
]
slide7 = add_roadmap_slide(prs, "四阶段课程体系", roadmap_stages)

# Slide 8: 产品定价
print("正在创建：产品定价")
pricing_tiers = [
    {'name': '基础版', 'price': '¥30 万', 'features': ['单平台店铺运营', '基础运营课程包', '单一技能模块', '1 年内容更新服务', '远程技术支持']},
    {'name': '专业版', 'price': '¥60 万', 'features': ['多平台店铺运营', '专业技能课程包', '全部 15 个技能模块', '2 年内容更新服务', '优先技术支持', '师资培训课程']},
    {'name': '企业版', 'price': '¥100 万+', 'features': ['全平台 + 独立站', '定制化课程开发', '技能模块定制', '终身内容更新', '驻场技术服务', '联合实验室建设']},
]
slide8 = add_pricing_slide(prs, "产品方案与定价", pricing_tiers)

# Slide 9: 核心优势
print("正在创建：核心优势")
advantages = [
    {'icon': '💿', 'title': '成本优势', 'description': '基于 Medusa 开源电商平台，无授权费用，大幅降低建设成本'},
    {'icon': '🤖', 'title': '技术领先', 'description': 'AI 驱动的智能化教学系统，个性化学习路径，实时学习效果评估'},
    {'icon': '🔗', 'title': '体系完整', 'description': '15 个技能模块形成完整的生态系统，覆盖电商全产业链'},
    {'icon': '📈', 'title': '持续进化', 'description': '持久化进化架构，自动跟踪行业趋势，持续更新课程内容'},
]
slide9 = add_comparison_slide(prs, "为什么选择我们？", advantages)

# Slide 10: 商业化路径
print("正在创建：发展路径")
business_roadmap = [
    {'title': 'MVP 验证', 'description': '1-2 月\n打磨核心功能\n3 所试点学校签约'},
    {'title': '产品化', 'description': '3-4 月\n标准化交付\n产品手册、定价体系'},
    {'title': '规模化', 'description': '5-8 月\n区域推广\n20 所学校签约'},
    {'title': '生态化', 'description': '9-12 月\n建立渠道\n50 所学校 + 10 个渠道商'},
]
slide10 = add_roadmap_slide(prs, "商业化发展路径", business_roadmap)

# Slide 11: 商业模式
print("正在创建：商业模式")
business_model_content = [
    "三大收入来源：",
    "",
    "💿  软件授权 - 一次性授权费用，根据版本和功能模块定价",
    "",
    "📚  课程内容订阅 - 年度内容更新服务，持续稳定的订阅收入",
    "",
    "👨‍🏫  师资培训 - 教师认证培训服务，培训 + 认证双重收益",
    "",
    "目标客户：高职院校、中职学校、培训机构",
    "核心价值：AI 赋能、真实电商环境、渐进式技能培养",
]
slide11 = add_content_slide(prs, "商业模式", business_model_content, show_bullets=False)

# Slide 12: 联系我们
print("正在创建：封底页")
contact_info = ["期待与您合作！", "", "📧 contact@stigmergy-eb-edu.com", "🌐 https://github.com/stigmergy/stigmergy-eb-edu", "📱 扫码获取详细产品手册"]
slide12 = add_contact_slide(prs, "携手共创电商人才培养新未来", contact_info)

# 保存 PPT
output_path = "F:\\aa\\stigmergy-eb-edu\\电商 AI 实训平台产品宣传_v2.pptx"
prs.save(output_path)

print(f"\n✅ PPT v2 创建完成！保存位置：{output_path}")
print(f"共包含 {len(prs.slides)} 张幻灯片")
print("\n设计改进：")
print("  • 现代紫蓝渐变配色方案")
print("  • 卡片式布局，视觉层次清晰")
print("  • 圆角设计和装饰元素")
print("  • 专业的字体大小对比")
print("  • 图标与色彩完美结合")
