# Happy New Year 2027 share images
# Author: areejoukal
# Areej Oukal | Full Stack Developer
# Generates the Open Graph preview, an Instagram post, and an Instagram story.

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
BURGUNDY = (110, 31, 58)
DARK = (18, 18, 20)
WHITE = (255, 255, 255)
PINK = (243, 217, 226)
SOFT = (250, 244, 246)

AR_BOLD = "/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf"
AR_SEMI = "/usr/share/fonts/truetype/noto/NotoSansArabic-SemiBold.ttf"
AR_REG = "/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf"
EN_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
EN_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def center(draw, xy, text, fnt, fill, rtl=False, stroke=0, stroke_fill=None):
    kwargs = {}
    if rtl:
        kwargs = {"direction": "rtl", "language": "ar"}
    draw.text(
        xy,
        text,
        font=fnt,
        fill=fill,
        anchor="mm",
        stroke_width=stroke,
        stroke_fill=stroke_fill,
        **kwargs,
    )


def stars(draw, width, height, count, seed=2027):
    rng = random.Random(seed)
    for _ in range(count):
        x = rng.uniform(30, width - 30)
        y = rng.uniform(30, height - 30)
        r = rng.uniform(2, 6)
        color = PINK if rng.random() > 0.35 else WHITE
        draw.line([(x - r * 2, y), (x + r * 2, y)], fill=color, width=2)
        draw.line([(x, y - r * 2), (x, y + r * 2)], fill=color, width=2)
        draw.ellipse([x - r / 2, y - r / 2, x + r / 2, y + r / 2], fill=color)


def backdrop(width, height):
    img = Image.new("RGB", (width, height), BURGUNDY)
    draw = ImageDraw.Draw(img)
    # Flat decorative arches and circles, no gradients.
    draw.ellipse(
        [-width * 0.35, -height * 0.45, width * 0.45, height * 0.35],
        outline=PINK,
        width=max(3, width // 240),
    )
    draw.ellipse(
        [width * 0.62, height * 0.62, width * 1.35, height * 1.35],
        outline=PINK,
        width=max(3, width // 240),
    )
    draw.arc(
        [width * 0.08, height * 0.06, width * 0.92, height * 0.62],
        start=180,
        end=360,
        fill=WHITE,
        width=max(3, width // 200),
    )
    stars(draw, width, height, 46)
    # Dark footer band.
    band = int(height * 0.16)
    draw.rectangle([0, height - band, width, height], fill=DARK)
    return img, draw, band


def year(draw, cx, cy, size):
    fnt = font(EN_BOLD, size)
    # Offset pink copy behind the white numerals for a flat printed feel.
    center(draw, (cx + size * 0.035, cy + size * 0.035), "2027", fnt, PINK)
    center(draw, (cx, cy), "2027", fnt, WHITE, stroke=max(2, size // 90), stroke_fill=WHITE)


def footer(draw, width, height, band, name_size, latin_size):
    cy = height - band / 2
    center(draw, (width / 2, cy - band * 0.18), "أريج عوكل", font(AR_BOLD, name_size), WHITE, rtl=True)
    center(
        draw,
        (width / 2, cy + band * 0.24),
        "Areej Oukal  |  Full Stack Developer",
        font(EN_REG, latin_size),
        PINK,
    )


def og_image():
    width, height = 1200, 630
    img, draw, band = backdrop(width, height)
    center(draw, (width / 2, 92), "تهنئة رأس السنة", font(AR_SEMI, 44), PINK, rtl=True)
    year(draw, width / 2, 252, 210)
    center(draw, (width / 2, 402), "سنة جديدة على الباب", font(AR_BOLD, 58), WHITE, rtl=True)
    center(draw, (width / 2, 466), "كل عام وانتم واهلكم بخير", font(AR_REG, 38), SOFT, rtl=True)
    footer(draw, width, height, band, 42, 30)
    img.save(ROOT / "og-image.png", optimize=True)


def instagram_post():
    width = height = 1080
    img, draw, band = backdrop(width, height)
    center(draw, (width / 2, 128), "تهنئة رأس السنة", font(AR_SEMI, 52), PINK, rtl=True)
    year(draw, width / 2, 372, 300)
    center(draw, (width / 2, 592), "سنة جديدة على الباب", font(AR_BOLD, 76), WHITE, rtl=True)
    center(draw, (width / 2, 684), "كل عام وانتم واهلكم بخير", font(AR_REG, 48), SOFT, rtl=True)
    center(draw, (width / 2, 772), "الرابط في البايو", font(AR_SEMI, 42), PINK, rtl=True)
    center(
        draw,
        (width / 2, 830),
        "areejoukal.github.io/happy-new-year-2027",
        font(EN_REG, 31),
        WHITE,
    )
    footer(draw, width, height, band, 52, 34)
    img.save(ROOT / "instagram-post-2027.png", optimize=True)


def instagram_story():
    width, height = 1080, 1920
    img, draw, band = backdrop(width, height)
    center(draw, (width / 2, 330), "تهنئة رأس السنة", font(AR_SEMI, 58), PINK, rtl=True)
    year(draw, width / 2, 640, 320)
    center(draw, (width / 2, 920), "سنة جديدة على الباب", font(AR_BOLD, 84), WHITE, rtl=True)
    center(draw, (width / 2, 1032), "كل عام وانتم واهلكم بخير", font(AR_REG, 54), SOFT, rtl=True)
    center(
        draw,
        (width / 2, 1190),
        "قبل ما تخلص 2026، حبيت اقول شكرا",
        font(AR_REG, 46),
        SOFT,
        rtl=True,
    )
    center(
        draw,
        (width / 2, 1264),
        "لكل شخص تابع شغلي وشجعني",
        font(AR_REG, 46),
        SOFT,
        rtl=True,
    )
    center(draw, (width / 2, 1430), "الرابط في البايو", font(AR_SEMI, 50), PINK, rtl=True)
    center(
        draw,
        (width / 2, 1504),
        "areejoukal.github.io/happy-new-year-2027",
        font(EN_REG, 34),
        WHITE,
    )
    footer(draw, width, height, band, 58, 38)
    img.save(ROOT / "instagram-story-2027.png", optimize=True)


if __name__ == "__main__":
    og_image()
    instagram_post()
    instagram_story()
    print("Created og-image.png, instagram-post-2027.png, instagram-story-2027.png")
