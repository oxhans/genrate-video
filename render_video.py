import os
from PIL import Image, ImageDraw, ImageFont
from moviepy import ColorClip, ImageClip, CompositeVideoClip

def main():
    os.makedirs("output", exist_ok=True)
    img = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    font_paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    font = ImageFont.load_default()
    for path in font_paths:
        if os.path.exists(path):
            font = ImageFont.truetype(path, 90)
            break
    draw.text((640, 360), "Have fun", fill="white", font=font, anchor="mm")
    img.save("output/text.png")
    bg = ColorClip(size=(1280, 720), color=(0, 0, 64), duration=10)
    txt = ImageClip("output/text.png").with_duration(10)
    video = CompositeVideoClip([bg, txt], size=(1280, 720))
    video.write_videofile("output/have_fun.mp4", fps=24, codec="libx264", audio=False)
    print("Video jadi: output/have_fun.mp4")

if __name__ == "__main__":
    main()
