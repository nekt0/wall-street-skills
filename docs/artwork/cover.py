"""A small engraving of the New York waterfront. All geometry is procedural."""

import csv
from math import cos, sin, tau
from random import Random

from PIL import ImageDraw

from draw import ITALIC, MONO, OUT, ROOT, SERIF, gif, label, mark, panel

PAPER = ("#f7f4e7", "#142821", "#05604b", "#9ab6a3", "#d4dbca", "#b74c27")
NIGHT = ("#0b2824", "#fff8e4", "#a4ebbd", "#658f7a", "#2d4c42", "#ffbc76")


def city(d, x, y, w, h, colors):
    bg, ink, green, mid, mist, accent = colors
    rng = Random(817)

    def xy(a, b):
        return (round(x + a * w / 960), round(y + b * h / 440))

    def line(points, fill=green, width=1):
        d.line([xy(a, b) for a, b in points], fill, width)

    def poly(points, fill=bg, outline=green):
        d.polygon([xy(a, b) for a, b in points], fill, outline)

    # Arced strokes in the sky, like the linework on a certificate.
    for i in range(21):
        line(
            [
                (a, 204 + 3 * i + 51 * sin(a / 173 + i * 0.018))
                for a in range(122 + i * 8, 959, 5)
            ],
            mist,
        )
    for i in range(36):
        left, top = rng.randrange(230, 926), rng.randrange(70, 245)
        line([(left, top), (min(959, left + rng.randrange(8, 80)), top)], mist)
    for a, b, s in [
        (199, 150, 10),
        (270, 119, 12),
        (237, 175, 7),
        (309, 161, 7),
        (668, 67, 7),
    ]:
        line(
            [(a - s, b - 4), (a - 3, b - 3), (a, b), (a + 5, b - 5), (a + s, b - 6)],
            green,
            2,
        )

    def tower(a, base, width, height, style, color, shadow, antenna=False):
        # Two perspective faces, a raised cornice, vertical fluting and inset windows.
        top = base - height
        split = a + width * 0.63
        roof = min(9, width * 0.12)
        poly([(a, top + roof), (split, top), (split, base), (a, base)], bg, color)
        poly(
            [(split, top), (a + width, top + roof), (a + width, base), (split, base)],
            shadow,
            color,
        )
        for j in range(2, int(width * 0.63) - 1, 4 if style == 1 else 6):
            b = top + roof * (1 - j / (width * 0.63))
            if style == 0:
                for f in range(int(b + 5), int(base - 3), 8):
                    line([(a + j, f), (a + j, f + 4)], color, 2)
            else:
                line([(a + j, b + 2), (a + j, base)], color, 1 if style == 1 else 2)
        for j in range(2, int(width * 0.37), 4):
            line(
                [(split + j, top + roof * j / (width * 0.37) + 2), (split + j, base)],
                color,
            )
        for j in range(3, int(height - roof), 5 if style == 2 else 11):
            if style == 2 or j in [3, 14]:
                line(
                    [
                        (a, top + roof + j),
                        (split, top + j),
                        (a + width, top + roof + j),
                    ],
                    color,
                )
            else:
                line([(split, top + j), (a + width, top + roof + j)], color)
        if antenna:
            line([(split, top), (split, top - 25)], color, 2)

    for i in range(49):
        a = 83 + 17 * i
        tower(
            a,
            358,
            rng.randrange(17, 43),
            rng.randrange(38, 124) * min(1, a / 320),
            1,
            mid,
            mist,
            i % 5 == 0,
        )

    # Tapered glass tower and its mast.
    a = 496
    poly([(a - 47, 354), (a - 22, 82), (a + 17, 77), (a + 46, 354)], bg, green)
    poly([(a - 22, 82), (a + 17, 77), (a + 12, 346)], mist, green)
    poly([(a + 17, 77), (a + 46, 354), (a + 12, 346)], mid, green)
    for i in range(1, 13):
        line([(a - 22 + i * 3, 82 - i * 0.38), (a - 46 + i * 7, 348)], green)
    for i in range(1, 67):
        line([(a - 22 - i * 0.37, 82 + i * 4), (a + 17 + i * 0.43, 77 + i * 4)], green)
    for k in range(3):
        line([(a - 22, 82 - k * 3), (a + 17, 77 - k * 3)], green, 2)
    for k, length in enumerate((61, 43, 21)):
        line([(a - 2, 75), (a - 2, 75 - length)], green, 2 + k * 2)
    for k in range(6):
        line([(a - 7, 46 + 5 * k), (a + 3, 46 + 5 * k)], green)

    for a, height, width, style in [
        (268, 134, 48, 0),
        (321, 171, 50, 1),
        (379, 189, 76, 2),
        (556, 215, 51, 1),
        (616, 173, 50, 0),
        (670, 240, 56, 2),
        (785, 224, 59, 1),
        (862, 176, 74, 1),
    ]:
        tower(a, 354, width, height, style, green, mid, True)
    # Stepped masonry buildings.
    for a, b, wid in [(201, 236, 61), (410, 157, 54), (596, 114, 61), (743, 178, 67)]:
        line([(a + wid / 2, b), (a + wid / 2, b - 41)], green, 2)
        for i in range(4):
            tower(
                a + wid * (3 - i) * 0.1,
                b + 27 * (i + 1),
                wid * (0.4 + 0.2 * i),
                30,
                0,
                green,
                mid,
            )
        tower(a, 355, wid, 355 - b - 94, 1, green, mid)
    for i in range(22):
        a = 65 + i * 39
        tower(
            a,
            360,
            rng.randrange(37, 66),
            rng.randrange(29, 115) * min(a / 320, 1),
            i % 3,
            green,
            mid,
            i % 3 == 0,
        )
    # Quay and broken reflections.
    for k in range(4):
        line([(63 - 8 * k, 359 + 3 * k), (959, 359 + 3 * k)], green, 2)
    for i in range(570):
        a = rng.randrange(25, 950)
        b = rng.randrange(371, 433)
        line(
            [(a, b), (min(959, a + rng.randrange(3, 65)), b)],
            rng.choice([mid, green, mid, mist]),
        )
    for a, b in [(113, 395), (342, 416)]:
        poly([(a, b), (a + 46, b), (a + 39, b + 6), (a + 7, b + 6)], green)
        poly([(a + 13, b), (a + 18, b - 9), (a + 33, b - 9), (a + 33, b)], bg)
        line([(a + 26, b - 9), (a + 26, b - 18)], green, 2)


