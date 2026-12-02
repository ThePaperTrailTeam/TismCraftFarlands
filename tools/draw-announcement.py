"""Draw a release announcement banner in the voxel style of draw-art.py.

Usage: python3 tools/draw-announcement.py <out.png> <headline> [<line> ...]

The banner shows the pack name, the headline (for example "UPDATE 1.2.2")
and up to four lines. The font has the letters A to Z, the digits and
some punctuation. Only the standard library.
"""
import importlib.util
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("art", HERE / "draw-art.py")
art = importlib.util.module_from_spec(spec)
spec.loader.exec_module(art)

# A 5 x 7 pixel font. Each glyph is 7 rows of 5 characters.
FONT = {
    "A": ".###." "#...#" "#...#" "#####" "#...#" "#...#" "#...#",
    "B": "####.#...##...#####.#...##...#####.",
    "C": ".###.#...##....#....#....#...#.###.",
    "D": "####.#...##...##...##...##...#####.",
    "E": "######....#....####.#....#....#####",
    "F": "######....#....####.#....#....#....",
    "G": ".###.#...##....#.####...##...#.####",
    "H": "#...##...##...#######...##...##...#",
    "I": ".###...#....#....#....#....#...###.",
    "J": "..###" "...#." "...#." "...#." "...#." "#..#." ".##..",
    "K": "#...##..#.#.#..##...#.#..#..#.#...#",
    "L": "#....#....#....#....#....#....#####",
    "M": "#...###.###.#.##.#.##...##...##...#",
    "N": "#...###..##.#.##..###...##...##...#",
    "O": ".###.#...##...##...##...##...#.###.",
    "P": "####.#...##...#####.#....#....#....",
    "Q": ".###.#...##...##...##.#.##..#..##.#",
    "R": "####.#...##...#####.#.#..#..#.#...#",
    "S": ".####.....#.....###.....#....#####.",
    "T": "#####..#....#....#....#....#....#..",
    "U": "#...##...##...##...##...##...#.###.",
    "V": "#...##...##...##...##...#.#.#...#..",
    "W": "#...##...##...##.#.##.#.##.#..#.#..",
    "X": "#...##...#.#.#...#...#.#.#...##...#",
    "Y": "#...##...#.#.#...#....#....#....#..",
    "Z": "#####....#...#...#...#...#....#####",
    "0": ".###.#...##..###.#.###..##...#.###.",
    "1": "..#...##....#....#....#....#...###.",
    "2": ".###.#...#....#...#...#...#...#####",
    "3": "####.....#....#.###.....#....#####.",
    "4": "...#...##..#.#.#..#.#####...#....#.",
    "5": "######....####.....#....#....#####.",
    "6": ".###.#....#....####.#...##...#.###.",
    "7": "#####....#...#...#...#....#....#...",
    "8": ".###.#...##...#.###.#...##...#.###.",
    "9": ".###.#...##...#.####....#....#.###.",
    ".": "..............................##...",
    "'": "..#....#...#.......................",
    ":": ".......##...##........##...##......",
    "-": "....." "....." "....." ".###." "....." "....." ".....",
    "!": "..#....#....#....#....#.........#..",
    " ": "." * 35,
}

GOLD = (255, 214, 102, 255)
WHITE = (250, 246, 236, 255)
SKY = (196, 228, 255, 255)
SHADOW = (24, 18, 44, 255)


def text(cv, x, y, s, scale, color):
    """Draw `s` with its top left corner at (x, y) and a drop shadow."""
    for dx, dy, c in ((scale, scale, SHADOW), (0, 0, color)):
        cx = x + dx
        for ch in s.upper():
            for i, v in enumerate(FONT[ch]):
                if v == "#":
                    gx, gy = i % 5, i // 5
                    for py in range(scale):
                        for px in range(scale):
                            cv.put(cx + gx * scale + px, y + dy + gy * scale + py, c)
            cx += 6 * scale


def width(s, scale):
    return len(s) * 6 * scale - scale


def main():
    if len(sys.argv) < 3 or len(sys.argv) > 7:
        sys.exit(__doc__)
    out, headline, lines = sys.argv[1], sys.argv[2], sys.argv[3:]
    bad = [k for k, v in FONT.items() if len(v) != 35]
    if bad:
        sys.exit(f"These glyphs do not have 35 pixels: {bad}")
    for ch in "".join(sys.argv[2:]).upper():
        if ch not in FONT:
            sys.exit(f"The font has no glyph for {ch!r}")
    # 400 x 200 drawn, 1600 x 800 written
    w, h = 400, 200
    cv = art.Canvas(w, h)
    cv.img = art.scene(w, h, 332, 74, 9, 5, 7, (372, 34), 16)
    # Darken the left side so that the text stands out.
    for y in range(h):
        for x in range(272):
            f = 0.5 if x < 240 else 0.5 + 0.5 * (x - 240) / 32
            cv.img[y][x] = art.shade(cv.img[y][x], f)
    text(cv, 16, 18, "TC'S FARLANDS", 3, WHITE)
    text(cv, 16, 50, headline, 2, GOLD)
    y = 82
    for line in lines:
        text(cv, 16, y, "-", 2, GOLD)
        text(cv, 32, y, line, 2, SKY)
        y += 22
    text(cv, 16, h - 16, "TISMCRAFT SERVER", 1, (200, 190, 220, 255))
    art.png(out, cv.img, 4)


if __name__ == "__main__":
    main()
