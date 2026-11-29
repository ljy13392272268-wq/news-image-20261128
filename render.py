# -*- coding: utf-8 -*-
"""Draw the 28 November 2026 front page as a 1024x1024 PNG.

Run: python3 render.py  ->  writes entry.png next to this file.
Only Pillow and the system DejaVu fonts are used. No network, no clock,
no randomness, so the output is byte-stable for a fixed input.
"""

import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

import stories

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (247, 242, 231)
INK = (20, 38, 74)
RED = (179, 35, 27)
RED_DARK = (140, 24, 18)
GREEN = (30, 122, 52)
BLUE = (31, 78, 121)
GREY = (107, 107, 107)
GREY_DARK = (70, 70, 70)
RULE = (20, 38, 74)
MAP_LAND = (226, 214, 188)
MAP_SEA = (238, 232, 216)
CARD_BG = (255, 252, 244)

W, H = 1024, 1024
MARGIN = 14
CW = W - 2 * MARGIN  # 996


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
F_SANS = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731
F_COND_B = lambda s: font("DejaVuSansCondensed-Bold.ttf", s)  # noqa: E731
F_COND = lambda s: font("DejaVuSansCondensed.ttf", s)  # noqa: E731

TAG_FILL = {
    "CONFIRMED": GREEN,
    "OFFICIAL": BLUE,
    "REPORTED": (107, 107, 107),
    "CLAIM": RED,
}


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, spacing=3, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        # Never truncate silently: needing more lines than the layout
        # allows is a layout bug, so fail loudly at render time.
        # Explicit raise (not assert) so the check also runs under -O.
        if len(lines) > max_lines:
            raise ValueError("wrap overflow: %r needs %d lines, max %d"
                             % (text, len(lines), max_lines))
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def pill_w(draw, label):
    fnt = F_SANS_B(10)
    return int(text_w(draw, label, fnt)) + 12


def pill(draw, x, y, label, fill, outline=None):
    fnt = F_SANS_B(10)
    w = pill_w(draw, label)
    h = 16
    if outline is None:
        draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=fill)
    else:
        draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=fill,
                               outline=outline, width=1)
    draw.text((x + 6, y + 3), label, font=fnt, fill=(255, 255, 255))
    return w


def num_disc(draw, cx, cy, num, r=11):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK)
    fnt = F_SANS_B(13)
    label = str(num)
    tw = text_w(draw, label, fnt)
    draw.text((cx - tw / 2, cy - 9), label, font=fnt, fill=(255, 255, 255))


def card_header(draw, x, y, num, kicker, tag, width):
    num_disc(draw, x + 11, y + 11, num)
    draw.text((x + 28, y + 4), kicker, font=F_SANS_B(11), fill=RED)
    tw = pill_w(draw, tag)
    pill(draw, x + width - tw - 2, y + 3, tag, TAG_FILL[tag])


def banner(draw, x, y, w, text, fill=RED):
    draw.rectangle([x, y, x + w, y + 20], fill=fill)
    fnt = F_SANS_B(13)
    tw = text_w(draw, text, fnt)
    draw.text((x + (w - tw) / 2, y + 3), text, font=fnt, fill=(255, 255, 255))


# ---------------------------------------------------------------- scenes

def scene_drones(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(16, 26, 48))
    for sx, sy in [(12, 8), (60, 14), (120, 6), (200, 12), (260, 8), (300, 16)]:
        draw.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    # skyline
    for bx, bw, bh in [(0, 34, 16), (38, 26, 22), (68, 40, 14), (112, 30, 20),
                       (146, 36, 12), (186, 28, 18), (218, 34, 15), (256, 30, 21),
                       (278, 32, 13)]:
        draw.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(8, 14, 30))
        draw.rectangle([x + bx + 6, y + h - bh + 4, x + bx + 10, y + h - bh + 8],
                       fill=(255, 200, 90))
    # drones: body + four rotors (kept clear of the title above).
    # White body outline so the grey drone reads against the night sky.
    for dx, dy, s in [(70, 20, 9), (170, 14, 11), (255, 24, 8)]:
        cx, cy = x + dx, y + dy
        draw.rectangle([cx - s, cy - 3, cx + s, cy + 3], fill=(200, 200, 200),
                       outline=(255, 255, 255), width=1)
        for ox, oy in [(-s, -s), (s, -s), (-s, s), (s, s)]:
            draw.ellipse([cx + ox - 5, cy + oy - 2, cx + ox + 5, cy + oy + 2],
                         outline=(220, 220, 220), width=1)
        draw.line([cx - s, cy + 3, cx - s - 3, cy + 8], fill=(200, 200, 200), width=2)
        draw.line([cx + s, cy + 3, cx + s + 3, cy + 8], fill=(200, 200, 200), width=2)
    # explosion burst: jagged orange-red star with a hot core, not a sun.
    cx, cy = x + 210, y + h - 26
    pts = []
    for i in range(12):
        ang = math.radians(i * 30 + (6 if i % 2 else -6))
        r = 15 if i % 2 == 0 else 6
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=(255, 90, 20))
    draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 200, 60))
    draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 240, 180))


