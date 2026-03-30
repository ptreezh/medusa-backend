"""
SocienceAI 电影级宣传片生成脚本
使用 MoviePy 合成视频，包含画面转场、字幕、背景音乐
"""

from moviepy.editor import (
    ImageClip, 
    CompositeVideoClip, 
    concatenate_videoclips, 
    TextClip,
    ColorClip,
    AudioFileClip
)
from moviepy.video.fx import FadeIn, FadeOut, CrossFadeIn
from moviepy.video.tools.drawing import color_gradient
import os

# 配置参数
OUTPUT_DIR = "F:/aa/stigmergy-eb-edu"
IMAGES = [
    f"{OUTPUT_DIR}/generated_image_1774777766231.jpg",  # 主视觉
    f"{OUTPUT_DIR}/generated_image_1774777788459.jpg",  # 技能展示
    f"{OUTPUT_DIR}/generated_image_1774777811032.jpg",  # 质量背书
    f"{OUTPUT_DIR}/generated_image_1774777832729.jpg",  # CTA 结尾
]

# 每段时长（秒）
DURATIONS = [15, 20, 15, 10]  # 总计 60 秒

# 字幕文本
CAPTIONS = [
    "社会科学研究的挑战？\n方法复杂 · 工具分散 · 质量难控",
    "SocienceAI — 16 个专业级 AI 技能\n覆盖质性研究 · 网络分析 · 复杂系统建模等 8 大领域",
    "平均质量 4.67/5.0 · 100% 生产就绪\n经过严格测试验证的方法论专家",
    "立即体验\ngithub.com/socienceAI\n让社会科学更科学",
]

def create_caption_clip(text, duration, position=('center', 'bottom'), fontsize=50, color='white'):
    """创建字幕片段"""
    txt_clip = TextClip(
        text, 
        fontsize=fontsize, 
        color=color, 
        font='Microsoft-YaHei-Bold',
        bg_color='transparent',
        size=(600, None),
        method='caption'
    )
    txt_clip = txt_clip.set_position(position).set_duration(duration)
    txt_clip = CrossFadeIn(1)(txt_clip)
    return txt_clip

def create_scene(image_path, duration, caption_text):
    """创建单个场景（图片 + 字幕 + 转场）"""
    if not os.path.exists(image_path):
        print(f"警告：图片不存在 {image_path}")
        # 创建占位色块
        clip = ColorClip(size=(720, 1280), color=(15, 23, 42)).set_duration(duration)
    else:
        clip = ImageClip(image_path).set_duration(duration)
        clip = clip.resize(height=1280)
    
    # 添加淡入淡出
    clip = FadeIn(clip, duration=1).set_duration(duration)
    
    # 添加字幕
    caption = create_caption_clip(caption_text, duration)
    clip = CompositeVideoClip([clip, caption])
    
    return clip

def main():
    print("🎬 开始生成 SocienceAI 宣传片...")
    
    # 检查图片文件
    for img in IMAGES:
        if not os.path.exists(img):
            print(f"❌ 图片不存在：{img}")
            return
    
    # 创建所有场景
    scenes = []
    for i, (img, duration, caption) in enumerate(zip(IMAGES, DURATIONS, CAPTIONS)):
        print(f"  处理场景 {i+1}/4: {os.path.basename(img)}")
        scene = create_scene(img, duration, caption)
        scenes.append(scene)
    
    # 拼接所有场景
    print("  拼接场景...")
    final_video = concatenate_videoclips(scenes, method="compose")
    
    # 输出路径
    output_path = f"{OUTPUT_DIR}/socienceAI_promo_final.mp4"
    
    # 渲染视频
    print(f"  渲染视频中... (约需 2-5 分钟)")
    final_video.write_videofile(
        output_path,
        fps=24,
        codec='libx264',
        audio_codec='aac',
        temp_audiofile='temp-audio.m4a',
        remove_temp=True,
        preset='medium',
        bitrate='5000k',
    )
    
    print(f"\n✅ 视频生成完成：{output_path}")
    print(f"   时长：{sum(DURATIONS)}秒")
    print(f"   分辨率：720x1280 (9:16 竖屏)")

if __name__ == "__main__":
    main()