def seal(d, cx, cy, radius, colors):
    bg, ink, green, mid, mist, accent = colors

    def ring(f, col, weight=1, fill=None):
        r = radius * f
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill, col, width=weight)

    ring(1.01, bg, 1, bg)
    for j in range(14):
        pts = []
        for i in range(1441):
            t = tau * i / 1440
            r = radius * (
                0.871 + 0.09 * sin(28 * t + tau * j / 14) + 0.032 * sin(14 * t)
            )
            pts.append((cx + r * cos(t), cy + r * sin(t)))
        d.line(pts, green, 1)
    ring(0.788, green, 3, bg)
    ring(0.757, green)
    ring(0.72, mid)
    for i in range(144):
        t = tau * i / 144
        d.line(
            [
                (cx + radius * r * cos(t), cy + radius * r * sin(t))
                for r in (0.731, 0.754)
            ],
            green,
        )
    label(d, cx, cy - radius * 0.387, "W S S", round(radius * 0.145), green, MONO, "mm")
    label(
        d,
        cx - radius * 0.020,
        cy - radius * 0.051,
        "100",
        round(radius * 0.71),
        green,
        SERIF,
        "mm",
        1,
    )
    label(
        d,
        cx,
        cy + radius * 0.351,
        "SKILLS",
        round(radius * 0.142),
        ink,
        MONO,
        "mm",
        round(radius * 0.024),
    )


