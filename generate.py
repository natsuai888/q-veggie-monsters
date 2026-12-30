#!/usr/bin/env python3
"""Original Q-style veggie monster sprites, drawn from scratch with PIL.

Every character here is an original vegetable-monster design created for
this pack (scallion, tomato, corn, pumpkin, ...). No third-party art,
characters, or reference images were copied or traced.
Run: python3 generate.py   (requires Pillow)
Outputs 512x512 transparent PNGs in sprites/, a sprite sheet and previews.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

S = 1024                 # supersample canvas, downscaled to 512
OUT = 512
INK = (43, 36, 56, 255)  # bold outline colour
W = 16                   # outline width at supersample scale
HERE = os.path.dirname(os.path.abspath(__file__))


def canvas():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def ell(d, box, fill, outline=INK, width=W):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def feet(d, cx=512, y=872, color=(90, 70, 60, 255), spread=150):
    for dx in (-spread, spread):
        ell(d, [cx + dx - 95, y - 42, cx + dx + 95, y + 42], color)


def face(d, cx=512, cy=560, eye_dx=118, eye_r=46, mouth_y=None, blush=True):
    mouth_y = mouth_y or cy + 92
    for dx in (-eye_dx, eye_dx):
        ell(d, [cx + dx - eye_r, cy - eye_r - 14, cx + dx + eye_r, cy + eye_r + 14],
            (35, 30, 45, 255), outline=None, width=1)
        ell(d, [cx + dx - 16, cy - 38, cx + dx + 18, cy - 4],
            (255, 255, 255, 255), outline=None, width=1)
    d.arc([cx - 52, mouth_y - 58, cx + 52, mouth_y + 46], 15, 165,
          fill=INK, width=15)
    if blush:
        for dx in (-eye_dx - 92, eye_dx + 92):
            ell(d, [cx + dx - 52, cy + 52, cx + dx + 52, cy + 112],
                (255, 150, 160, 170), outline=None, width=1)


def leaf(d, cx, cy, length, angle_deg, color, width_px=86):
    """A pointed leaf drawn as a rotated teardrop polygon."""
    pts = []
    for t in range(0, 101, 5):
        u = t / 100
        x = (u - 0.5) * length
        y = math.sin(u * math.pi) * width_px / 2
        pts.append((x, -y))
    for t in range(100, -1, -5):
        u = t / 100
        x = (u - 0.5) * length
        y = math.sin(u * math.pi) * width_px / 2
        pts.append((x, y))
    a = math.radians(angle_deg)
    rot = [(cx + x * math.cos(a) - y * math.sin(a),
            cy + x * math.sin(a) + y * math.cos(a)) for x, y in pts]
    d.polygon(rot, fill=color, outline=INK, width=W)


def save(img, name):
    img.resize((OUT, OUT), Image.LANCZOS).save(
        os.path.join(HERE, "sprites", name + ".png"))


# ---------------------------------------------------------------- monsters
def scallion():
    img, d = canvas(); feet(d, color=(70, 140, 80, 255))
    for ang, ln in ((-115, 430), (-90, 500), (-65, 430)):
        leaf(d, 512 + math.cos(math.radians(ang)) * 150,
             330 + math.sin(math.radians(ang)) * 150, ln, ang, (84, 196, 110, 255))
    ell(d, [252, 330, 772, 900], (240, 252, 235, 255))
    ell(d, [300, 400, 440, 560], (255, 255, 255, 200), outline=None, width=1)
    face(d, cy=600)
    save(img, "01-scallion")


def tomato():
    img, d = canvas(); feet(d, color=(160, 60, 50, 255))
    ell(d, [212, 300, 812, 900], (238, 80, 70, 255))
    ell(d, [300, 380, 470, 540], (255, 140, 125, 200), outline=None, width=1)
    for ang in (-160, -115, -90, -65, -20):
        leaf(d, 512 + math.cos(math.radians(ang)) * 120,
             330 + math.sin(math.radians(ang)) * 60, 300, ang, (70, 175, 90, 255), 110)
    d.rounded_rectangle([492, 180, 532, 320], 18, fill=(60, 150, 75, 255),
                        outline=INK, width=W)
    face(d, cy=590)
    save(img, "02-tomato")


def corn():
    img, d = canvas(); feet(d, color=(90, 150, 70, 255))
    leaf(d, 300, 640, 620, -55, (96, 190, 95, 255), 190)
    leaf(d, 724, 640, 620, -125, (76, 170, 85, 255), 190)
    ell(d, [322, 170, 702, 900], (250, 205, 70, 255))
    for row in range(7):
        for col in range(4):
            x, y = 405 + col * 72, 270 + row * 88
            if (x - 512) ** 2 / 190 ** 2 + (y - 535) ** 2 / 365 ** 2 < 0.92:
                ell(d, [x - 27, y - 34, x + 27, y + 34],
                    (255, 225, 110, 255), outline=(225, 165, 45, 255), width=7)
    face(d, cy=540, eye_dx=95)
    save(img, "03-corn")


def pumpkin():
    img, d = canvas(); feet(d, color=(150, 85, 40, 255))
    ell(d, [182, 330, 842, 900], (245, 140, 45, 255))
    for dx, wd in ((-190, 300), (0, 330), (190, 300)):
        d.arc([512 + dx - wd // 2, 345, 512 + dx + wd // 2, 885],
              90, 270, fill=(215, 105, 30, 255), width=13)
        d.arc([512 + dx - wd // 2, 345, 512 + dx + wd // 2, 885],
              270, 90, fill=(215, 105, 30, 255), width=13)
    d.rounded_rectangle([478, 215, 548, 365], 22, fill=(90, 160, 80, 255),
                        outline=INK, width=W)
    leaf(d, 640, 300, 260, -35, (96, 190, 95, 255), 100)
    face(d, cy=600, eye_dx=130)
    save(img, "04-pumpkin")


def mushroom():
    img, d = canvas(); feet(d, color=(150, 110, 80, 255))
    ell(d, [332, 470, 692, 900], (252, 238, 215, 255))
    d.pieslice([172, 180, 852, 720], 180, 360, fill=(228, 70, 80, 255),
               outline=INK, width=W)
    d.line([172, 450, 852, 450], fill=INK, width=W)
    for x, y, r in ((360, 330, 52), (560, 270, 66), (700, 360, 44), (470, 390, 34)):
        ell(d, [x - r, y - r, x + r, y + r], (255, 245, 235, 255), outline=None, width=1)
    face(d, cy=640, eye_dx=100)
    save(img, "05-mushroom")


def carrot():
    img, d = canvas(); feet(d, y=900, color=(170, 95, 45, 255), spread=110)
    for ang in (-120, -90, -60):
        leaf(d, 512 + math.cos(math.radians(ang)) * 130,
             300 + math.sin(math.radians(ang)) * 130, 420, ang, (84, 196, 110, 255))
    d.polygon([(292, 330), (732, 330), (512, 930)], fill=(248, 130, 50, 255),
              outline=INK, width=W)
    ell(d, [292, 262, 732, 400], (248, 130, 50, 255))
    for y, half in ((520, 150), (640, 105), (750, 62)):
        d.line([512 - half, y, 512 + half, y - 22], fill=(215, 100, 35, 255), width=14)
    face(d, cy=470, eye_dx=105)
    save(img, "06-carrot")


def chili():
    img, d = canvas(); feet(d, color=(160, 55, 45, 255))
    body = Image.new("RGBA", (S, S), (0, 0, 0, 0)); bd = ImageDraw.Draw(body)
    ell(bd, [332, 240, 692, 940], (226, 55, 55, 255))
    bd.polygon([(400, 880), (624, 880), (512, 1010)], fill=(226, 55, 55, 255),
               outline=INK, width=W)
    ell(bd, [395, 330, 500, 620], (255, 120, 105, 190), outline=None, width=1)
    img.alpha_composite(body.rotate(-18, center=(512, 600), resample=Image.BICUBIC))
    d = ImageDraw.Draw(img)
    leaf(d, 640, 240, 320, -30, (70, 175, 90, 255), 130)
    d.rounded_rectangle([560, 190, 615, 330], 20, fill=(60, 150, 75, 255),
                        outline=INK, width=W)
    face(d, cx=470, cy=540, eye_dx=95)
    save(img, "07-chili")


def garlic():
    img, d = canvas(); feet(d, color=(170, 150, 130, 255))
    d.polygon([(512, 150), (760, 520), (700, 880), (324, 880), (264, 520)],
              fill=(250, 244, 232, 255), outline=INK, width=W)
    ell(d, [264, 470, 760, 900], (250, 244, 232, 255))
    for dx in (-150, -70, 70, 150):
        d.arc([512 + dx - 90, 380, 512 + dx + 90, 880], 270, 90,
              fill=(215, 195, 170, 255), width=11)
    d.rounded_rectangle([492, 110, 532, 230], 16, fill=(190, 170, 140, 255),
                        outline=INK, width=W)
    face(d, cy=610)
    save(img, "08-garlic")


def winter_melon():
    img, d = canvas(); feet(d, color=(60, 130, 125, 255))
    ell(d, [232, 290, 792, 900], (120, 205, 190, 255))
    for dx in (-170, 0, 170):
        d.arc([512 + dx - 130, 320, 512 + dx + 130, 880], 90, 270,
              fill=(85, 175, 165, 255), width=13)
        d.arc([512 + dx - 130, 320, 512 + dx + 130, 880], 270, 90,
              fill=(85, 175, 165, 255), width=13)
    for ang in (-90, -45, -135, 0, 180):
        x2 = 512 + math.cos(math.radians(ang)) * 95
        y2 = 225 + math.sin(math.radians(ang)) * 95
        d.line([512, 225, x2, y2], fill=(170, 230, 250, 255), width=20)
    ell(d, [482, 195, 542, 255], (220, 245, 255, 255))
    face(d, cy=590, eye_dx=125)
    save(img, "09-winter-melon")


def eggplant():
    img, d = canvas(); feet(d, color=(95, 65, 140, 255))
    ell(d, [302, 300, 722, 910], (140, 90, 200, 255))
    ell(d, [370, 420, 480, 700], (180, 140, 230, 190), outline=None, width=1)
    for ang in (-160, -115, -90, -65, -20):
        leaf(d, 512 + math.cos(math.radians(ang)) * 105,
             350 + math.sin(math.radians(ang)) * 55, 280, ang, (80, 180, 95, 255), 105)
    d.rounded_rectangle([490, 185, 534, 330], 18, fill=(65, 155, 80, 255),
                        outline=INK, width=W)
    face(d, cy=600, eye_dx=105)
    save(img, "10-eggplant")


def potato():
    img, d = canvas(); feet(d, color=(130, 95, 60, 255))
    ell(d, [242, 320, 782, 900], (205, 160, 105, 255))
    for x, y, r in ((360, 470, 26), (660, 430, 20), (620, 760, 28), (350, 730, 18)):
        ell(d, [x - r, y - r // 2, x + r, y + r // 2],
            (175, 130, 80, 255), outline=None, width=1)
    leaf(d, 512, 285, 240, -90, (96, 190, 95, 255), 95)
    # little wooden shield, original prop
    d.polygon([(700, 560), (880, 600), (855, 800), (790, 895), (725, 800)],
              fill=(170, 120, 70, 255), outline=INK, width=W)
    d.line([790, 585, 790, 870], fill=(135, 90, 50, 255), width=13)
    ell(d, [755, 680, 825, 750], (210, 170, 110, 255))
    face(d, cx=470, cy=580, eye_dx=115)
    save(img, "11-potato")


def broccoli():
    img, d = canvas(); feet(d, color=(90, 150, 80, 255))
    d.polygon([(420, 560), (604, 560), (650, 900), (374, 900)],
              fill=(190, 225, 160, 255), outline=INK, width=W)
    for x, y, r in ((512, 300, 185), (330, 400, 150), (694, 400, 150),
                    (400, 250, 130), (624, 250, 130)):
        ell(d, [x - r, y - r, x + r, y + r], (80, 180, 95, 255))
    for x, y, r in ((450, 270, 26), (600, 330, 22), (350, 420, 20), (680, 430, 24)):
        ell(d, [x - r, y - r, x + r, y + r], (120, 210, 130, 255), outline=None, width=1)
    face(d, cy=700, eye_dx=68, eye_r=38)
    save(img, "12-broccoli")


MONSTERS = [
    ("01-scallion", "葱团团"), ("02-tomato", "番茄仔"), ("03-corn", "玉米炮"),
    ("04-pumpkin", "南瓜灯"), ("05-mushroom", "蘑菇伞"), ("06-carrot", "胡萝卜"),
    ("07-chili", "辣椒侠"), ("08-garlic", "蒜头王"), ("09-winter-melon", "冰瓜兽"),
    ("10-eggplant", "茄子巫"), ("11-potato", "土豆盾"), ("12-broccoli", "西兰花"),
]


def sheets():
    imgs = [Image.open(os.path.join(HERE, "sprites", n + ".png")) for n, _ in MONSTERS]
    sheet = Image.new("RGBA", (OUT * 4, OUT * 3), (0, 0, 0, 0))
    for i, im in enumerate(imgs):
        sheet.alpha_composite(im, ((i % 4) * OUT, (i // 4) * OUT))
    sheet.save(os.path.join(HERE, "sprites", "sprite-sheet-4x3.png"))

    font_path = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    font = ImageFont.truetype(font_path, 44) if os.path.exists(font_path) else None
    for bg, name in (((28, 28, 38, 255), "preview-dark.png"),
                     ((245, 245, 248, 255), "preview-light.png")):
        cell, label_h = 420, 76
        prev = Image.new("RGBA", (cell * 4, (cell + label_h) * 3), bg)
        d = ImageDraw.Draw(prev)
        ink = (240, 240, 245, 255) if bg[0] < 100 else (40, 40, 50, 255)
        for i, (im, (_, zh)) in enumerate(zip(imgs, MONSTERS)):
            x, y = (i % 4) * cell, (i // 4) * (cell + label_h)
            prev.alpha_composite(im.resize((cell, cell), Image.LANCZOS), (x, y))
            if font:
                tw = d.textlength(zh, font=font)
                d.text((x + (cell - tw) / 2, y + cell + 10), zh, font=font, fill=ink)
        prev.save(os.path.join(HERE, "preview", name))


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "sprites"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "preview"), exist_ok=True)
    for fn in (scallion, tomato, corn, pumpkin, mushroom, carrot, chili,
               garlic, winter_melon, eggplant, potato, broccoli):
        fn()
    sheets()
    print("done:", len(MONSTERS), "sprites + sheet + previews")
