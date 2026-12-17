#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Draws one square comedy picture: a big innocent cat sitting on a
keyboard, one paw still planted on the keys, while the glowing
monitor behind it shows the gibberish it just typed.
"""

import math
import random

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
random.seed(7)

img = Image.new("RGB", (W, H), (18, 20, 44))
d = ImageDraw.Draw(img, "RGBA")


def font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def rr(box, radius, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def ell(box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- room
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(16 + 26 * t), int(18 + 18 * t), int(46 + 30 * t)))
# soft wall stars / dust in the dark room
for _ in range(70):
    x, y = random.randrange(W), random.randrange(520)
    r = random.choice([2, 2, 3])
    ell([x - r, y - r, x + r, y + r], (255, 240, 190, random.randrange(40, 130)))
# warm desk surface
d.polygon([(0, 610), (W, 560), (W, H), (0, H)], fill=(74, 44, 62))
d.polygon([(0, 610), (W, 560), (W, 620), (0, 675)], fill=(112, 64, 78))

# ---------------------------------------------------------------- monitor
# halo glow behind the screen
for i in range(9, 0, -1):
    pad = i * 16
    rr([110 - pad, 46 - pad, 914 + pad, 448 + pad], 60, (90, 210, 255, 16))
rr([104, 40, 920, 452], 34, (24, 28, 48), outline=(130, 220, 255), width=6)
rr([132, 68, 892, 424], 20, (225, 248, 255))
# window header
d.rounded_rectangle([132, 68, 892, 126], radius=20, fill=(52, 92, 180))
d.rectangle([132, 104, 892, 126], fill=(52, 92, 180))
for i, c in enumerate([(255, 95, 95), (255, 205, 80), (105, 230, 140)]):
    ell([158 + i * 44, 84, 188 + i * 44, 114], c)
d.text((310, 82), "team-chat", font=font(34), fill=(255, 255, 255))
# chat bubbles full of gibberish
bubbles = [
    ("asdfjkl; qwerty zxcvbn", 168, 150, (255, 255, 255), (30, 44, 80)),
    ("pppppppppppppppppppp", 300, 214, (170, 235, 255), (20, 60, 110)),
    ("zxcvbnm,,,, 1234567890", 168, 278, (255, 255, 255), (30, 44, 80)),
    ("qqqqwwww eeee rrrr tttt", 330, 342, (255, 226, 150), (110, 60, 10)),
]
for text, x, y, bg, fg in bubbles:
    wpx = 30 + len(text) * 21
    rr([x, y, x + wpx, y + 52], 24, bg, outline=(150, 190, 220), width=3)
    d.polygon([(x + 34, y + 50), (x + 58, y + 50), (x + 36, y + 72)], fill=bg)
    d.text((x + 22, y + 10), text, font=font(32), fill=fg)
# blinking cursor and an alarmed red send button
d.rectangle([806, 356, 818, 398], fill=(230, 40, 70))
ell([826, 338, 884, 396], (240, 60, 80), outline=(255, 255, 255), width=4)
d.polygon([(845, 352), (845, 382), (870, 367)], fill=(255, 255, 255))
# monitor stand peeking out
d.polygon([(468, 452), (556, 452), (586, 520), (438, 520)], fill=(24, 28, 48))

# ---------------------------------------------------------------- keyboard
# wide keyboard in the foreground, slight perspective
d.polygon([(48, 748), (976, 748), (1006, 1006), (18, 1006)],
          fill=(38, 42, 78), outline=(140, 160, 255))
key_cols = [(245, 245, 255), (210, 230, 255), (255, 236, 190), (255, 214, 230)]
rows = [(768, 46, 78), (824, 50, 84), (884, 54, 90), (948, 56, 96)]
for ri, (y, kh, kw) in enumerate(rows):
    x = 78 - ri * 8
    while x + kw < 960:
        col = key_cols[(int(x) // 90 + ri) % len(key_cols)]
        rr([x, y, x + kw - 10, y + kh], 12, col, outline=(90, 100, 160), width=3)
        x += kw
# spacebar
rr([330, 948, 700, 1004], 14, (245, 245, 255), outline=(90, 100, 160), width=3)

# ---------------------------------------------------------------- cat tail
for i in range(26):
    t = i / 25
    x = 210 - 120 * math.sin(t * 2.4)
    y = 880 - 190 * t
    r = 46 - 14 * t
    ell([x - r, y - r, x + r, y + r], (240, 138, 44))
    if i % 6 == 3:
        ell([x - r, y - 12, x + r, y + 12], (190, 92, 28))

# ---------------------------------------------------------------- cat body
# big sitting body planted right on the keyboard
ell([252, 560, 772, 952], (248, 150, 52), outline=(150, 78, 24), width=7)
ell([372, 660, 652, 940], (255, 226, 178))  # cream belly
for sx in (330, 420, 560, 650):  # tabby stripes on the body
    d.arc([sx, 600, sx + 90, 760], start=300, end=70, fill=(190, 92, 28), width=13)
# haunches / feet at the base
ell([218, 838, 430, 962], (248, 150, 52), outline=(150, 78, 24), width=6)
ell([594, 838, 806, 962], (248, 150, 52), outline=(150, 78, 24), width=6)
for fx in (300, 348, 668, 716):
    d.line([(fx, 920), (fx, 952)], fill=(150, 78, 24), width=7)

# ---------------------------------------------------------------- ears (slightly back, guilty)
d.polygon([(286, 470), (238, 300), (452, 372)], fill=(248, 150, 52),
          outline=(150, 78, 24))
d.polygon([(738, 470), (786, 300), (572, 372)], fill=(248, 150, 52),
          outline=(150, 78, 24))
d.polygon([(300, 438), (276, 348), (408, 392)], fill=(255, 170, 185))
d.polygon([(724, 438), (748, 348), (616, 392)], fill=(255, 170, 185))

# ---------------------------------------------------------------- huge head
ell([222, 330, 802, 760], (252, 162, 62), outline=(150, 78, 24), width=8)
# cream muzzle patch
ell([372, 566, 652, 742], (255, 232, 196))
# forehead tabby stripes
for sx, tilt in [(420, -18), (492, 0), (564, 18)]:
    d.line([(sx, 352), (sx + tilt, 428)], fill=(190, 92, 28), width=17)
for sx in (252, 726):  # cheek stripes
    d.line([(sx, 560), (sx + (44 if sx < 512 else -44), 584)],
           fill=(190, 92, 28), width=13)
    d.line([(sx, 616), (sx + (40 if sx < 512 else -40), 632)],
           fill=(190, 92, 28), width=13)
# blush
ell([300, 600, 392, 656], (255, 140, 150, 150))
ell([632, 600, 724, 656], (255, 140, 150, 150))

# raised innocent brows
d.arc([330, 438, 472, 530], start=195, end=345, fill=(120, 58, 18), width=15)
d.arc([552, 438, 694, 530], start=195, end=345, fill=(120, 58, 18), width=15)

# huge eyes staring straight at the viewer
for cx in (402, 622):
    ell([cx - 78, 478, cx + 78, 642], (255, 255, 255),
        outline=(120, 58, 18), width=7)
    ell([cx - 56, 496, cx + 56, 628], (64, 190, 120))
    ell([cx - 30, 512, cx + 30, 616], (18, 22, 34))
    ell([cx - 34, 512, cx + 2, 548], (255, 255, 255))
    ell([cx + 12, 578, cx + 34, 600], (255, 255, 255))

# tiny nose and a small denying "o" mouth
d.polygon([(478, 626), (546, 626), (512, 662)], fill=(240, 100, 130),
          outline=(160, 50, 80))
ell([486, 676, 538, 724], (120, 40, 50), outline=(90, 30, 40), width=5)
ell([500, 700, 526, 720], (255, 140, 160))
d.arc([430, 640, 512, 706], start=20, end=130, fill=(120, 58, 18), width=8)
d.arc([512, 640, 594, 706], start=50, end=160, fill=(120, 58, 18), width=8)

# whiskers
for side in (-1, 1):
    bx = 512 + side * 92
    for dy, lift in [(-16, -26), (8, 0), (32, 26)]:
        d.line([(bx, 648 + dy), (bx + side * 190, 648 + dy + lift)],
               fill=(255, 250, 240), width=7)

# ---------------------------------------------------------------- paws
# left paw raised in a tiny shrug, toe beans showing
d.line([(320, 740), (196, 664)], fill=(248, 150, 52), width=92)
ell([128, 578, 268, 718], (252, 162, 62), outline=(150, 78, 24), width=7)
ell([168, 636, 228, 692], (255, 150, 170))  # main pad
for tx, ty in [(150, 606), (192, 592), (234, 606)]:
    ell([tx - 19, ty - 19, tx + 19, ty + 19], (255, 150, 170))

# right arm reaching down, paw planted squarely on the keys
d.line([(700, 730), (806, 856)], fill=(248, 150, 52), width=96)
# keys squashed and tilted under that paw
for kx, ky, ang in [(724, 884, -14), (812, 884, 10), (768, 936, -8)]:
    key = Image.new("RGBA", (110, 70), (0, 0, 0, 0))
    kd = ImageDraw.Draw(key)
    kd.rounded_rectangle([4, 14, 106, 66], radius=12, fill=(255, 214, 90),
                         outline=(150, 90, 20), width=4)
    img.paste(key.rotate(ang, expand=True, resample=Image.BICUBIC),
              (kx - 55, ky - 35), key.rotate(ang, expand=True, resample=Image.BICUBIC))
d = ImageDraw.Draw(img, "RGBA")
ell([724, 812, 892, 948], (252, 162, 62), outline=(150, 78, 24), width=7)
for tx in (768, 808, 848):  # toe separations pressed into the keys
    d.line([(tx, 896), (tx, 940)], fill=(150, 78, 24), width=8)
ell([760, 838, 856, 892], (255, 226, 178))

# a few loose keycaps flying off for the comedy beat
for kx, ky, ang, col in [(150, 470, 24, (255, 214, 230)),
                         (856, 500, -20, (210, 230, 255)),
                         (896, 640, 32, (255, 236, 190))]:
    key = Image.new("RGBA", (84, 62), (0, 0, 0, 0))
    kd = ImageDraw.Draw(key)
    kd.rounded_rectangle([4, 6, 80, 56], radius=11, fill=col,
                         outline=(90, 100, 160), width=4)
    rot = key.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(rot, (kx, ky), rot)

# nervous sweat drops and shrug motion arcs sell the denial
d = ImageDraw.Draw(img, "RGBA")
for sx, sy, s in [(196, 356, 30), (828, 356, 30), (768, 292, 22)]:
    d.polygon([(sx, sy - s), (sx - s * 0.62, sy + s * 0.7),
               (sx + s * 0.62, sy + s * 0.7)], fill=(140, 225, 255))
    ell([sx - s * 0.62, sy + s * 0.25, sx + s * 0.62, sy + s * 1.25],
        (140, 225, 255))
for r in (104, 138):
    d.arc([198 - r, 648 - r, 198 + r, 648 + r], start=120, end=215,
          fill=(255, 240, 190), width=9)

# vignette to keep the face the brightest thing in frame
shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shade)
for i in range(46):
    a = int(120 * (i / 46) ** 2)
    sd.rectangle([i, i, W - i, H - i], outline=(6, 6, 24, a), width=2)
img = Image.alpha_composite(img.convert("RGBA"), shade).convert("RGB")

img.save("entry.png")
print("wrote entry.png", img.size)
