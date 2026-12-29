"""Navigation graphics are rendered at 3x. The links live in Markdown."""

from PIL import Image, ImageDraw

from draw import OUT, label

LINKS = (
    ("start", "Run it now"),
    ("browse", "100 skills"),
    ("claude", "Claude Code"),
    ("codex", "Codex"),
    ("zip", "Download ZIP"),
    ("follow", "@Nekt_0"),
)


def navigation(out=OUT, ink="#103f34", bg="#e2eee5", active="#006848", text="#ffffff"):
    for index, (name, value) in enumerate(LINKS):
        paper, fg = (active, text) if index == 0 else (bg, ink)
        im = Image.new("RGBA", (435, 132))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 6, 434, 125), radius=9, fill=paper)
        x, y = 40, 66
        if index == 0:
            d.polygon([(x, y - 22), (x + 36, y), (x, y + 22)], fg)
        elif index == 1:
            for i in (0, 24):
                for j in (-21, 3):
                    d.rectangle(
                        (x + i, y + j, x + i + 16, y + j + 16), outline=fg, width=4
                    )
        elif index == 2:
            for k in (0, 16):
                d.line([(x + k, y + 12), (x + k + 17, y - 12)], fg, 6)
            d.line((x + 41, y - 15, x + 41, y + 15), fg, 5)
        elif index == 3:
            d.line([(x, y - 18), (x + 19, y), (x, y + 18)], fg, 6)
            d.line((x + 23, y + 15, x + 45, y + 15), fg, 6)
        elif index == 4:
            d.line((x + 18, y - 24, x + 18, y + 9), fg, 5)
            d.line([(x + 3, y - 6), (x + 18, y + 9), (x + 33, y - 6)], fg, 5)
            d.line((x - 1, y + 20, x + 37, y + 20), fg, 5)
        else:
            d.line(
                [
                    (x, y - 20),
                    (x + 10, y - 20),
                    (x + 40, y + 20),
                    (x + 30, y + 20),
                    (x, y - 20),
                ],
                fg,
                4,
            )
            d.line((x, y + 20, x + 40, y - 20), fg, 4)
        label(d, 104, y, value, 42, fg, 690)
        im.save(out / (name + ".png"), optimize=True)


if __name__ == "__main__":
    navigation()
