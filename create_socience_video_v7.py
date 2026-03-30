"""
SocienceAI 电影级宣传片生成脚本 v7
使用最新的 5 张图片，添加专业字幕和转场效果
风格：Coursera/edX/MIT 顶级学术平台
"""

from moviepy.editor import (
    ImageClip, 
    concatenate_videoclips, 
    CompositeVideoClip, 
    TextClip,
    ColorClip
)
from moviepy.video.fx.fadein import fadein
from moviepy.video.fx.fadeout import fadeout
import os

OUTPUT_DIR = "F:/aa/stigmergy-eb-edu"

# 使用最新的 5 张图片（按时间倒序取最新的）
IMAGES = [
    os.path.join(OUTPUT_DIR, "generated_image_1774800049795.jpg"),  # 最新
    os.path.join(OUTPUT_DIR, "generated_image_1774800049607.jpg"),
    os.path.join(OUTPUT_DIR, "generated_image_1774800049428.jpg"),
    os.path.join(OUTPUT_DIR, "generated_image_1774800049409.jpg"),
    os.path.join(OUTPUT_DIR, "generated_image_1774800049205.jpg"),
]

# 每段 12 秒，总共 60 秒
DURATIONS = [12, 12, 12, 12, 12]

# 文字信息
GITHUB_LINK = "github.com/stigmergy-eb-edu/socienceAI"
SLOGAN = "让社会科学更科学"
QUALITY_SCORE = "4.67/5.0"

def create_title_card():
    """创建开场标题卡片"""
    print("  创建开场标题...")
    
    # 深蓝色背景
    bg = ColorClip(size=(720, 1280), color=(10, 20, 50)).set_duration(5)
    
    # 主标题
    title = TextClip(
        "SocienceAI",
        fontsize=70,
        color='white',
        font='Arial',
        stroke_color='black',
        stroke_width=2
    ).set_pos('center').set_duration(5)
    
    # 副标题
    subtitle = TextClip(
        "社会科学方法论 AI 技能库",
        fontsize=32,
        color='#A0C0FF',
        font='Arial'
    ).set_pos(('center', 550)).set_duration(5)
    
    clip = CompositeVideoClip([bg, title, subtitle])
    return fadein(clip, 0.5).set_duration(5)

def create_scene_with_text(image_path, duration, text_overlay=None):
    """创建带文字的场景"""
    print(f"  处理：{os.path.basename(image_path)}")
    
    # 加载图片并调整大小
    clip = ImageClip(image_path)
    clip = clip.resize(height=1280)
    clip = clip.set_duration(duration)
    clip = fadein(clip, 1.0)
    clip = fadeout(clip, 1.0)
    
    # 如果有文字叠加
    if text_overlay:
        txt = TextClip(
            text_overlay,
            fontsize=28,
            color='white',
            font='Arial',
            stroke_color='black',
            stroke_width=1
        )
        txt = txt.set_pos(('center', 1150)).set_duration(duration)
        clip = CompositeVideoClip([clip, txt])
    
    return clip

def create_quality_scene():
    """创建质量评分展示场景"""
    print("  创建质量评分场景...")
    
    # 深蓝色背景
    bg = ColorClip(size=(720, 1280), color=(15, 25, 55)).set_duration(8)
    
    # 评分文字
    score_text = TextClip(
        QUALITY_SCORE,
        fontsize=80,
        color='#FFD700',  # 金色
        font='Arial',
        stroke_color='black',
        stroke_width=2
    ).set_pos(('center', 450)).set_duration(8)
    
    # 说明文字
    label = TextClip(
        "平均质量评分",
        fontsize=36,
        color='white',
        font='Arial'
    ).set_pos(('center', 380)).set_duration(8)
    
    # 星星符号
    stars = TextClip(
        "★★★★★",
        fontsize=50,
        color='#FFD700',
        font='Arial'
    ).set_pos(('center', 550)).set_duration(8)
    
    clip = CompositeVideoClip([bg, label, score_text, stars])
    return fadein(clip, 0.5).set_duration(8)

def create_github_scene():
    """创建 GitHub 链接展示场景"""
    print("  创建 GitHub 链接场景...")
    
    # 深蓝色渐变背景
    bg = ColorClip(size=(720, 1280), color=(10, 20, 50)).set_duration(10)
    
    # Logo 占位（用文字代替）
    logo = TextClip(
        "SocienceAI",
        fontsize=60,
        color='white',
        font='Arial',
        stroke_color='black',
        stroke_width=2
    ).set_pos(('center', 400)).set_duration(10)
    
    # GitHub 链接
    github = TextClip(
        GITHUB_LINK,
        fontsize=32,
        color='#A0C0FF',
        font='Arial'
    ).set_pos(('center', 550)).set_duration(10)
    
    # Slogan
    slogan = TextClip(
        SLOGAN,
        fontsize=42,
        color='#FFD700',
        font='Arial',
        stroke_color='black',
        stroke_width=1
    ).set_pos(('center', 700)).set_duration(10)
    
    clip = CompositeVideoClip([bg, logo, github, slogan])
    return fadein(clip, 1.0).set_duration(10)

def main():
    print("=" * 50)
    print("🎬 SocienceAI 电影级宣传片生成 v7")
    print("   风格：Coursera/edX/MIT 顶级学术平台")
    print("=" * 50)
    
    # 检查文件
    print("\n📁 检查素材文件...")
    for img in IMAGES:
        if not os.path.exists(img):
            print(f"❌ 文件不存在：{img}")
            return
    print("✅ 所有图片就绪\n")
    
    # 创建视频片段
    clips = []
    
    # 1. 开场标题 (5 秒)
    clips.append(create_title_card())
    
    # 2. 主体内容 - 使用图片场景 (约 37 秒)
    scene_texts = [
        "16 个专业 AI 技能 · 八大方法论领域",
        "质性研究 | 网络分析 | 场域分析 | 理论分析",
        "复杂系统建模 | 实证分析 | 商业分析",
        "子 Agent 并行执行 · 四层验证机制",
        "科研级严谨性 · 真实场景适用性"
    ]
    
    for i, (img, dur, text) in enumerate(zip(IMAGES, DURATIONS[:5], scene_texts)):
        clips.append(create_scene_with_text(img, dur, text))
    
    # 3. 质量评分展示 (8 秒)
    clips.append(create_quality_scene())
    
    # 4. GitHub 链接和 Slogan (10 秒)
    clips.append(create_github_scene())
    
    # 拼接所有片段
    print("\n🔗 拼接视频片段...")
    final_video = concatenate_videoclips(clips, method="chain")
    
    # 输出路径
    output_path = os.path.join(OUTPUT_DIR, "socienceAI_promo_final.mp4")
    print(f"\n💾 输出文件：{output_path}")
    print(f"⏱️  总时长：{final_video.duration:.1f}秒")
    print("⏳ 开始渲染（这可能需要几分钟）...\n")
    
    # 渲染视频
    final_video.write_videofile(
        output_path,
        fps=24,
        codec='libx264',
        preset='medium',
        bitrate='2000k',
        audio=False
    )
    
    print("\n" + "=" * 50)
    print("✅ 视频生成完成！")
    print(f"📹 文件：{output_path}")
    print(f"⏱️  时长：{final_video.duration:.1f}秒")
    print(f"🔗 GitHub: {GITHUB_LINK}")
    print(f"💬 Slogan: {SLOGAN}")
    print(f"⭐ 评分：{QUALITY_SCORE}")
    print("=" * 50)

if __name__ == "__main__":
    main()