def base(colors):
    bg, ink, green, mid, mist, accent = colors
    im, d = panel(1800, 540, bg)
    d.line((36, 26, 1764, 26), green, 3)
    d.line((36, 34, 1764, 34), green, 1)
    d.line((36, 468, 1764, 468), green, 2)
    d.line((36, 515, 1764, 515), green, 3)
    city(d, 777, 39, 970, 423, colors)
    mark(d, 62, 68, 60, green)
    label(d, 148, 88, "WSS    /    FINANCIAL TOOLS", 27, green, MONO, spacing=2)
    label(d, 47, 221, "Wall Street", 181, ink, SERIF, spacing=-6)
    label(d, 43, 376, "Skills", 192, green, ITALIC, spacing=-5)
    seal(d, 1538, 248, 193, colors)
    label(d, 57, 491, "CLAUDE CODE   +   CODEX", 25, ink, MONO, spacing=2)
    label(d, 1741, 491, "PYTHON   /   8 DISCIPLINES", 25, ink, MONO, "rm", 2)
    return im


def social():
    bg, ink, green, mid, mist, accent = PAPER
    im, d = panel(1280, 640, bg)
    for y, weight in [(27, 3), (34, 1), (550, 2), (606, 3)]:
        d.line((29, y, 1251, y), green, weight)
    mark(d, 54, 78, 69, green)
    label(d, 142, 100, "WSS   /   FINANCE", 29, green, MONO, spacing=2)
    city(d, 449, 189, 801, 358, PAPER)
    label(d, 44, 222, "Wall Street", 148, ink, SERIF, spacing=-5)
    label(d, 41, 374, "Skills", 171, green, ITALIC, spacing=-5)
    seal(d, 1030, 257, 195, PAPER)
    label(d, 55, 496, "Finance tools in Python", 32, ink, 600)
    label(d, 53, 578, "CLAUDE CODE   +   CODEX", 27, ink, MONO, spacing=1)
    label(d, 1227, 578, "NO API KEYS", 27, ink, MONO, "rm", 1)
    im.save(OUT / "social.png", optimize=True)


def animate(colors, name):
    bg, ink, green, mid, mist, accent = colors
    with (ROOT / "examples/prices.csv").open(encoding="utf8") as file:
        series = [float(row["close"]) for row in csv.DictReader(file)]
    pts = [(505 + 23 * i, 424 - 4.9 * (v - min(series))) for i, v in enumerate(series)]
    art = base(colors)
    d = ImageDraw.Draw(art)
    for i in range(12):
        d.line((505 + 23 * i, 438, 505 + 23 * i, 443), mid, 2)
    d.line(pts, mid, 3)
    frames = []
    for i in range(52):
        im = art.copy()
        d = ImageDraw.Draw(im)
        # A single sweep of the twelve example closes, then a quiet hold.
        u = min(i / 42, 1)
        t = (1 - cos(u * 3.14159265)) * 0.5 * (len(pts) - 1)
        k = min(int(t), len(pts) - 2)
        a, b = pts[k : k + 2]
        x, y = (a[j] + (b[j] - a[j]) * (t - k) for j in (0, 1))
        d.line(pts[: k + 1] + [(x, y)], green, 5, joint="curve")
        r = 6 + 3 * sin((i - 42) * 0.35) if i >= 42 else 6
        d.ellipse((x - r, y - r, x + r, y + r), accent)
        if i >= 40:
            label(d, 769, 311, f"{series[-1]:.0f}", 26, green, MONO, "mm")
        frames.append(im)
    gif(frames, [70] * 51 + [2830], name, 96)


if __name__ == "__main__":
    social()
    animate(PAPER, "cover.gif")
    animate(NIGHT, "cover-dark.gif")
