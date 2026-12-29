"""Animate the fills calculated from the book-sweep input file."""

from math import cos, pi

from PIL import Image

from draw import MONO, OUT, calculate, label, mark, panel

DARK = "#0b211e"
TEXT = "#fffae9"
MINT = "#80efbd"
MUTED = "#afc6bc"
GRID = "#28453d"
GOLD = "#ffc382"


def ease(u):
    return (1 - cos(pi * min(max(u, 0), 1))) / 2


def render(t, sample, small=False):
    order, result = sample["inputs"], sample["result"]
    prices = order["prices"]
    sizes = order["sizes"]
    quantity = order["quantity"]
    limit = order["limit"]
    assert len(sizes) == 3 and prices[1] <= limit < prices[2]
    n1, n2 = result["level_fills"]
    fills = [round(n1 * ease((t - 0.95) / 1.35)), round(n2 * ease((t - 2.60) / 1.6)), 0]
    filled = sum(fills)
    avg = sum(n * p for n, p in zip(fills, prices)) / filled if filled else None
    done = t >= 4.65
    if small:
        im, d = panel(900, 616, DARK)
        mark(d, 37, 34, 48, MINT)
        label(d, 112, 48, "BOOK SWEEP", 31, TEXT, MONO)
        label(d, 865, 48, "LIMIT BUY", 30, MUTED, MONO, "rm")
        d.line((36, 92, 865, 92), GRID, 3)
        label(d, 36, 144, f"Buy {quantity} units", 49, TEXT, 630)
        label(d, 865, 144, f"Limit {limit:.2f}", 42, GOLD, MONO, "rm")
        for i, (p, size, moved) in enumerate(zip(prices, sizes, fills)):
            y = 235 + i * 70
            col = GOLD if i == 2 and done else MUTED if i == 2 else MINT
            label(d, 36, y, f"{p:.2f}", 47, col if i == 2 else TEXT, MONO)
            d.rectangle((226, y - 15, 713, y + 15), GRID)
            width = round((size - moved) * 487 / max(sizes))
            if width:
                d.rectangle((226, y - 15, 225 + width, y + 15), col)
            label(d, 865, y, str(size - moved), 46, col, MONO, "rm")
        d.line((35, 432, 865, 432), GRID, 3)
        label(d, 36, 490, f"{filled} filled", 55, MINT, 670)
        label(
            d,
            865,
            490,
            "Avg  " + (f"{avg:.2f}" if avg is not None else "—"),
            46,
            TEXT,
            MONO,
            "rm",
        )
        note = f"{prices[2]:.2f} above limit" if done else "Taking asks in order"
        label(d, 36, 569, note, 37, GOLD if done else MUTED, 540)
        label(
            d,
            865,
            569,
            f"{quantity - filled} unfilled",
            37,
            GOLD if done else MUTED,
            540,
            "rm",
        )
        return im
    im, d = panel(1440, 558, DARK)
    mark(d, 49, 40, 54, MINT)
    label(d, 129, 57, "BOOK SWEEP", 32, TEXT, MONO, spacing=2)
    label(d, 1390, 57, "LIMIT BUY  /  3 ASK LEVELS", 28, MUTED, MONO, "rm")
    d.line((49, 104, 1390, 104), GRID, 2)
    label(d, 48, 165, f"Buy {quantity} units", 51, TEXT, 650)
    label(d, 813, 165, f"Limit  {limit:.2f}", 40, GOLD, MONO, "rm")
    d.line((866, 149, 866, 431), GRID, 2)
    for i, (price, size, moved) in enumerate(zip(prices, sizes, fills)):
        y = 257 + 72 * i
        col = GOLD if i == 2 and done else MUTED if i == 2 else MINT
        label(d, 52, y, f"{price:.2f}", 44, col if i == 2 else TEXT, MONO)
        d.rectangle((239, y - 17, 680, y + 17), GRID)
        width = round((size - moved) * 440 / max(sizes))
        if width:
            d.rectangle((239, y - 17, 238 + width, y + 17), col)
        if i == 2 and done:
            for x in range(240, 650, 15):
                d.line((x, y + 17, x + 29, y - 17), DARK, 4)
        label(d, 810, y, f"{size - moved}", 44, col, MONO, "rm")
    label(d, 938, 166, "FILLED", 30, MUTED, MONO, spacing=2)
    label(d, 936, 279, str(filled), 148, MINT, 700)
    label(d, 1389, 301, f"/ {quantity}", 48, MUTED, MONO, "rm")
    label(d, 938, 406, "Avg price", 36, TEXT, 500)
    label(d, 1392, 406, f"{avg:.2f}" if avg is not None else "—", 44, TEXT, MONO, "rm")
    d.line((49, 469, 1390, 469), GRID, 2)
    if done:
        status = f"{prices[2]:.2f} exceeds the {limit:.2f} limit"
    elif filled == n1 + n2:
        status = "Checking the next ask"
    elif filled >= n1:
        status = f"Next ask  /  {n2:.0f} at {prices[1]:.2f}"
    else:
        status = f"Best ask  /  {n1:.0f} at {prices[0]:.2f}"
    label(d, 50, 513, status, 35, GOLD if done else TEXT, 550)
    label(
        d,
        1390,
        513,
        f"{quantity - filled} unfilled",
        35,
        GOLD if done else MUTED,
        600,
        "rm",
    )
    return im


def make(small=False):
    data = calculate("book-sweep")
    assert data["result"]["average"] == 99.12
    # Hold the initial quote, then let both levels trade. Pause on the partial fill.
    frames = [render(i / 20, data, small) for i in range(95)]
    palette = frames[-1].quantize(colors=160)
    first = frames[0]
    frames += [Image.blend(frames[-1], first, ease(i / 10)) for i in range(1, 10)]
    indexed = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in frames]
    indexed[0].save(
        OUT / ("sweep-small.gif" if small else "sweep.gif"),
        save_all=True,
        append_images=indexed[1:],
        duration=[50] * 94 + [3030] + [50] * 9,
        loop=0,
        disposal=1,
        optimize=True,
    )


if __name__ == "__main__":
    make()
    make(True)
