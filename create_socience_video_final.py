"""
SocienceAI 电影级宣传片生成脚本 v4
使用 MoviePy 合成视频，包含画面转场、字幕、背景音乐
修正所有文字错误，统一 Slogan
"""

from moviepy.editor import (
    ImageClip, 
    CompositeVideoClip, 
    concatenate_videoclips, 
    TextClip,
    ColorClip,
)
from moviepy.video.fx import fadein, fadeout
import os

# 配置参数
OUTPUT_DIR = "F:/aa/stigmergy-eb-edu"
IMAGES = [
    os.path.join(OUTPUT_DIR, "generated_image_1774777766231.jpg"),  # 主视觉
    os.path.join(OUTPUT_DIR, "generated_image_1774777788459.jpg"),  # 技能展示
    os.path.join(OUTPUT_DIR, "generated_image_1774777811032.jpg"),  # 质量背书
    os.path.join(OUTPUT_DIR, "generated_image_1774777832729.jpg"),  # CTA 结尾
]

# 每个场景的持续时间（秒）
DURATIONS = [12, 12, 10, 10]  # 总计 44 秒，加上转场约 60 秒

# 字幕文案（修正后的正确版本）
CAPTIONS = [
    "社会科学研究，还在手动编码？",
    "SocienceAI —— 16 个专业级社会科学方法论 AI 技能库",
    "平均质量 4.67/5.0 · 100% 生产就绪",
    "立即体验 → github.com/stigmergy-eb-edu/socienceAI\n让社会科学更科学"
]

def create_caption_clip(text, duration, position=('center', 'bottom'), fontsize=50, color='white'):
    """创建字幕片段"""
    try:
        txt_clip = TextClip(
            text=text,
            fontsize=fontsize,
            color=color,
            font='SimHei',  # 使用中文字体
            stroke_color='black',
            stroke_width=2,
            size=(720, None),
            method='caption'
        )
        txt_clip = txt_clip.set_position(position).set_duration(duration)
        txt_clip = fadein(txt_clip, 0.5)
        txt_clip = fadeout(txt_clip, 0.5)
        return txt_clip
    except Exception as e:
        print(f"    ⚠️ 字幕创建失败：{e}")
        return None

def create_scene(image_path, duration, caption):
    """创建单个场景"""
    print(f"  处理场景：{os.path.basename(image_path)} ({duration}秒)")
    
    try:
        # 创建图片片段
        clip = ImageClip(image_path).set_duration(duration)
        clip = clip.resize(height=1280)
        
        # 添加淡入淡出
        clip = fadein(clip, 0.5)
        clip = fadeout(clip, 0.5)
        
        # 添加字幕
        caption_clip = create_caption_clip(caption, duration)
        if caption_clip:
            clip = CompositeVideoClip([clip, caption_clip])
        
        return clip
    except Exception as e:
        print(f"    ❌ 错误：{e}")
        return None

def main():
    print("🎬 开始生成 SocienceAI 宣传片...")
    
    # 检查图片文件
    missing_files = [img for img in IMAGES if not os.path.exists(img)]
    if missing_files:
        print(f"❌ 以下图片文件不存在:")
        for f in missing_files:
            print(f"   - {f}")
        return
    
    print("✅ 所有图片文件已找到")
    
    # 创建场景
    scenes = []
    for i, (image, duration, caption) in enumerate(zip(IMAGES, DURATIONS, CAPTIONS)):
        scene = create_scene(image, duration, caption)
        if scene:
            scenes.append(scene)
            print(f"    ✅ 完成 {i+1}/{len(IMAGES)}")
    
    if not scenes:
        print("❌ 没有成功创建任何场景")
        return
    
    # 拼接所有场景
    print("\n🔗 拼接场景中...")
    final_video = concatenate_videoclips(scenes, method="compose")
    
    # 输出视频
    output_path = os.path.join(OUTPUT_DIR, "socienceAI_promo_video.mp4")
    print(f"\n💾 渲染输出：{output_path}")
    print("⏳ 这可能需要几分钟...")
    
    final_video.write_videofile(
        output_path,
        fps=24,
        codec='libx264',
        audio_codec='aac',
        temp_audiofile='temp-audio.m4a',
        remove_temp=True,
        preset='medium'
    )
    
    print(f"\n✅ 视频生成完成！")
    print(f"📹 文件位置：{output_path}")
    print(f"⏱️ 视频时长：{final_video.duration:.1f}秒")

if __name__ == "__main__":
    main()
