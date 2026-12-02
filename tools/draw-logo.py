"""Draw the title screen logo of TC's Farlands with a real font.

Usage: uvx --with pillow python tools/draw-logo.py <font.ttf> <out folder>

Writes minecraft.png (1024 x 256, the logo in the top 176 rows) and
edition.png (512 x 64, a line under the logo). These are the sizes of the
vanilla textures. Use Cinzel (SIL Open Font License) from Google Fonts.
The PNGs go in assets/menu/, and pack/build-pack.py puts them in the title
screen resource pack. This script needs Pillow, so run it with uvx.
"""
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

GOLD_TOP, GOLD_LOW = (255, 236, 170), (214, 132, 48)
OUTLINE = (40, 26, 52)


def fit_font(path, text, width, height, weight):
    """The largest font size that fits `text` in width x height."""
    size = height
    while size > 8:
        font = ImageFont.truetype(path, size)
        try:
            font.set_variation_by_axes([weight])
        except (OSError, AttributeError):
            pass
        box = font.getbbox(text, stroke_width=max(2, size // 14))
        if box[2] - box[0] <= width and box[3] - box[1] <= height:
            return font
        size -= 2
    return ImageFont.truetype(path, 8)


def golden_text(size, text, font, area):
    """RGBA image of `text` with a gold gradient, an outline and a shadow."""
    w, h = size
    stroke = max(2, font.size // 14)
    box = font.getbbox(text, stroke_width=stroke)
    x = (w - (box[2] - box[0])) // 2 - box[0]
    y = area[0] + (area[1] - (box[3] - box[1])) // 2 - box[1]

    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).text((x, y), text, font=font, fill=255)
    outline = Image.new("L", size, 0)
    ImageDraw.Draw(outline).text((x, y), text, font=font, fill=255,
                                 stroke_width=stroke, stroke_fill=255)

    gradient = Image.new("RGBA", size)
    top, bottom = y + box[1], y + box[3]
    for row in range(h):
        t = min(1.0, max(0.0, (row - top) / max(1, bottom - top)))
        c = tuple(int(GOLD_TOP[i] + (GOLD_LOW[i] - GOLD_TOP[i]) * t) for i in range(3))
        ImageDraw.Draw(gradient).line([(0, row), (w, row)], fill=c + (255,))

    out = Image.new("RGBA", size, (0, 0, 0, 0))
    shadow = Image.new("RGBA", size, (0, 0, 0, 0))
    shadow.putalpha(outline.filter(ImageFilter.GaussianBlur(stroke * 1.5)).point(lambda v: v * 0.7))
    out.alpha_composite(shadow, (stroke, stroke * 2))
    edge = Image.new("RGBA", size, OUTLINE + (255,))
    edge.putalpha(outline)
    out.alpha_composite(edge)
    gradient.putalpha(mask)
    out.alpha_composite(gradient)
    return out


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    font_path, out = sys.argv[1], pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    title = "TC's Farlands"
    font = fit_font(font_path, title, 980, 150, 800)
    golden_text((1024, 256), title, font, (8, 168)).save(out / "minecraft.png")
    line = "BEYOND THE HORIZON"
    small = fit_font(font_path, line, 480, 40, 600)
    golden_text((512, 64), line, small, (4, 52)).save(out / "edition.png")


if __name__ == "__main__":
    main()