def scene_ballot(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    # flag stripes (red field, blue canton)
    draw.rectangle([x + 14, y + 8, x + 74, y + 30], fill=(179, 35, 27))
    draw.rectangle([x + 14, y + 8, x + 38, y + 30], fill=(20, 38, 74))
    draw.ellipse([x + 20, y + 13, x + 32, y + 25], fill=(255, 255, 255))
    # ballot box (bottom exactly at the scene edge, never past it)
    bx, by, bw, bh = x + 110, y + 14, 120, 34
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(20, 38, 74))
    draw.rectangle([bx, by, bx + bw, by + 8], fill=(179, 35, 27))
    draw.rectangle([bx + bw // 2 - 14, by + 2, bx + bw // 2 + 14, by + 6], fill=(247, 242, 231))
    # ballot paper with a green tick
    px, py = bx + 34, by - 12
    draw.rectangle([px, py, px + 52, py + 20], fill=(255, 255, 255),
                   outline=(20, 38, 74), width=1)
    draw.line([px + 8, py + 11, px + 18, py + 18, px + 44, py + 3],
              fill=GREEN, width=4)
    # check boxes row (kept inside the scene's right edge)
    for i, col in enumerate([GREEN, (179, 35, 27), (31, 78, 121)]):
        cx = x + 246 + i * 22
        draw.rectangle([cx, y + h - 22, cx + 16, y + h - 6], outline=INK, width=2)
        if i == 0:
            draw.line([cx + 3, y + h - 13, cx + 7, y + h - 9, cx + 13, y + h - 19],
                      fill=col, width=2)


def scene_parliament(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    # sun
    draw.ellipse([x + w - 34, y + 6, x + w - 14, y + 26], fill=(255, 200, 90))
    # flag pole + blue flag
    draw.line([x + 22, y + 6, x + 22, y + h - 8], fill=INK, width=2)
    draw.polygon([(x + 22, y + 6), (x + 52, y + 12), (x + 22, y + 18)], fill=(31, 78, 121))
    # building: steps, columns, pediment. Shifted up so the base and the
    # red step end inside the scene, never in the cream strip or banner.
    bx, by = x + 70, y + 2
    draw.polygon([(bx, by + 12), (bx + 110, by + 12), (bx + 55, by)], fill=(20, 38, 74))
    for i in range(5):
        cx = bx + 12 + i * 22
        draw.rectangle([cx, by + 14, cx + 8, by + 38], fill=(255, 252, 244),
                       outline=(20, 38, 74), width=1)
    draw.rectangle([bx, by + 38, bx + 110, by + 44], fill=(20, 38, 74))
    draw.rectangle([bx - 8, by + 44, bx + 118, by + 46], fill=(179, 35, 27))
    # crowd dots
    for i, cx in enumerate(range(bx + 10, bx + 105, 16)):
        draw.ellipse([cx, y + h - 10, cx + 6, y + h - 4],
                     fill=(179, 35, 27) if i % 2 else (20, 38, 74))


SCENES = {"drones": scene_drones, "ballot": scene_ballot, "parliament": scene_parliament}

# ---------------------------------------------------------------- world map

# Coarse continent outlines in (lon, lat). Hand-drawn from memory, good
# enough to read at 300 px wide; pins carry the precise locations.
CONTINENTS = [
    # North America
    [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-130, 54), (-125, 49),
     (-124, 42), (-120, 34), (-114, 29), (-110, 24), (-105, 20), (-97, 16),
     (-90, 14), (-83, 9), (-79, 9), (-84, 16), (-87, 21), (-91, 19),
     (-97, 26), (-93, 30), (-84, 30), (-81, 25), (-80, 32), (-76, 35),
     (-74, 40), (-70, 42), (-65, 44), (-60, 47), (-55, 47), (-60, 52),
     (-64, 58), (-72, 62), (-78, 62), (-85, 66), (-92, 66), (-95, 69),
     (-110, 68), (-125, 70), (-140, 70), (-155, 71), (-165, 68)],
    # Greenland
    [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-22, 70),
     (-25, 76), (-35, 80), (-50, 80), (-58, 76), (-62, 70)],
    # South America
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54),
     (-66, -55), (-68, -50), (-65, -45), (-62, -41), (-57, -38), (-52, -33),
     (-48, -28), (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3),
     (-44, -2), (-50, 0), (-53, 4), (-60, 8), (-68, 11), (-72, 12), (-76, 10)],
    # Africa
    [(-17, 15), (-16, 20), (-14, 24), (-10, 31), (-5, 35), (0, 36), (10, 37),
     (11, 34), (20, 32), (30, 31), (32, 31), (34, 28), (37, 22), (39, 18),
     (43, 12), (48, 11), (51, 12), (46, 5), (42, 0), (40, -5), (40, -10),
     (36, -18), (33, -26), (28, -33), (20, -35), (17, -32), (15, -27),
     (12, -18), (13, -12), (12, -6), (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 12)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50), (3, 52),
     (8, 54), (8, 57), (12, 56), (18, 56), (21, 55), (24, 58), (28, 60),
     (30, 62), (32, 65), (35, 66), (40, 68), (50, 69), (60, 69), (70, 72),
     (80, 73), (90, 75), (100, 76), (110, 74), (120, 73), (130, 72),
     (140, 72), (150, 70), (158, 69), (162, 66), (170, 66), (178, 65),
     (178, 62), (170, 60), (162, 60), (158, 56), (150, 59), (142, 54),
     (140, 50), (135, 44), (130, 42), (127, 40), (126, 38), (122, 38),
     (120, 32), (122, 28), (118, 25), (110, 21), (108, 18), (105, 10),
     (103, 8), (100, 6), (98, 10), (95, 15), (92, 21), (89, 22), (86, 20),
     (82, 17), (80, 13), (77, 8), (75, 12), (73, 16), (70, 20), (66, 25),
     (62, 25), (58, 26), (56, 27), (52, 28), (50, 29), (48, 30), (44, 29),
     (40, 31), (36, 36), (33, 36), (30, 36), (27, 37), (23, 36), (22, 38),
     (19, 40), (15, 44), (12, 44), (8, 44), (3, 42), (0, 40), (-2, 37),
     (-6, 36), (-9, 37)],
    # Britain
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 38), (141, 41),
     (142, 44), (144, 44), (141, 39), (139, 36)],
    # Borneo
    [(109, 1), (113, 4), (117, 7), (119, 1), (117, -3), (112, -3), (109, 0)],
    # New Guinea
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (147, -9),
     (142, -8), (136, -4), (131, -2)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -11), (142, -15),
     (137, -12), (135, -11), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20)],
    # New Zealand (widened so Christchurch sits on land, not in the sea)
    [(166.5, -46), (168, -44), (170, -42), (172.5, -40.5), (174.5, -38.5),
     (176.5, -37.5), (178, -38), (176, -40), (174.5, -42), (173, -44),
     (170.5, -46), (166.5, -46)],
    # Arabian peninsula (coarse: Bab el-Mandeb up the Red Sea coast,
    # around the Gulf coast back to the Levant)
    [(43, 12.7), (45, 14), (48, 15.5), (52, 17), (55, 19.5), (58, 21.5),
     (59.8, 22.5), (58.4, 23.6), (57, 24.5), (56.3, 26.2), (56.5, 26.5),
     (54, 26), (52, 26.5), (50, 28), (48, 30), (44, 29), (40, 31),
     (38, 31.5), (36.5, 30.5), (35, 29), (36, 27), (38, 24), (39.5, 21),
     (41, 17), (43, 12.7)],
    # Levant coast strip (Syria/Lebanon/Israel/Gaza down to Egypt's coast)
    [(36, 36), (35.9, 34.5), (35.4, 33), (35.1, 31.8), (34.6, 31.2),
     (34.2, 30), (33, 30.3), (32.3, 31.2), (31.5, 32.5), (32, 34),
     (34, 35.5), (36, 36)],
    # Taiwan (slightly enlarged so it reads at 300 px)
    [(119.8, 26), (121.5, 25.8), (122.8, 24.5), (122.5, 22.8), (121, 22),
     (119.8, 23.5)],
]


