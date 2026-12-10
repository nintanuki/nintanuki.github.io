import math, sys
from PIL import Image

N = 64
K = (0x1F, 0x1D, 0x1C)   # outline black
C = (0x3A, 0x3A, 0x38)   # charcoal
G = (0x6F, 0x6F, 0x6C)   # cartridge grey
W = (0xC8, 0xC6, 0xC2)   # label cream
Y = (0xC9, 0xA2, 0x4A)   # famicom gold
R = (0x9E, 0x2A, 0x2B)   # famicom red
B = (0x8A, 0x5A, 0x32)   # tanuki brown

px = [[None] * N for _ in range(N)]

def put(x, y, c):
    if 0 <= x < N and 0 <= y < N:
        px[y][x] = c

def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            put(x, y, c)

# ---- tail as a mask: list of (x, y, stripe?) ----
CX, CY, RX, RY = 32.0, 30.0, 24.0, 25.0
A0, A1 = 175.0, -48.0          # start (behind, left) to tip (upper right)
W0 = 5.5                       # half width at the base

def tail_mask(a_from, a_to):
    m = {}
    steps = 900
    for i in range(steps + 1):
        t = i / steps
        a = math.radians(a_from + (a_to - a_from) * t)
        # overall progress along the whole tail, 0 base .. 1 tip
        g = (math.degrees(a) - A0) / (A1 - A0)
        w = W0 * (1 - g) ** 1.3 + 0.2
        cx = CX + RX * math.cos(a)
        cy = CY + RY * math.sin(a)
        nx, ny = math.cos(a), math.sin(a)
        stripe = (g * 6) % 1 > 0.62 and g < 0.93
        k = -w
        while k <= w:
            x = round(cx + nx * k)
            y = round(cy + ny * k)
            m[(x, y)] = stripe or m.get((x, y), False) and stripe
            k += 0.25
    return m

def draw_mask(m, tipdark=True):
    for (x, y), s in m.items():
        put(x, y, K if s else B)
    # outline
    for (x, y) in list(m):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) not in m:
                put(x + dx, y + dy, K)

whole = tail_mask(A0, A1)
behind = {k: v for k, v in whole.items()}
draw_mask(behind)

# ---- cartridge ----
X0, Y0, X1, Y1 = 12, 8, 51, 51
rect(X0, Y0, X1, Y1, K)
rect(X0 + 1, Y0 + 1, X1 - 1, Y1 - 1, G)
# shading right and bottom
rect(X1 - 2, Y0 + 1, X1 - 1, Y1 - 1, C)
rect(X0 + 1, Y1 - 2, X1 - 1, Y1 - 1, C)
# top groove
rect(X0 + 2, Y0 + 3, X1 - 3, Y0 + 3, C)
# label recess
LX0, LY0, LX1, LY1 = 17, 14, 46, 37
rect(LX0, LY0, LX1, LY1, C)
rect(LX0 + 1, LY0 + 1, LX1 - 1, LY1 - 1, Y)
# cream circle behind the note
for y in range(LY0 + 2, LY1 - 1):
    for x in range(LX0 + 2, LX1 - 1):
        if (x - 31.5) ** 2 + ((y - 25.5) * 1.05) ** 2 <= 9.6 ** 2:
            put(x, y, W)
# grip ridges
for y in range(41, 48, 2):
    rect(18, y, 45, y, C)

# ---- eighth note ----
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
ox, oy = 26, 18
for j, row in enumerate(note):
    for i, ch in enumerate(row):
        if ch == "K": put(ox + i, oy + j, K)
        if ch == "R": put(ox + i, oy + j, R)

# ---- front part of the tail: across the bottom, over the cart ----
front = tail_mask(140, A1)
draw_mask(front)

img = Image.new("RGBA", (N, N), (0, 0, 0, 0))
for y in range(N):
    for x in range(N):
        if px[y][x]:
            img.putpixel((x, y), px[y][x] + (255,))
out = sys.argv[1]
img.save(out + "-64.png")
img.resize((N * 8, N * 8), Image.NEAREST).save(out + "-512.png")


