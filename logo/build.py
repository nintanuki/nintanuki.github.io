"""Builds the logo: an NES-shaped cart drawn here, plus the PixelLab tail.

python build.py  -> logo-72.png and logo-576.png

The cart is drawn on a 64px grid and placed at (4, 4) on a 72px canvas.
The tail (tail-round-raw-72.png, from PixelLab) is clipped to a true circle
so the logo's outer edge is round.
"""
import math, sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
N = 64
K = (0x1F, 0x1D, 0x1C)   # outline black
C = (0x3A, 0x3A, 0x38)   # charcoal
D = (0x55, 0x55, 0x52)   # grip shadow
G = (0x6F, 0x6F, 0x6C)   # cartridge grey
L = (0x84, 0x84, 0x80)   # highlight
W = (0xC8, 0xC6, 0xC2)   # label cream
Y = (0xC9, 0xA2, 0x4A)   # famicom gold
R = (0x9E, 0x2A, 0x2B)   # famicom red

px = [[None] * N for _ in range(N)]

def put(x, y, c):
    if 0 <= x < N and 0 <= y < N:
        px[y][x] = c

def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            put(x, y, c)

# ---- body: wide top, narrower bottom, like an NES cart ----
X0, X1, Y0, Y1 = 12, 51, 6, 52
STEP = 44                      # where the bottom narrows
rect(X0, Y0, X1, STEP - 1, K)
rect(X0 + 2, STEP - 1, X1 - 2, Y1, K)
rect(X0 + 1, Y0 + 1, X1 - 1, STEP - 2, G)
rect(X0 + 3, STEP - 1, X1 - 3, Y1 - 1, G)
put(X0, Y0, None); put(X1, Y0, None)              # clipped top corners
rect(X0 + 1, Y0 + 1, X0 + 1, STEP - 2, L)          # left highlight
rect(X1 - 2, Y0 + 1, X1 - 1, STEP - 2, C)          # right shade
rect(X1 - 4, STEP - 1, X1 - 3, Y1 - 1, C)
rect(X0 + 3, Y1 - 1, X1 - 3, Y1 - 1, C)            # bottom shade

# ---- grip: recessed column of ridges on the left ----
GX0, GX1 = 17, 26
rect(GX0, Y0, GX1, 48, C)
rect(GX0 + 1, Y0 + 1, GX1 - 1, 47, G)
rect(GX0 + 1, Y0 + 1, GX1 - 1, 11, D)              # deep slot at the top
for y in range(Y0 + 2, 12, 2):
    rect(GX0 + 1, y, GX1 - 1, y, C)
for y in range(13, 47, 2):
    rect(GX0 + 1, y, GX1 - 1, y, D)
rect(GX0, 48, GX1, Y1 - 1, C)                      # small panel at the bottom
rect(GX0 + 1, 49, GX1 - 1, Y1 - 2, G)

# ---- label on the right, running to the top edge ----
LX0, LY0, LX1, LY1 = 29, 6, 47, 37
rect(LX0, LY0, LX1, LY1, C)
rect(LX0 + 1, LY0 + 1, LX1 - 1, LY1 - 1, Y)
cx, cy, r = 38.0, 21.5, 8.2
for y in range(LY0 + 1, LY1):
    for x in range(LX0 + 1, LX1):
        if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
            put(x, y, W)

note = [
    "....KK.....",
    "....KRKK...",
    "....KRRRKK.",
    "....KRKKRRK",
    "....KRK.KRK",
    "....KRK..KK",
    "....KRK....",
    "....KRK....",
    "....KRK....",
    "..KKKRK....",
    ".KRRRRK....",
    "KRRRRRK....",
    "KRRRRRK....",
    ".KRRRK.....",
    "..KKK......",
]
ox, oy = 32, 14
for j, row in enumerate(note):
    for i, ch in enumerate(row):
        if ch == "K": put(ox + i, oy + j, K)
        if ch == "R": put(ox + i, oy + j, R)

# ---- arrow under the label ----
for j, (a, b) in enumerate(((31, 37), (32, 36), (33, 35), (34, 34))):
    rect(a, 40 + j, b, 40 + j, C)

cart = Image.new("RGBA", (N, N), (0, 0, 0, 0))
for y in range(N):
    for x in range(N):
        if px[y][x]:
            cart.putpixel((x, y), px[y][x] + (255,))

M, OFF, RAD = 72, 4, 34.0          # canvas, cart offset, circle radius
CC = (M - 1) / 2
cart72 = Image.new("RGBA", (M, M), (0, 0, 0, 0))
cart72.paste(cart, (OFF, OFF))

raw = Image.open(HERE / "tail-round-raw-72.png").convert("RGBA")
tail = Image.new("RGBA", (M, M), (0, 0, 0, 0))
for y in range(M):
    for x in range(M):
        inside = (x - CC) ** 2 + (y - CC) ** 2 <= RAD * RAD
        if inside and raw.getpixel((x, y))[3] and not cart72.getpixel((x, y))[3]:
            r, g, b, a = raw.getpixel((x, y))
            if max(r, g, b) > 120 and max(r, g, b) - min(r, g, b) < 30:
                r, g, b = 0x27, 0x23, 0x20      # stray grey speck -> dark fur
            tail.putpixel((x, y), (r, g, b, a))

# Clean the edge: drop loose pixels, then add a dark brown outline.
TO = (0x2E, 0x1C, 0x12, 255)
def solid(im, x, y):
    return 0 <= x < M and 0 <= y < M and im.getpixel((x, y))[3] > 0
NB = ((1, 0), (-1, 0), (0, 1), (0, -1))
for _ in range(2):
    drop = [(x, y) for y in range(M) for x in range(M)
            if solid(tail, x, y) and sum(solid(tail, x + dx, y + dy) for dx, dy in NB) <= 1]
    for p in drop:
        tail.putpixel(p, (0, 0, 0, 0))
ring = [(x, y) for y in range(M) for x in range(M)
        if not solid(tail, x, y) and not solid(cart72, x, y)
        and any(solid(tail, x + dx, y + dy) for dx, dy in NB)]
for p in ring:
    tail.putpixel(p, TO)

img = tail.copy()
img.alpha_composite(cart72)
img.save(HERE / "logo-72.png")
img.resize((M * 8, M * 8), Image.NEAREST).save(HERE / "logo-576.png")
