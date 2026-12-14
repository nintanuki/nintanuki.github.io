"""Builds the live logo: the cart and tail from build.py, plus tanuki ears (Frankie, 12/14).
Raccoon and bunny are the drafts he passed over.

python ears.py   -> logo-64.png, logo-512.png (tanuki), and the drafts: ears-<name>-64.png, ears-<name>-512.png, ears-compare.png

Reads the finished pieces from build.py, shortens the cart by 6 rows and lowers it 2, which
leaves 14 empty rows on top for ears. The canvas stays 64x64 and the pixels stay real.
"""
import runpy
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).parent
N = 64
parts = runpy.run_path(str(HERE / "build.py"))
cart0, solid = parts["cart"], parts["solid"]
TO = parts["TO"]
TOP = 14                                           # cart's new top row

COL = {
    "K": (0x1F, 0x1D, 0x1C), "C": (0x3A, 0x3A, 0x38), "G": (0x84, 0x84, 0x80),
    "W": (0xC8, 0xC6, 0xC2), "d": (0x46, 0x34, 0x29), "b": (0x9F, 0x70, 0x47),
    "s": (0x73, 0x52, 0x37), "P": (0xB5, 0x6E, 0x6A), "t": (0xC9, 0xA9, 0x7E),
}

# Left ears; the right one is the mirror image. The last row sits on the cart's top edge.
EARS = {
    "tanuki": (12, [
        "...KKKKKK.....",
        ".KKddddddKK...",
        ".KddddddddbK..",
        "KddddddddddbK.",
        "KdddtttdddbbK.",
        "KddtttttdddbbK",
        "KddttttttddbbK",
        "KddtttttttdbbK",
        "KddtttttttdbbK",
        "KbdtttttttdbbK",
    ]),
    "raccoon": (12, [
        "..KKKKK.......",
        ".KWWWWWKK.....",
        "KWWGGGWWWK....",
        "KWGGCCGGWWK...",
        "KWGCCCCCGWWK..",
        "KWGCCCCCCGWWK.",
        "KWGCCCCCCCGWK.",
        "KWGCCCCCCCGWWK",
        "KWGGCCCCCCGGWK",
        "KWGGCCCCCCCGWK",
        "KWGGCCCCCCCGWK",
    ]),
    "bunny": (17, [
        "..KKK....",
        ".KWWWK...",
        "KWWPWWK..",
        "KWPPPWK..",
        "KWPPPWWK.",
        "KWPPPPWK.",
        "KWPPPPWK.",
        "KWWPPPWK.",
        ".KWPPPPWK",
        ".KWPPPPWK",
        ".KWPPPPWK",
        ".KWWPPPWK",
        "..KWPPPWK",
        "..KWPPPWK",
    ]),
}

def short_cart():
    """Drop 3 plain rows above the label's circle and 3 below; the grip loses 6 ridges' worth."""
    out = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    for x in range(N):
        gone = set(range(20, 26)) if 17 <= x <= 26 else {8, 9, 10, 32, 33, 34}
        kept = [y for y in range(6, 53) if y not in gone]
        for i, y in enumerate(kept):
            out.putpixel((x, TOP + i), cart0.getpixel((x, y)))
    return out

def full_tail(cart, trim):
    """The tail layer has a hole where the old cart was; fill the bit the lower cart uncovers."""
    tail = Image.open(HERE / "tail-a-layer.png").convert("RGBA")
    for y in range(8, TOP):
        start = 43 + round((y - 7) * 1.2)
        for x in range(start, 52):
            tail.putpixel((x, y), COL["s" if x < start + 2 else "b"] + (255,))
    for y in range(TOP):                           # the tail comes out from behind the right ear
        for x in range(trim):
            tail.putpixel((x, y), (0, 0, 0, 0))
    for _ in range(2):
        loose = [(x, y) for y in range(N) for x in range(N) if solid(tail, x, y) and
                 sum(solid(tail, x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) <= 1]
        for p in loose:
            tail.putpixel(p, (0, 0, 0, 0))
    ring = [(x, y) for y in range(N) for x in range(N)
            if not solid(tail, x, y) and not solid(cart, x, y) and
            any(solid(tail, x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for p in ring:
        tail.putpixel(p, TO)
    return tail

def ear_layer(x0, rows):
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != ".":
                y = TOP - len(rows) + j
                im.putpixel((x0 + i, y), COL[ch] + (255,))
                im.putpixel((63 - x0 - i, y), COL[ch] + (255,))
    return im

cart = short_cart()
made = {}
for name, (x0, rows) in EARS.items():
    im = full_tail(cart, 0 if name == "bunny" else 49)
    im.alpha_composite(ear_layer(x0, rows))
    im.alpha_composite(cart)
    im.save(HERE / f"ears-{name}-64.png")
    im.resize((512, 512), Image.NEAREST).save(HERE / f"ears-{name}-512.png")
    made[name] = im
    if name == "tanuki":
        im.save(HERE / "logo-64.png")
        im.resize((512, 512), Image.NEAREST).save(HERE / "logo-512.png")

# One sheet: big on top, then the real sizes (sidebar 64, tab 32 and 16) on dark and on white.
sheet = Image.new("RGB", (3 * 400, 520), (0x12, 0x16, 0x2A))
d = ImageDraw.Draw(sheet)
for k, (name, im) in enumerate(made.items()):
    x = k * 400
    big = im.resize((384, 384), Image.NEAREST)
    sheet.paste(big, (x + 8, 30), big)
    d.text((x + 170, 8), name.upper(), fill="white", font_size=16)
    d.rectangle((x + 204, 424, x + 396, 516), fill="white")
    for ox in (x + 12, x + 212):
        for s, dx in ((64, 0), (32, 80), (16, 130)):
            small = im if s == 64 else im.resize((s, s), Image.LANCZOS)
            sheet.paste(small, (ox + dx, 438), small)
sheet.save(HERE / "ears-compare.png")
