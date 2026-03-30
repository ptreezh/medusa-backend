"""
SocienceAI 电影级宣传片生成脚本 v6
简化版：不添加字幕（画面已包含文字），降低分辨率避免内存问题
"""

from moviepy.editor import ImageClip, concatenate_videoclips
from moviepy.video.fx.fadein import fadein
from moviepy.video.fx.fadeout import fadeout
import os

OUTPUT_DIR = "F:/aa/stigmergy-eb-edu"
IMAGES = [
    os.path.join(OUTPUT_DIR, "generated_image_1774777766231.jpg"),
    os.path.join(OUTPUT_DIR, "generated_image_1774777788459.jpg"),
    os.path.join(OUTPUT_DIR, "generated_image_1774777811032.jpg"),
    os.path.join(OUTPUT_DIR, "generated_image_1774777832729.jpg"),
]

DURATIONS = [15, 15, 15, 15]  # 总计 60 秒

def create_scene(image_path, duration):
    """创建单个场景"""
    print(f"  处理：{os.path.basename(image_path)} ({duration}秒)")
    
    clip = ImageClip(image_path)
    # 降低分辨率到 720p
    clip = clip.resize(width=720)
    clip = clip.set_duration(duration)
    clip = fadein(clip, 1.0)
    clip = fadeout(clip, 1.0)
    
    return clip

def main():
    print("🎬 开始生成 SocienceAI 宣传片...")
    
    # 检查文件
    for img in IMAGES:
        if not os.path.exists(img):
            print(f"❌ 文件不存在：{img}")
            return
    
    print("✅ 找到所有图片\n")
    
    # 创建场景
    scenes = [create_scene(img, dur) for img, dur in zip(IMAGES, DURATIONS)]
    
    # 拼接
    print("\n🔗 拼接视频...")
    final_video = concatenate_videoclips(scenes, method="chain")
    
    # 输出
    output_path = os.path.join(OUTPUT_DIR, "socienceAI_promo_video.mp4")
    print(f"\n💾 输出：{output_path}")
    print("⏳ 渲染中...")
    
    final_video.write_videofile(
        output_path,
        fps=24,
        codec='libx264',
        preset='medium',
        audio=False  # 不添加音频，避免额外依赖
    )
    
    print(f"\n✅ 完成！")
    print(f"📹 {output_path}")
    print(f"⏱️ 时长：{final_video.duration:.1f}秒")

if __name__ == "__main__":
    main()
