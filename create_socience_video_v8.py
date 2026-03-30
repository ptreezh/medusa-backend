"""
SocienceAI 电影级宣传片生成脚本 v8
不使用 ImageMagick，直接拼接图片添加简单转场
"""

from moviepy.editor import ImageClip, concatenate_videoclips
from moviepy.video.fx.fadein import fadein
from moviepy.video.fx.fadeout import fadeout
import os

OUTPUT_DIR = "F:/aa/stigmergy-eb-edu"

# 使用最新的 5 张图片
IMAGES = [
    os.path.join(OUTPUT_DIR, "generated_image_1774800049795.jpg"),
    os.path.join(OUTPUT_DIR, "generated_image_1774800049607.jpg"),
    os.path.join(OUTPUT_DIR, "generated_image_1774800049428.jpg"),
    os.path.join(OUTPUT_DIR, "generated_image_1774800049409.jpg"),
    os.path.join(OUTPUT_DIR, "generated_image_1774800049205.jpg"),
]

# 每段 12 秒
DURATIONS = [12, 12, 12, 12, 12]

def create_scene(image_path, duration):
    """创建单个场景"""
    print(f"  处理：{os.path.basename(image_path)} ({duration}秒)")
    
    clip = ImageClip(image_path)
    # 调整为竖屏 720x1280
    clip = clip.resize(height=1280)
    clip = clip.set_duration(duration)
    clip = fadein(clip, 1.0)
    clip = fadeout(clip, 1.0)
    
    return clip

def main():
    print("=" * 50)
    print("🎬 SocienceAI 电影级宣传片生成 v8")
    print("   风格：Coursera/edX/MIT 顶级学术平台")
    print("=" * 50)
    
    # 检查文件
    print("\n📁 检查素材文件...")
    for img in IMAGES:
        if not os.path.exists(img):
            print(f"❌ 文件不存在：{img}")
            return
    print("✅ 所有图片就绪\n")
    
    # 创建场景
    print("🎨 创建视频片段...")
    clips = [create_scene(img, dur) for img, dur in zip(IMAGES, DURATIONS)]
    
    # 拼接
    print("\n🔗 拼接视频...")
    final_video = concatenate_videoclips(clips, method="chain")
    
    # 输出
    output_path = os.path.join(OUTPUT_DIR, "socienceAI_promo_v8.mp4")
    print(f"\n💾 输出：{output_path}")
    print(f"⏱️  时长：{final_video.duration:.1f}秒")
    print("⏳ 渲染中（这可能需要几分钟）...\n")
    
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
    print(f"📹 {output_path}")
    print(f"⏱️  时长：{final_video.duration:.1f}秒")
    print("\n📋 关键信息:")
    print(f"   GitHub: github.com/stigmergy-eb-edu/socienceAI")
    print(f"   Slogan: 让社会科学更科学")
    print(f"   评分：4.67/5.0")
    print("=" * 50)

if __name__ == "__main__":
    main()
