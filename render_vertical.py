import os, math
from PIL import Image, ImageDraw, ImageFont
from moviepy import ColorClip, ImageClip, CompositeVideoClip

W, H, DUR = 1080, 1920, 8
os.makedirs("output", exist_ok=True)

def text_img(text, size, color="white"):
    img = Image.new("RGBA", (W, 400), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    except:
        font = ImageFont.load_default()
    d.text((W // 2, 200), text, fill=color, font=font, anchor="mm", align="center")
    return img

text_img("Have fun!", 110).save("output/t1.png")
text_img("Video vertikal\npertama gue", 64, "#ffd54f").save("output/t2.png")
bg = ColorClip(size=(W, H), color=(10, 10, 40), duration=DUR)
t1 = ImageClip("output/t1.png").with_duration(DUR).with_position(lambda t: (0, 600 + int(30 * math.sin(t * 2))))
t2 = ImageClip("output/t2.png").with_duration(DUR - 2).with_start(2).with_position((0, 1000))
CompositeVideoClip([bg, t1, t2], size=(W, H)).write_videofile("output/vertikal.mp4", fps=30, codec="libx264", audio=False)
print("jadi output/vertikal.mp4")
