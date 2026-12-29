"""Drawing utilities for the README. No skills depend on this module."""

import json
import os
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets"
FONTS = Path(os.environ.get("WSS_FONTS", Path.home() / ".cache" / "wss-fonts"))
MONO = "IBMPlexMono-Medium.ttf"
SERIF = "DMSerifDisplay-Regular.ttf"
ITALIC = "DMSerifDisplay-Italic.ttf"
SANS = "DMSans[opsz,wght].ttf"
OUT.mkdir(exist_ok=True)


@lru_cache(None)
def font(size, face):
    f = ImageFont.truetype(str(FONTS / (SANS if isinstance(face, int) else face)), size)
    if isinstance(face, int):
        f.set_variation_by_axes([min(40, max(9, size // 3)), face])
    return f


def label(d, x, y, value, size, color, face=600, anchor="lm", spacing=0):
    f = font(size, face)
    if not spacing:
        d.text((x, y), value, color, font=f, anchor=anchor)
        return
    advances = [f.getlength(ch) + spacing for ch in value]
    x -= (sum(advances) - spacing) * {"l": 0, "m": 0.5, "r": 1}[anchor[0]]
    for ch, advance in zip(value, advances):
        d.text((x, y), ch, color, font=f, anchor="l" + anchor[1])
        x += advance


def mark(d, x, y, w, ink):
    """Three stepped ribbons, inspired by the cross section of a W."""
    for i in range(3):
        x0 = x + w * i * 0.28
        y0 = y + w * (0.055 * (2 - i))
        d.polygon(
            [
                (x0, y0),
                (x0 + 0.21 * w, y0),
                (x0 + 0.415 * w, y0 + 0.51 * w),
                (x0 + 0.21 * w, y0 + 0.51 * w),
            ],
            fill=ink,
        )


def panel(width, height, color):
    im = Image.new("RGB", (width, height), color)
    return im, ImageDraw.Draw(im)


def run(*args):
    raw = subprocess.check_output([sys.executable, "-B", "wss.py", *args], cwd=ROOT)
    return json.loads(raw)


def calculate(skill):
    path = ROOT / "skills" / skill / "examples" / "input.json"
    return {
        "inputs": json.loads(path.read_text("utf8")),
        "result": run("run", skill, str(path)),
    }


def gif(frames, times, name, colors=128):
    """Use one palette across frames to prevent shimmer on the stationary type."""
    palette = frames[0].quantize(colors=colors)
    indexed = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in frames]
    indexed[0].save(
        OUT / name,
        save_all=True,
        append_images=indexed[1:],
        loop=0,
        duration=times,
        optimize=True,
        disposal=1,
    )
