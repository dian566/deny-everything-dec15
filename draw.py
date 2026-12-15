#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Draw the entry cartoon: a golden retriever denying everything.

Editorial-cartoon scene rendered with PIL shapes at 2x and shrunk
to 1024x1024: the dog sits proudly in the crater of an exploded
sofa cushion, white fluff drifting everywhere, one tuft worn like
a wig, eyes slid sideways in perfect innocence, while the torn
seam and a crooked picture frame tell the real story. The caption
delivers the denial out loud: "It was like that when I got here."
Deterministic: fixed seed, no network, no clock.
"""

import math
import random

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor; final image is 1024x1024
W = H = 1024 * S
rng = random.Random(20261215)

INK = (43, 36, 32)
WALL = (246, 231, 203)
WALL_D = (238, 216, 178)
FLOOR = (176, 124, 84)
FLOOR_D = (150, 102, 66)
SOFA = (38, 112, 116)
SOFA_D = (27, 84, 90)
SOFA_L = (66, 143, 146)
CUSHION = (224, 122, 74)
CUSHION_D = (192, 94, 52)
FLUFF = (255, 252, 244)
FLUFF_SH = (232, 222, 200)
GOLD = (232, 168, 76)
GOLD_D = (198, 128, 48)
GOLD_L = (247, 199, 120)
CREAM = (252, 233, 196)
PINK = (238, 150, 140)


def sc(v):
    return v * S


def ellipse(d, box, fill, outline=None, width=1):
    d.ellipse([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
              fill=fill, outline=outline, width=sc(width))


def rrect(d, box, rad, fill, outline=None, width=1):
    d.rounded_rectangle([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
                        radius=sc(rad), fill=fill, outline=outline,
                        width=sc(width))


def line(d, pts, fill, width=3):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(width),
           joint="curve")


def poly(d, pts, fill, outline=None, width=1):
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=fill,
              outline=outline, width=sc(width))


def cloud(d, cx, cy, r, fill=FLUFF, shade=FLUFF_SH):
    """One puff of cushion stuffing: overlapping lobes, soft shade."""
    for dx, dy, rr in ((-0.55, 0.15, 0.55), (0.0, -0.25, 0.72),
                       (0.55, 0.12, 0.58), (-0.25, 0.35, 0.5),
                       (0.3, 0.38, 0.52)):
        ellipse(d, (cx + dx * r - rr * r, cy + dy * r - rr * r * 0.8,
                    cx + dx * r + rr * r, cy + dy * r + rr * r * 0.8), fill)
    d.arc([sc(cx - r * 0.8), sc(cy - r * 0.35), sc(cx + r * 0.8),
           sc(cy + r * 0.75)], 15, 165, fill=shade, width=sc(3))


def room(d):
    d.rectangle([0, 0, W, sc(760)], fill=WALL)
    for x in range(0, 1024, 128):  # faint wallpaper stripes
        d.rectangle([sc(x), 0, sc(x + 54), sc(760)], fill=WALL_D)
    d.rectangle([0, sc(760), W, H], fill=FLOOR)
    for y in (800, 852, 912, 978):
        line(d, [(0, y), (1024, y)], FLOOR_D, 3)
    ellipse(d, (120, 838, 904, 1006), (146, 64, 58))          # rug
    ellipse(d, (158, 858, 866, 988), (176, 88, 72))
    ellipse(d, (210, 880, 814, 966), (146, 64, 58))
    # crooked picture frame, knocked askew by the blast
    cx, cy, ang = 822, 168, math.radians(-11)
    pts = []
    for dx, dy in ((-92, -70), (92, -70), (92, 70), (-92, 70)):
        pts.append((cx + dx * math.cos(ang) - dy * math.sin(ang),
                    cy + dx * math.sin(ang) + dy * math.cos(ang)))
    poly(d, pts, (250, 244, 224), INK, 5)
    inner = []
    for dx, dy in ((-72, -50), (72, -50), (72, 50), (-72, 50)):
        inner.append((cx + dx * math.cos(ang) - dy * math.sin(ang),
                      cy + dx * math.sin(ang) + dy * math.cos(ang)))
    poly(d, inner, (168, 205, 216))
    ellipse(d, (cx - 52, cy - 34, cx - 8, cy + 8), (250, 214, 110))
    poly(d, [(cx - 70, cy + 48), (cx - 18, cy - 6), (cx + 22, cy + 48)],
         (96, 150, 110))
    poly(d, [(cx - 6, cy + 48), (cx + 40, cy + 2), (cx + 70, cy + 48)],
         (74, 128, 92))
    # floor lamp, shade tilted, on the left
    line(d, [(104, 760), (104, 330)], INK, 7)
    ellipse(d, (58, 748, 150, 776), INK)
    poly(d, [(52, 338), (156, 318), (132, 216), (74, 228)],
         (250, 205, 120), INK, 5)
    ellipse(d, (88, 300, 122, 336), (255, 240, 190))


def sofa(d):
    # backrest
    rrect(d, (150, 330, 874, 640), 70, SOFA, INK, 6)
    rrect(d, (186, 362, 838, 612), 56, SOFA_L)
    for x in (330, 512, 694):  # back cushions seams + buttons
        line(d, [(x, 380), (x, 600)], SOFA_D, 5)
    for x in (258, 421, 603, 766):
        ellipse(d, (x - 9, 472, x + 9, 490), SOFA_D)
    # seat base
    rrect(d, (150, 600, 874, 806), 46, SOFA, INK, 6)
    # surviving side cushions, slumped away from the blast
    rrect(d, (196, 566, 372, 700), 42, CUSHION, INK, 6)
    rrect(d, (652, 566, 828, 700), 42, CUSHION, INK, 6)
    line(d, [(214, 596), (354, 596)], CUSHION_D, 4)
    line(d, [(670, 596), (810, 596)], CUSHION_D, 4)
    # arms
    rrect(d, (104, 496, 238, 812), 58, SOFA, INK, 6)
    rrect(d, (786, 496, 920, 812), 58, SOFA, INK, 6)
    ellipse(d, (112, 488, 230, 566), SOFA_L, INK, 5)
    ellipse(d, (794, 488, 912, 566), SOFA_L, INK, 5)
    for x in (168, 856):  # stubby legs
        rrect(d, (x - 20, 800, x + 20, 848), 8, (92, 60, 38), INK, 4)


def crater(d):
    """The exploded middle cushion: torn shell + stuffing volcano."""
    # torn cushion shell, jagged rim rearing up either side of the dog
    rim = [(300, 716), (318, 612), (362, 668), (398, 592), (438, 656),
           (486, 600), (538, 600), (586, 656), (626, 592), (662, 668),
           (706, 612), (724, 716), (716, 748), (308, 748)]
    poly(d, rim, CUSHION, INK, 6)
    poly(d, [(336, 716), (366, 648), (408, 692), (452, 640),
             (512, 684), (572, 640), (616, 692), (658, 648),
             (688, 716), (688, 740), (336, 740)], CUSHION_D)
    # burst seam flaps curling outward, stitching still attached
    poly(d, [(308, 700), (232, 648), (262, 728), (316, 742)],
         CUSHION, INK, 5)
    poly(d, [(716, 700), (792, 648), (762, 728), (708, 742)],
         CUSHION, INK, 5)
    for x, y in ((268, 676), (286, 700), (756, 676), (738, 700)):
        line(d, [(x - 12, y), (x + 12, y + 8)], CUSHION_D, 4)
    # stuffing heaped in the crater, spilling over the front
    for cx, cy, r in ((392, 668, 58), (512, 640, 74), (632, 668, 58),
                       (452, 700, 62), (576, 700, 62), (512, 724, 70),
                       (360, 724, 46), (664, 724, 46)):
        cloud(d, cx, cy, r)
    for cx, cy, r in ((420, 788, 44), (512, 812, 52), (604, 788, 44),
                       (330, 806, 34), (694, 806, 34)):
        cloud(d, cx, cy, r)


def dog(d):
    cx = 512
    # tail sweeping out to the right, a soft feathered plume
    poly(d, [(600, 660), (690, 600), (786, 606), (812, 656),
             (752, 700), (660, 714), (602, 700)], GOLD_L, INK, 6)
    for i in range(5):
        d.arc([sc(620 + i * 26), sc(622 + i * 6), sc(740 + i * 14),
               sc(706)], 300, 70, fill=GOLD_D, width=sc(4))
    # haunches spread proudly either side
    ellipse(d, (352, 556, 512, 744), GOLD, INK, 6)
    ellipse(d, (512, 556, 672, 744), GOLD, INK, 6)
    # body, chest out
    ellipse(d, (396, 392, 628, 716), GOLD, INK, 6)
    ellipse(d, (442, 448, 582, 700), CREAM)           # cream chest bib
    for i in range(4):                                 # chest feathering
        y = 520 + i * 42
        d.arc([sc(466), sc(y), sc(558), sc(y + 52)], 20, 160,
              fill=GOLD_L, width=sc(5))
    # front legs planted straight, paws side by side like a statue
    rrect(d, (440, 596, 494, 752), 24, GOLD, INK, 6)
    rrect(d, (530, 596, 584, 752), 24, GOLD, INK, 6)
    ellipse(d, (428, 726, 506, 772), GOLD_L, INK, 6)
    ellipse(d, (518, 726, 596, 772), GOLD_L, INK, 6)
    for x in (452, 478, 542, 568):                     # toe lines
        line(d, [(x, 742), (x, 762)], GOLD_D, 4)
    # hind paws peeking out at the sides
    ellipse(d, (338, 700, 432, 752), GOLD_L, INK, 6)
    ellipse(d, (592, 700, 686, 752), GOLD_L, INK, 6)
    # ears: broad, wavy, darker gold, ending at the jaw like a retriever
    poly(d, [(430, 226), (362, 282), (356, 410), (398, 484),
             (452, 452), (458, 300)], GOLD_D, INK, 6)
    poly(d, [(594, 226), (662, 282), (668, 410), (626, 484),
             (572, 452), (566, 300)], GOLD_D, INK, 6)
    for sgn in (-1, 1):
        for i in range(3):
            x = cx + sgn * (112 - i * 10)
            line(d, [(x, 310 + i * 40), (x + sgn * 8, 374 + i * 40)],
                 (168, 104, 36), 4)
    # head: wide skull, broad cheeks
    ellipse(d, (384, 192, 640, 456), GOLD, INK, 6)
    ellipse(d, (438, 324, 586, 462), CREAM)            # muzzle block
    # nose
    ellipse(d, (478, 356, 546, 404), (58, 42, 40), INK, 4)
    ellipse(d, (492, 364, 516, 380), (120, 96, 90))
    # mouth: one small, smug, closed smile, off to one side
    line(d, [(512, 404), (512, 424)], INK, 5)
    d.arc([sc(512), sc(398), sc(566), sc(442)], 8, 96, fill=INK,
          width=sc(6))
    d.arc([sc(468), sc(402), sc(514), sc(438)], 84, 168, fill=INK,
          width=sc(5))
    # eyes slid hard sideways: the classic denial glance
    for ex in (462, 562):
        ellipse(d, (ex - 34, 282, ex + 34, 332), (255, 255, 255),
                INK, 5)
        ellipse(d, (ex - 32, 290, ex - 2, 326), (52, 36, 28))
        ellipse(d, (ex - 26, 294, ex - 14, 306), (255, 255, 255))
    # raised innocent brows, arched high and clearly visible
    d.arc([sc(416), sc(246), sc(504), sc(302)], 195, 335, fill=INK,
          width=sc(9))
    d.arc([sc(520), sc(246), sc(608), sc(302)], 205, 345, fill=INK,
          width=sc(9))
    # blush of pure innocence
    ellipse(d, (404, 356, 458, 388), PINK)
    ellipse(d, (566, 356, 620, 388), PINK)
    # a tuft of stuffing worn on the head like a powdered wig
    cloud(d, 512, 178, 58)
    cloud(d, 448, 202, 38)
    cloud(d, 578, 200, 40)
    # fluff stuck to one ear and the chest: evidence, ignored
    cloud(d, 398, 470, 34)
    cloud(d, 580, 560, 30)


def fluff_storm(d):
    """Stuffing everywhere: mid-air drifts, floor piles, on the arms."""
    spots = [(250, 300, 40), (330, 210, 30), (700, 250, 44),
             (782, 392, 34), (196, 470, 36), (850, 540, 30),
             (286, 560, 28), (742, 560, 30), (430, 140, 26),
             (612, 128, 30), (168, 640, 34), (866, 668, 36),
             (238, 884, 48), (792, 896, 52),
             (140, 806, 36), (896, 812, 38), (356, 896, 34),
             (668, 902, 36)]
    for cx, cy, r in spots:
        cloud(d, cx, cy, r)
    # small drifting motes
    for _ in range(90):
        x = rng.uniform(60, 964)
        y = rng.uniform(70, 900)
        r = rng.uniform(4, 11)
        ellipse(d, (x - r, y - r * 0.75, x + r, y + r * 0.75), FLUFF)
    # short burst ticks radiating from the crater, cartoon style
    for ang in (205, 232, 308, 335):
        a = math.radians(ang)
        x1, y1 = 512 + 252 * math.cos(a), 640 + 252 * math.sin(a)
        x2, y2 = 512 + 286 * math.cos(a), 640 + 286 * math.sin(a)
        line(d, [(x1, y1), (x2, y2)], (214, 164, 92), 7)


def caption(d):
    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
            sc(44))
    except OSError:
        font = ImageFont.load_default()
    text = "“It was like that when I got here.”"
    box = d.textbbox((0, 0), text, font=font)
    tw = box[2] - box[0]
    x = (W - tw) // 2 - box[0]
    y = sc(944) - box[1]
    d.text((x + sc(3), y + sc(3)), text, font=font, fill=(96, 40, 36))
    d.text((x, y), text, font=font, fill=(255, 244, 214))


def main():
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img)
    room(d)
    sofa(d)
    crater(d)
    dog(d)
    fluff_storm(d)
    caption(d)
    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save("dog.png", optimize=True)
    print("wrote dog.png 1024x1024")


if __name__ == "__main__":
    main()
