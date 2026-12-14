"""Builds the logo: an NES-shaped cart drawn here, plus the PixelLab tail (tail A).

python build.py            -> logo-no-ears-64.png, -512.png (the logo until 12/14; ears.py
                              makes the live one from it)
python build.py front      -> tail wraps in front of the cart's lower corners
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

tail = Image.open(HERE / "tail-a-layer.png").convert("RGBA")

# Clean the tail's edge so it holds up on a white page:
# drop loose pixels (two or fewer solid neighbours), then add a dark brown outline.
TO = (0x2E, 0x1C, 0x12, 255)   # tail outline, dark brown
def solid(im, x, y):
    return 0 <= x < N and 0 <= y < N and im.getpixel((x, y))[3] > 0
for _ in range(2):
    drop = []
    for y in range(N):
        for x in range(N):
            if solid(tail, x, y):
                n = sum(solid(tail, x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                if n <= 1:
                    drop.append((x, y))
    for p in drop:
        tail.putpixel(p, (0, 0, 0, 0))
ring = []
for y in range(N):
    for x in range(N):
        if not solid(tail, x, y) and not solid(cart, x, y):
            if any(solid(tail, x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                ring.append((x, y))
for p in ring:
    tail.putpixel(p, TO)

img = tail.copy()
img.alpha_composite(cart)

if len(sys.argv) > 1 and sys.argv[1] == "front":
    # tail wraps over the cart's lower corners along an arc
    def edge(x):
        dx = (x - 31.5) / 27
        return 33 + 21 * math.sqrt(max(0.0, 1 - dx * dx))
    for x in range(N):
        e = edge(x)
        for y in range(N):
            t = tail.getpixel((x, y))
            if y >= e and t[3]:
                img.putpixel((x, y), t)
        ye = round(e)
        if cart.getpixel((x, ye))[3] and tail.getpixel((x, ye))[3]:
            img.putpixel((x, ye), K + (255,))
    name = "logo-front"
else:
    name = "logo-no-ears"

img.save(HERE / f"{name}-64.png")
img.resize((N * 8, N * 8), Image.NEAREST).save(HERE / f"{name}-512.png")
