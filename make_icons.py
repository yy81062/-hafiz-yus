from PIL import Image, ImageDraw
import os, shutil
RES = "android/app/src/main/res"
SIZES = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
BG = (15, 58, 64, 255)
FG = (79, 179, 191, 255)

def draw(sz, round_=False):
    k = 4
    big = sz * k
    im = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if round_:
        d.ellipse([0, 0, big - 1, big - 1], fill=BG)
    else:
        d.rounded_rectangle([0, 0, big - 1, big - 1], radius=big // 5, fill=BG)
    c = big * 0.5
    R = big * 0.30
    d.ellipse([c - R, c - R, c + R, c + R], fill=FG)
    o = big * 0.12
    d.ellipse([c - R + o, c - R - big * 0.02, c + R + o, c + R - big * 0.02], fill=BG)
    s = big * 0.045
    x, y = big * 0.66, big * 0.40
    d.ellipse([x - s, y - s, x + s, y + s], fill=FG)
    return im.resize((sz, sz), Image.LANCZOS)

adaptive = os.path.join(RES, "mipmap-anydpi-v26")
if os.path.isdir(adaptive):
    shutil.rmtree(adaptive)
for name, sz in SIZES.items():
    d = os.path.join(RES, "mipmap-" + name)
    os.makedirs(d, exist_ok=True)
    draw(sz).save(os.path.join(d, "ic_launcher.png"))
    draw(sz, True).save(os.path.join(d, "ic_launcher_round.png"))
    draw(sz).save(os.path.join(d, "ic_launcher_foreground.png"))
print("simgeler hazir")
