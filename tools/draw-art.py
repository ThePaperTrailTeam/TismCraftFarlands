"""Draw the TismCraft: Farlands icon and banner in a voxel style.

Usage: python3 tools/draw-art.py <folder>

Writes icon-512.png, icon-64.png and banner.png. Only the standard library.
"""
import math
import pathlib
import struct
import sys
import zlib


def png(path, img, scale):
    h, w = len(img), len(img[0])
    raw = bytearray()
    for y in range(h * scale):
        raw.append(0)
        row = img[y // scale]
        for x in range(w * scale):
            raw.extend(row[x // scale])

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    pathlib.Path(path).write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", w * scale, h * scale, 8, 6, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (255,)


def shade(c, f):
    return tuple(max(0, min(255, int(v * f))) for v in c[:3]) + (255,)


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.img = [[(0, 0, 0, 255)] * w for _ in range(h)]

    def put(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.img[y][x] = c

    def sky(self, top, mid, low):
        for y in range(self.h):
            t = y / (self.h - 1)
            c = lerp(top, mid, t / 0.6) if t < 0.6 else lerp(mid, low, (t - 0.6) / 0.4)
            for x in range(self.w):
                self.img[y][x] = c

    def sun(self, cx, cy, r, c):
        for y in range(cy - r - 3, cy + r + 4):
            for x in range(cx - r - 3, cx + r + 4):
                d = math.hypot(x - cx, y - cy)
                if d <= r:
                    self.put(x, y, c)
                elif d <= r + 3 and 0 <= y < self.h and 0 <= x < self.w:
                    self.img[y][x] = lerp(self.img[y][x], c, 0.35)

    def ridge(self, base, amp, step, color, seed, haze=0.0, snow=False):
        """A blocky mountain line: columns `step` pixels wide."""
        for x0 in range(0, self.w, step):
            n = (math.sin((x0 + seed) * 0.045) + 0.6 * math.sin((x0 + seed * 3) * 0.11)
                 + 0.3 * math.sin((x0 + seed * 7) * 0.23))
            top = int(base - amp * (n + 1.9) / 3.8)
            for x in range(x0, min(x0 + step, self.w)):
                for y in range(top, self.h):
                    c = (236, 232, 240, 255) if snow and y < top + 2 else color
                    if haze:
                        c = lerp(c, self.img[min(self.h - 1, max(0, y))][x], haze)
                    self.put(x, y, c)

    def poly(self, pts, col):
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        for y in range(int(min(ys)) - 1, int(max(ys)) + 2):
            for x in range(int(min(xs)) - 1, int(max(xs)) + 2):
                if inside(x + 0.5, y + 0.5, pts):
                    self.put(x, y, col)


def inside(px, py, poly):
    n = len(poly)
    c = False
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > py) != (y2 > py):
            if px < x1 + (py - y1) * (x2 - x1) / (y2 - y1):
                c = not c
    return c


GRASS, DIRT, STONE = (98, 178, 64), (128, 90, 62), (122, 122, 132)
SNOW, SAND, WATER = (238, 242, 248), (222, 204, 148), (62, 126, 214)
LOG, LEAF, LAVA = (100, 74, 46), (48, 132, 56), (240, 120, 30)


def island(cv, ox, oy, hw, hh, ch, n=7):
    """A floating island of isometric cubes. Top left of the grid is (ox, oy)."""
    def cube(gx, gy, z, top, side=None):
        side = side or top
        x = ox + (gx - gy) * hw
        y = oy + (gx + gy) * hh - z * ch
        cv.poly([(x - hw, y + hh), (x, y + 2 * hh), (x, y + 2 * hh + ch), (x - hw, y + hh + ch)], shade(side, 0.78))
        cv.poly([(x, y + 2 * hh), (x + hw, y + hh), (x + hw, y + hh + ch), (x, y + 2 * hh + ch)], shade(side, 0.6))
        cv.poly([(x, y), (x + hw, y + hh), (x, y + 2 * hh), (x - hw, y + hh)], shade(top, 1.0))

    height = {(0, 0): 6, (1, 0): 5, (0, 1): 5, (2, 0): 4, (1, 1): 4, (0, 2): 3,
              (3, 0): 3, (2, 1): 3, (1, 2): 2, (0, 3): 2, (4, 0): 2, (3, 1): 2,
              (2, 2): 1, (1, 3): 1, (5, 0): 1, (0, 4): 1}
    water = {(5, 5), (6, 5), (5, 6), (6, 6), (4, 6), (6, 4)}
    sand = {(4, 5), (5, 4), (3, 6), (4, 4), (6, 3), (3, 5)}
    trees = {(4, 2): 1, (2, 5): 1, (6, 1): 1}
    for _, gx, gy in sorted((gx + gy, gx, gy) for gx in range(n) for gy in range(n)):
        depth = 1 + ((gx * 3 + gy * 5) % 3 if gx + gy >= n - 1 else 0)
        for z in range(-depth, 0):
            cube(gx, gy, z, DIRT, STONE if z < -1 else DIRT)
        if (gx, gy) in water:
            cube(gx, gy, 0, WATER)
            continue
        top = height.get((gx, gy), 0)
        for z in range(top + 1):
            if z == top:
                if top >= 5:
                    cube(gx, gy, z, SNOW, STONE)
                elif top >= 2:
                    cube(gx, gy, z, STONE)
                elif (gx, gy) in sand:
                    cube(gx, gy, z, SAND)
                else:
                    cube(gx, gy, z, GRASS, DIRT)
            else:
                cube(gx, gy, z, STONE if top >= 2 else DIRT)
        if (gx, gy) in trees:
            h = trees[(gx, gy)]
            for z in range(1, h + 1):
                cube(gx, gy, z + top, LOG)
            cube(gx, gy, h + 1 + top, LEAF)


def scene(w, h, ox, oy, hw, hh, ch, sun_xy, sun_r):
    cv = Canvas(w, h)
    cv.sky((44, 40, 92), (232, 120, 96), (252, 196, 120))
    cv.sun(sun_xy[0], sun_xy[1], sun_r, (255, 236, 170, 255))
    cv.ridge(int(h * 0.78), h * 0.30, max(2, w // 64), (120, 92, 140, 255), 11, haze=0.55, snow=True)
    cv.ridge(int(h * 0.88), h * 0.26, max(2, w // 48), (86, 70, 112, 255), 37, haze=0.3)
    cv.ridge(int(h * 1.00), h * 0.18, max(2, w // 40), (58, 50, 84, 255), 71)
    island(cv, ox, oy, hw, hh, ch)
    return cv.img


def main():
    out = pathlib.Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    # Icon: 128 x 128 drawn, 512 x 512 written
    icon = scene(128, 128, 64, 46, 8, 4, 6, (28, 30), 13)
    png(out / "icon-512.png", icon, 4)
    png(out / "icon-256.png", icon, 2)
    small = scene(64, 64, 32, 23, 4, 2, 3, (14, 15), 6)
    png(out / "icon-64.png", small, 1)
    # Banner: 380 x 120 drawn, 1520 x 480 written
    banner = scene(380, 120, 190, 42, 8, 4, 6, (300, 38), 16)
    png(out / "banner.png", banner, 4)


if __name__ == "__main__":
    main()
