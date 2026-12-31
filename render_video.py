import os
from moviepy.editor import ColorClip, TextClip, CompositeVideoClip

def main():
    out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    bg = ColorClip(size=(1280, 720), color=(0, 0, 64), duration=10)
    txt = TextClip("Have fun", fontsize=90, color="white").set_position(("center", "center")).set_duration(10)
    video = CompositeVideoClip([bg, txt], size=(1280, 720))
    video.write_videofile(os.path.join(out_dir, "have_fun.mp4"), fps=24, codec="libx264", audio=False)

if __name__ == "__main__":
    main()
