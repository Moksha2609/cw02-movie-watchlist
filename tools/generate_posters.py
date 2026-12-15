"""Generate the app's original, stylized poster illustrations with Pillow."""
from pathlib import Path
from random import Random
from math import cos, sin, pi
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 640, 900


def font(size):
    for path in ("C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)


def base(top, bottom):
    im = Image.new("RGB", (W, H))
    draw = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        draw.line((0, y, W, y), fill=tuple(int(a * (1-t) + b*t) for a, b in zip(top, bottom)))
    return im, draw


def stars(draw, seed, color):
    r = Random(seed)
    for _ in range(170):
        x, y = r.randrange(W), r.randrange(80, 690)
        radius = r.choice([1, 1, 1, 2])
        draw.ellipse((x-radius, y-radius, x+radius, y+radius), fill=color)


def finish(im, draw, name, title, accent, number):
    draw.rectangle((0, 730, W, H), fill=(12, 20, 32))
    draw.line((42, 752, 598, 752), fill=accent, width=3)
    size = 58
    while draw.textbbox((0, 0), title, font=font(size))[2] > 550:
        size -= 2
    draw.text((42, 768), title, font=font(size), fill=(245, 242, 231))
    draw.text((44, 853), f"FRAME / STUDY     {number:02}", font=font(17), fill=accent)
    im.save(OUT / f"{name}.png", optimize=True)


def inception():
    im, d = base((22, 42, 68), (190, 79, 62))
    stars(d, 1, (163, 186, 199))
    r = Random(12)
    for side in (0, 1):
        for i in range(9):
            x = i*37 if side == 0 else W-i*37
            height = r.randint(105, 350)
            y = 375-height
            d.rectangle((x-23, y, x+23, 390), fill=(36, 53, 72), outline=(91, 115, 133), width=2)
            for wy in range(y+14, 370, 19):
                d.line((x-14, wy, x+12, wy), fill=(190, 143, 106), width=2)
    d.polygon([(0, 390), (640, 390), (430, 730), (210, 730)], fill=(42, 60, 78))
    for x in range(-300, 950, 60):
        d.line((320, 390, x, 730), fill=(92, 113, 129), width=2)
    for y in (420, 450, 490, 545, 615, 700):
        d.line((0, y, 640, y), fill=(92, 113, 129), width=2)
    finish(im, d, "inception", "INCEPTION", (238, 157, 99), 1)


def matrix():
    im, d = base((7, 22, 19), (17, 66, 46))
    r = Random(2)
    for x in range(8, 640, 19):
        start = r.randint(0, 160)
        for y in range(start, 730, 22):
            c = r.choice([(37, 117, 73), (49, 163, 95), (91, 204, 128)])
            d.text((x, y), r.choice("01:|"), font=font(17), fill=c)
    d.polygon([(120, 730), (270, 330), (370, 330), (520, 730)], fill=(8, 30, 25))
    for x in range(140, 510, 35):
        d.line((320, 330, x, 730), fill=(39, 119, 76), width=2)
    for y in (380, 420, 470, 535, 615, 710):
        d.line((120, y, 520, y), fill=(39, 119, 76), width=2)
    finish(im, d, "matrix", "THE MATRIX", (101, 222, 143), 2)


def interstellar():
    im, d = base((8, 15, 38), (53, 65, 104))
    stars(d, 3, (205, 215, 236))
    for i in range(34, 0, -1):
        a = i*8
        d.ellipse((320-a, 385-a*.34, 320+a, 385+a*.34),
                  outline=(int(120+3*i), int(84+3*i), int(68+2*i)), width=4)
    d.ellipse((218, 283, 422, 487), fill=(13, 17, 35), outline=(244, 192, 132), width=7)
    d.arc((195, 259, 445, 511), 195, 345, fill=(255, 225, 180), width=12)
    finish(im, d, "interstellar", "INTERSTELLAR", (242, 190, 130), 3)


def arrival():
    im, d = base((44, 65, 80), (181, 174, 155))
    d.ellipse((70, 190, 570, 425), fill=(36, 47, 58), outline=(105, 122, 131), width=4)
    d.ellipse((105, 220, 535, 375), fill=(49, 61, 70))
    for y in range(460, 730, 8):
        d.line((0, y, 640, y), fill=(int(92+y*.09), int(105+y*.07), int(110+y*.05)), width=4)
    d.polygon([(0, 690), (135, 625), (260, 682), (415, 620), (640, 680), (640, 730), (0, 730)], fill=(65, 77, 79))
    finish(im, d, "arrival", "ARRIVAL", (201, 181, 142), 4)


def spirited():
    im, d = base((48, 102, 129), (235, 169, 111))
    d.ellipse((420, 115, 526, 221), fill=(255, 213, 151))
    d.polygon([(0, 480), (120, 330), (230, 452), (390, 300), (640, 470), (640, 730), (0, 730)], fill=(68, 112, 111))
    d.rectangle((135, 450, 505, 675), fill=(155, 66, 53))
    for y in (440, 510, 580):
        d.polygon([(105, y+18), (155, y-30), (485, y-30), (535, y+18)], fill=(54, 74, 76))
        for x in range(160, 485, 42):
            d.rectangle((x, y+24, x+23, y+52), fill=(255, 193, 104))
    d.rectangle((0, 675, 640, 730), fill=(49, 91, 100))
    finish(im, d, "spirited_away", "SPIRITED AWAY", (255, 193, 104), 5)


def launcher_icons():
    """Render a film-frame launcher icon at Android's density sizes."""
    root = Path(__file__).resolve().parents[1] / "android/app/src/main/res"
    im = Image.new("RGBA", (512, 512), (16, 24, 39, 255))
    d = ImageDraw.Draw(im)
    mint = (119, 217, 194, 255)
    d.rounded_rectangle((96, 112, 416, 400), radius=30, outline=mint, width=18)
    for y in (150, 216, 282, 348):
        d.rounded_rectangle((112, y, 139, y+25), radius=5, fill=mint)
        d.rounded_rectangle((373, y, 400, y+25), radius=5, fill=mint)
    d.polygon([(211, 183), (211, 329), (325, 256)], fill=mint)
    for density, size in (("mdpi", 48), ("hdpi", 72), ("xhdpi", 96),
                          ("xxhdpi", 144), ("xxxhdpi", 192)):
        target = root / f"mipmap-{density}" / "ic_launcher.png"
        im.resize((size, size), Image.Resampling.LANCZOS).save(target)


if __name__ == "__main__":
    for make in (inception, matrix, interstellar, arrival, spirited):
        make()
    launcher_icons()
