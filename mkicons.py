# Builds Android launcher icons from icon.png (run after "npx cap add android")
import os
from PIL import Image
res = "android/app/src/main/res"
fg = Image.open("icon.png").convert("RGBA")
green = (15, 107, 79, 255)
adaptive = {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}
legacy = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
for d, px in adaptive.items():
    os.makedirs(f"{res}/mipmap-{d}", exist_ok=True)
    fg.resize((px, px), Image.LANCZOS).save(f"{res}/mipmap-{d}/ic_launcher_foreground.png")
for d, px in legacy.items():
    big = fg.resize((int(px * 1.5), int(px * 1.5)), Image.LANCZOS)
    off = (big.width - px) // 2
    crop = big.crop((off, off, off + px, off + px))
    sq = Image.new("RGBA", (px, px), green)
    sq.alpha_composite(crop)
    sq.convert("RGB").save(f"{res}/mipmap-{d}/ic_launcher.png")
    mask = Image.new("L", (px, px), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(mask).ellipse((0, 0, px - 1, px - 1), fill=255)
    rnd = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    rnd.paste(sq, (0, 0), mask)
    rnd.save(f"{res}/mipmap-{d}/ic_launcher_round.png")
bg = f"{res}/values/ic_launcher_background.xml"
os.makedirs(os.path.dirname(bg), exist_ok=True)
open(bg, "w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#0F6B4F</color>\n</resources>\n')
print("icons done")
