import os

from moviepy import ColorClip, CompositeVideoClip, TextClip

WIDTH, HEIGHT, DURATION, FPS = 1280, 720, 10, 24
BG_COLOR = (15, 30, 70)
FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "C:/Windows/Fonts/arial.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
]


def find_font():
    for path in FONT_C