def project(lon, lat, box):
    x0, y0, w, h = box
    x = x0 + (lon + 168.0) / 360.0 * w
    y = y0 + (84.0 - lat) / 142.0 * h
    return (x, y)


def draw_map(draw, x, y, w, h, stories13):
    draw.rectangle([x, y, x + w, y + h], fill=MAP_SEA, outline=INK, width=1)
    box = (x + 2, y + 2, w - 4, h - 4)
    for poly in CONTINENTS:
        pts = [project(lon, lat, box) for lon, lat in poly]
        draw.polygon(pts, fill=MAP_LAND, outline=(180, 168, 140))
    # Fixed nudges for pins whose true spots collide: the disc is drawn
    # at the nudged spot, with a thin leader back to the true spot.
    # PIL ellipse bboxes are inclusive, so a disc is 2r+1 px wide
    # (r=6: 13px, r=7: 15px); a 6/7 pair needs 14.0px centre distance
    # to clear. Pin 3 sits due south of Melbourne in open sea (0,+4)
    # at -42.4S, Tasmania's latitude (Tasmania is not drawn), and its
    # leader is hidden inside the disc, so no leader is visible: the
    # old (-9,-4) put it on the Eyre Peninsula coast, ~1,000 km from
    # Melbourne. Pins 9 (Doha) and 12 (Gaza) sit on their true spots
    # now that the peninsula and Levant coast are drawn; the old
    # nudges put 9 over Iraq/Syria and 12 over Egypt/Sudan.
    PIN_OFFSETS = {3: (0, 4), 4: (0, -3), 7: (-10, 4), 10: (0, -8), 13: (10, 6)}
    # Pass 1: leaders only. Pass 2: discs + labels. Pin 13's leader
    # starts inside pin 9's disc, so drawing leaders after discs left
    # a red streak across pin 9.
    centres = []
    for item in stories13:
        px, py = project(item["lon"], item["lat"], box)
        ox, oy = PIN_OFFSETS.get(item["num"], (0, 0))
        centres.append((px + ox, py + oy))
        if (ox, oy) != (0, 0):
            draw.line([px, py, px + ox, py + oy], fill=RED, width=1)
    for item, (px, py) in zip(stories13, centres):
        label = str(item["num"])
        # Two-digit discs are r=7 (15px wide): at 8px the labels are
        # 11.1px wide, which the r=6 disc clipped at the edges ("12"
        # lost its 2, "13" lost its 3). Tightest pairs are 3-10 at
        # 14.20px and 9-12 at 14.87px (3-10's rings are tangent at 1:1,
        # left as-is: pin 3 cannot move without leaving Melbourne
        # further behind or pressing the coast); 4-13 was 14.17px with
        # rings touching, so pin 4 is nudged (0,-3) to 17.15px.
        r = 7 if len(label) > 1 else 6
        draw.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                     outline=(255, 255, 255), width=1)
        # Two-digit labels need a smaller font: at 9px they are 12.5px
        # wide, wider than the 12px disc, so the white digits spill onto
        # the pale map and get cut. (No condensed font is installed on
        # this system, so 8px regular bold is used instead: 11.1px.)
        if len(label) > 1:
            fnt = F_SANS_B(8)
            tw = text_w(draw, label, fnt)
            draw.text((px - tw / 2, py - 4), label, font=fnt,
                      fill=(255, 255, 255))
        else:
            fnt = F_SANS_B(9)
            tw = text_w(draw, label, fnt)
            draw.text((px - tw / 2, py - 5), label, font=fnt,
                      fill=(255, 255, 255))


