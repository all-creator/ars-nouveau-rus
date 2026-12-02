#!/usr/bin/env python3
"""Рисует иконку ресурспака (пиксель-арт 32×32) без сторонних библиотек.

  tools/make_icon.py            → pack/pack.png (256×256) и dist/icon-512.png (для Modrinth)
"""
import math
import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
N = 32


def hexc(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)


C = {k: hexc(v) for k, v in {
    "bg_in": "#3a1a5c", "bg_out": "#0f0619",
    "outline": "#1a0b2b",
    "cover": "#7434b0", "cover_hi": "#9150cf", "cover_lo": "#55228a",
    "spine": "#3f1868", "spine_hi": "#5a2690",
    "page": "#f1e6c8", "page_lo": "#cdbd94",
    "gold": "#f4c64f", "gold_lo": "#b5832a", "gold_hi": "#fff0a8",
    "rune": "#7fe8ff", "rune_hi": "#e6fbff",
    "white": "#f4f4f4", "blue": "#2a5bd7", "red": "#d8312b", "pole": "#8a6a3a",
    "spark": "#ffe7a0", "spark2": "#a8f0ff",
}.items()}

img = [[None] * N for _ in range(N)]


def px(x, y, c):
    if 0 <= x < N and 0 <= y < N:
        img[y][x] = c


def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            px(x, y, c)


# фон: радиальный градиент
for y in range(N):
    for x in range(N):
        d = min(1.0, math.hypot(x - 14.5, y - 16.5) / 20)
        a, b = C["bg_in"], C["bg_out"]
        img[y][x] = tuple(round(a[i] + (b[i] - a[i]) * d) for i in range(3)) + (255,)

# искры
for x, y, c in [(2, 4, "spark"), (27, 22, "spark2"), (3, 25, "spark2"), (28, 13, "spark"),
                (25, 28, "spark"), (6, 2, "spark2")]:
    px(x, y, C[c])
for x, y in [(27, 21), (27, 23), (26, 22), (28, 22)]:
    px(x, y, C["spark2"])  # крестик-звёздочка

# книга: обложка x 5..21, y 7..28; страницы справа и снизу
BX0, BY0, BX1, BY1 = 5, 7, 21, 27
rect(BX0 - 1, BY0 - 1, BX1 + 2, BY1 + 2, C["outline"])      # контур
rect(BX0 + 2, BY1 + 1, BX1 + 1, BY1 + 1, C["page"])          # срез страниц снизу
rect(BX1 + 1, BY0 + 1, BX1 + 1, BY1 + 1, C["page"])          # срез страниц справа
for x in range(BX0 + 3, BX1 + 1, 2):
    px(x, BY1 + 1, C["page_lo"])
for y in range(BY0 + 2, BY1 + 1, 2):
    px(BX1 + 1, y, C["page_lo"])
rect(BX0, BY0, BX1, BY1, C["cover"])
rect(BX0, BY0, BX0 + 2, BY1 + 1, C["spine"])                 # корешок
rect(BX0 + 1, BY0, BX0 + 1, BY1 + 1, C["spine_hi"])
for y in (BY0 + 3, BY1 - 3):                                  # золотые бинты на корешке
    rect(BX0, y, BX0 + 2, y, C["gold_lo"])
    px(BX0 + 1, y, C["gold"])
rect(BX0 + 3, BY0, BX1, BY0, C["cover_hi"])                   # блик сверху
rect(BX1, BY0, BX1, BY1, C["cover_lo"])                       # тень справа
rect(BX0 + 3, BY1, BX1, BY1, C["cover_lo"])

# золотые уголки
for cx, cy, sx, sy in [(BX0 + 3, BY0, 1, 1), (BX1, BY0, -1, 1), (BX0 + 3, BY1, 1, -1), (BX1, BY1, -1, -1)]:
    px(cx, cy, C["gold_hi"])
    px(cx + sx, cy, C["gold"]); px(cx + 2 * sx, cy, C["gold_lo"])
    px(cx, cy + sy, C["gold"]); px(cx, cy + 2 * sy, C["gold_lo"])
    px(cx + sx, cy + sy, C["gold_lo"])

# эмблема: золотое кольцо с руной-звездой
EX, EY = 13.5, 17.0
for y in range(N):
    for x in range(N):
        r = math.hypot(x - EX, y - EY)
        if 3.6 <= r < 4.7 and BX0 + 3 <= x <= BX1 - 1:
            px(x, y, C["gold"] if (x + y) % 3 else C["gold_lo"])
for x, y in [(13, 14), (14, 14), (13, 20), (14, 20), (11, 17), (16, 17),
             (13, 15), (14, 15), (13, 19), (14, 19), (12, 17), (15, 17)]:
    px(x, y, C["rune"])
rect(12, 16, 15, 18, C["rune"])
rect(13, 16, 14, 18, C["rune_hi"])

# флажок-триколор с древком в правом верхнем углу
FX0, FY0, FX1, FY1 = 20, 2, 29, 7
rect(FX0 - 1, FY0 - 1, FX1 + 1, FY1 + 1, C["outline"])
rect(FX0, FY0, FX1, FY0 + 1, C["white"])
rect(FX0, FY0 + 2, FX1, FY0 + 3, C["blue"])
rect(FX0, FY0 + 4, FX1, FY1, C["red"])
rect(FX0 - 2, FY0 - 1, FX0 - 2, FY1 + 4, C["outline"])
rect(FX0 - 1, FY0, FX0 - 1, FY1 + 3, C["pole"])
px(FX0 - 1, FY0 - 1, C["gold"])


def save(path, scale):
    w = N * scale
    raw = bytearray()
    for y in range(w):
        raw.append(0)
        for x in range(w):
            raw.extend(img[y // scale][x // scale])

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

    data = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, w, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    print(f"{path.relative_to(ROOT)}  {w}×{w}")


if __name__ == "__main__":
    save(ROOT / "pack" / "pack.png", 8)
    save(ROOT / "dist" / "icon-512.png", 16)