# ---------------------------------------------------------------- cards

def draw_big_card(draw, x, y, w, h, item):
    draw.rectangle([x, y, x + w, y + h], fill=CARD_BG, outline=INK, width=1)
    card_header(draw, x, y, item["num"], item["kicker"], item["tag"], w)
    title_f = F_SANS_B(27)
    ty = y + 26
    ty = draw_wrapped(draw, x + 8, ty, item["title"], title_f, w - 16, INK,
                      spacing=1, max_lines=2)
    sy = ty + 2
    SCENES[item["scene"]](draw, x + 8, sy, w - 16, 48)
    banner(draw, x + 8, sy + 52, w - 16, item["banner"])
    by = sy + 76
    draw_wrapped(draw, x + 8, by, item["body"], F_SANS(12), w - 16, INK,
                 spacing=0, max_lines=3)
    draw.text((x + 8, y + h - 14), item["source"], font=F_SANS(10), fill=GREY_DARK)


def draw_small_card(draw, x, y, w, h, item):
    draw.rectangle([x, y, x + w, y + h], fill=CARD_BG, outline=INK, width=1)
    # coloured keyword strip, with the confidence tag on its right end
    draw.rectangle([x, y, x + w, y + 18], fill=INK)
    fnt = F_SANS_B(11)
    draw.text((x + 6, y + 3), item["banner"], font=fnt, fill=(255, 255, 255))
    tw = pill_w(draw, item["tag"])
    # White outline so the pill reads on the dark strip (OFFICIAL blue
    # on INK was nearly invisible).
    pill(draw, x + w - tw - 3, y + 1, item["tag"], TAG_FILL[item["tag"]],
         outline=(255, 255, 255))
    # header: number + kicker, full width now the tag lives on the strip
    hy = y + 22
    num_disc(draw, x + 11, hy + 8, item["num"], r=10)
    draw.text((x + 26, hy), item["kicker"], font=F_SANS_B(10), fill=RED)
    ty = hy + 20
    ty = draw_wrapped(draw, x + 6, ty, item["title"], F_SANS_B(17), w - 12, INK,
                      spacing=1, max_lines=2)
    draw_wrapped(draw, x + 6, ty + 2, item["body"], F_SANS(11), w - 12, INK,
                 spacing=1, max_lines=2)
    draw.text((x + 6, y + h - 13), item["source"], font=F_SANS(9), fill=GREY_DARK)


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    x0 = MARGIN

    # masthead
    draw.text((x0, 8), "THE WORLD IN ONE DAY", font=F_SANS_B(13), fill=INK)
    right = stories.MASTHEAD_RIGHT
    rw = text_w(draw, right, F_SANS_B(13))
    draw.text((W - MARGIN - rw, 8), right, font=F_SANS_B(13), fill=INK)
    draw.line([x0, 28, W - MARGIN, 28], fill=RULE, width=2)

    # date
    draw.text((x0, 32), stories.DATE_LINE, font=F_SERIF_B(62), fill=INK)
    draw.text((x0, 104), stories.SUBHEAD, font=F_SANS_B(19), fill=RED)

    # KPI strip
    ky, kh = 126, 44
    cell_w = CW / len(stories.KPI)
    for i, (num, cap) in enumerate(stories.KPI):
        cx = x0 + i * cell_w
        if i:
            draw.line([cx, ky + 4, cx, ky + kh - 4], fill=(200, 190, 170), width=1)
        draw.text((cx + 8, ky), num, font=F_SANS_B(28), fill=RED)
        draw_wrapped(draw, cx + 8, ky + 30, cap, F_SANS(10), cell_w - 12,
                     GREY_DARK, spacing=0, max_lines=1)
    draw.line([x0, 174, W - MARGIN, 174], fill=RULE, width=2)

    # region bar: coloured segments, with a legend line underneath so the
    # two one-story regions stay legible too.
    ry = 178
    rx = x0
    region_colours = [(179, 35, 27), (20, 38, 74), (31, 78, 121), (30, 122, 52),
                      (180, 120, 30), (110, 60, 120), (60, 120, 120), (150, 150, 150)]
    for i, (name, count) in enumerate(stories.REGIONS):
        seg = CW * count / stories.TOTAL
        draw.rectangle([rx, ry, rx + seg - 1, ry + 14],
                       fill=region_colours[i % len(region_colours)])
        rx += seg
    lx = x0
    for i, (name, count) in enumerate(stories.REGIONS):
        draw.rectangle([lx, ry + 19, lx + 8, ry + 27],
                       fill=region_colours[i % len(region_colours)])
        label = "%s %d" % (name, count)
        draw.text((lx + 11, ry + 18), label, font=F_SANS_B(10), fill=INK)
        lx += 11 + text_w(draw, label, F_SANS_B(10)) + 14

    # UTC timeline
    ty = 210
    draw.line([x0, ty + 12, W - MARGIN, ty + 12], fill=INK, width=1)
    slot = CW / len(stories.TIMELINE)
    for i, (when, what) in enumerate(stories.TIMELINE):
        cx = x0 + i * slot + slot / 2
        draw.ellipse([cx - 4, ty + 8, cx + 4, ty + 16], fill=RED)
        tw = text_w(draw, when, F_SANS_B(11))
        draw.text((cx - tw / 2, ty - 2), when, font=F_SANS_B(11), fill=RED)
        lines = wrap(draw, what, F_SANS(10), slot - 8)
        ly = ty + 20
        for line in lines[:2]:
            lw = text_w(draw, line, F_SANS(10))
            draw.text((cx - lw / 2, ly), line, font=F_SANS(10), fill=INK)
            ly += 12

    # big cards
    by, bh = 258, 214
    bw = (CW - 16) // 3
    # The 2 px remainder (980 = 3*326 + 2) goes to the last column so all
    # three right edges land on x=1010 with the top rule and DATE CHECK.
    big_widths = [bw, bw, CW - 16 - 2 * bw]
    for i, item in enumerate(stories.BIG):
        draw_big_card(draw, x0 + i * (bw + 8), by, big_widths[i], bh, item)

    # small cards: 5 x 2
    sy, sh = 476, 126
    sw = (CW - 32) // 5
    # The 4 px remainder (964 = 5*192 + 4) goes to the last column so all
    # five right edges land on x=1010 with the top rule and DATE CHECK.
    small_widths = [sw, sw, sw, sw, CW - 32 - 4 * sw]
    for i, item in enumerate(stories.SMALL):
        row, col = divmod(i, 5)
        draw_small_card(draw, x0 + col * (sw + 8), sy + row * (sh + 4),
                        small_widths[col], sh, item)

    # bottom: map + ALSO
    bot_y, bot_h = 736, 136
    draw.text((x0, bot_y), "WHERE IT HAPPENED", font=F_SANS_B(12), fill=INK)
    draw_map(draw, x0, bot_y + 16, 300, bot_h - 16, stories.BIG + stories.SMALL)
    ax = x0 + 312
    draw.text((ax, bot_y), "ALSO ON SATURDAY 28 NOVEMBER", font=F_SANS_B(12), fill=INK)
    col_w = (CW - 312 - 12) // 2
    fnt = F_SANS(10)
    for i, (text, src) in enumerate(stories.BRIEFS):
        col, row = divmod(i, 10)
        bx = ax + col * (col_w + 12)
        byy = bot_y + 16 + row * 12
        draw.rectangle([bx, byy + 2, bx + 7, byy + 9],
                       fill=INK)
        draw.text((bx + 11, byy), "%s \u2014 %s" % (text, src), font=fnt,
                  fill=INK)

    # DATE CHECK
    dy, dh = 876, 96
    draw.rectangle([x0, dy, W - MARGIN, dy + dh], fill=RED)
    draw.text((x0 + 8, dy + 5), "DATE CHECK \u2014 NOT 28 NOV",
              font=F_SANS_B(13), fill=(255, 255, 255))
    col_w = (CW - 16) / 2
    for i, (when, what) in enumerate(stories.DATE_CHECK):
        col, row = divmod(i, 6)
        bx = x0 + 8 + col * col_w
        byy = dy + 22 + row * 11
        draw.text((bx, byy), when, font=F_SANS_B(10), fill=(255, 220, 120))
        draw.text((bx + 52, byy), what, font=F_SANS(10), fill=(255, 255, 255))

    # footer
    fy = 976
    draw.text((x0, fy), "HOW SURE:  CONFIRMED 2+ outlets  \u00b7  OFFICIAL on the record  "
              "\u00b7  REPORTED single outlet  \u00b7  CLAIM one side's account",
              font=F_SANS_B(10), fill=INK)
    draw.text((x0, fy + 13), stories.FOOTER_SOURCES, font=F_SANS(10), fill=GREY_DARK)
    pw = text_w(draw, stories.PRESS_LINE, F_SANS(10))
    draw.text((W - MARGIN - pw, fy + 13), stories.PRESS_LINE, font=F_SANS(10),
              fill=GREY_DARK)
    return img


def main():
    out = os.path.join(HERE, "entry.png")
    img = build()
    img.save(out, optimize=True)
    print("wrote %s %d bytes" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    main()
