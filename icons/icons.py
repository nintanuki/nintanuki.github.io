"""Draws the six card icons as 24x24 pixel art, one per section, in that section's color.

python icons.py  -> ants.png, automation.png, education.png, games.png, music.png,
                    worldbuilding.png (24x24) and preview.png (all six, 8x, on the card color)

The page shows them at 48px (exactly 2x) with image-rendering: pixelated.
The shell is the Nuitai site's nautilus, traced from its SVG path.
"""
import re
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).parent
N = 24
CARD = (0x1B, 0x1F, 0x27)

# Section colors, the same as the page's dark theme.
COLORS = {
    "ants": "#ff6f66",
    "automation": "#3cc3d4",
    "education": "#6cc870",
    "games": "#ff8a4c",
    "music": "#db7be6",
    "worldbuilding": "#6fa8ff",
}

def hex_rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))

def mix(c, t, k):
    return tuple(round(a + (b - a) * k) for a, b in zip(c, t))

def ramp(name):
    m = hex_rgb(COLORS[name])
    return {
        "m": m + (255,),                                # main
        "d": mix(m, (0, 0, 0), 0.55) + (255,),          # dark shade
        "l": mix(m, (255, 255, 255), 0.55) + (255,),    # light
        "w": (0xF4, 0xF4, 0xF0, 255),                   # white
        "k": (0x14, 0x16, 0x1C, 255),                   # near black
    }

def canvas():
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)

def outline(im, c):
    """1px outline in the dark shade around every solid pixel."""
    px = im.load()
    solid = {(x, y) for y in range(N) for x in range(N) if px[x, y][3]}
    for x, y in list(solid):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p = (x + dx, y + dy)
            if 0 <= p[0] < N and 0 <= p[1] < N and p not in solid:
                px[p] = c

# ---------------------------------------------------------------- ant
def ants():
    c = ramp("ants")
    im, d = canvas()
    d.ellipse((1, 10, 9, 17), fill=c["m"])             # abdomen
    d.rectangle((9, 13, 10, 13), fill=c["m"])          # waist
    d.ellipse((10, 11, 14, 15), fill=c["m"])           # thorax
    d.ellipse((15, 8, 20, 13), fill=c["m"])            # head
    outline(im, c["d"])
    d.line((16, 7, 15, 4, 13, 3), fill=c["m"])         # antennae
    d.line((19, 7, 20, 4, 22, 3), fill=c["m"])
    d.line((11, 16, 9, 19, 7, 21), fill=c["m"])        # legs
    d.line((12, 16, 12, 21), fill=c["m"])
    d.line((13, 16, 16, 19, 18, 21), fill=c["m"])
    d.point([(3, 12), (4, 12), (3, 13)], fill=c["l"])  # shine
    d.point([(16, 10)], fill=c["l"])
    d.point([(18, 10)], fill=c["k"])                   # eye
    return im

# ---------------------------------------------------------------- robot
def automation():
    c = ramp("automation")
    im, d = canvas()
    d.line((11, 2, 11, 5), fill=c["m"])                # antenna
    d.rectangle((10, 1, 12, 2), fill=c["l"])
    d.rectangle((4, 6, 19, 17), fill=c["m"])           # head
    d.rectangle((2, 9, 3, 14), fill=c["m"])            # ears
    d.rectangle((20, 9, 21, 14), fill=c["m"])
    d.rectangle((8, 18, 15, 19), fill=c["m"])          # neck
    d.rectangle((4, 20, 19, 22), fill=c["m"])          # shoulders
    outline(im, c["d"])
    d.rectangle((6, 9, 9, 12), fill=c["k"])            # eyes
    d.rectangle((14, 9, 17, 12), fill=c["k"])
    d.rectangle((7, 10, 8, 11), fill=c["w"])
    d.rectangle((15, 10, 16, 11), fill=c["w"])
    d.rectangle((8, 14, 15, 15), fill=c["d"])          # mouth
    d.point([(9, 14), (11, 14), (13, 14)], fill=c["l"])
    d.line((5, 7, 8, 7), fill=c["l"])                  # shine
    return im

# ---------------------------------------------------------------- apple
def education():
    c = ramp("education")
    im, d = canvas()
    d.ellipse((3, 7, 13, 21), fill=c["m"])             # two lobes
    d.ellipse((10, 7, 20, 21), fill=c["m"])
    d.rectangle((10, 7, 13, 7), fill=(0, 0, 0, 0))     # dip at the top
    d.point([(11, 21), (12, 21)], fill=(0, 0, 0, 0))   # dip at the bottom
    outline(im, c["d"])
    stem = (0x7A, 0x52, 0x34, 255)
    d.line((11, 7, 12, 3), fill=stem)
    d.polygon([(13, 4), (16, 2), (19, 2), (17, 5), (14, 5)], fill=c["l"])  # leaf
    d.line((14, 4, 18, 2), fill=c["m"])
    d.point([(5, 11), (5, 12), (6, 10), (5, 13), (7, 9)], fill=c["l"])     # shine
    return im

# ---------------------------------------------------------------- controller
def games():
    c = ramp("games")
    im, d = canvas()
    d.line((11, 7, 11, 4, 13, 2, 15, 2), fill=c["d"])  # cord
    d.rectangle((1, 8, 22, 17), fill=c["m"])           # body
    outline(im, c["d"])
    d.rectangle((3, 10, 20, 15), fill=c["d"])          # face plate
    d.rectangle((6, 10, 7, 15), fill=c["k"])           # d-pad
    d.rectangle((4, 12, 9, 13), fill=c["k"])
    d.rectangle((10, 13, 11, 13), fill=c["l"])         # select, start
    d.rectangle((12, 13, 13, 13), fill=c["l"])
    for x in (15, 18):                                 # B, A
        d.rectangle((x, 11, x + 1, 13), fill=c["w"])
        d.rectangle((x - 0, 12, x + 1, 12), fill=c["w"])
    d.line((2, 9, 21, 9), fill=c["l"])                 # shine
    return im

# ---------------------------------------------------------------- notes
def music():
    c = ramp("music")
    im, d = canvas()
    d.polygon([(7, 4), (19, 1), (19, 4), (7, 7)], fill=c["m"])   # beam
    d.rectangle((7, 5, 8, 17), fill=c["m"])            # stems
    d.rectangle((18, 2, 19, 15), fill=c["m"])
    d.ellipse((2, 15, 8, 20), fill=c["m"])             # heads
    d.ellipse((13, 13, 19, 18), fill=c["m"])
    outline(im, c["d"])
    d.point([(4, 16), (5, 16), (3, 17)], fill=c["l"])
    d.point([(15, 14), (16, 14), (14, 15)], fill=c["l"])
    d.line((8, 5, 18, 2), fill=c["l"])
    return im

# ---------------------------------------------------------------- shell
SPIRAL = """M-7.9 19.8 L-6.5 20.6 L-5.0 21.3 L-3.5 21.9 L-2.0 22.4 L-0.4 22.7 L1.3 23.0 L3.0 23.1
L4.7 23.1 L6.5 23.0 L8.2 22.8 L10.0 22.4 L11.7 21.9 L13.4 21.3 L15.1 20.5 L16.8 19.6 L18.4 18.6
L19.9 17.4 L21.4 16.2 L22.8 14.8 L24.1 13.2 L25.3 11.6 L26.4 9.9 L27.4 8.0 L28.2 6.1 L29.0 4.1
L29.6 2.0 L30.0 -0.1 L30.3 -2.3 L30.4 -4.5 L30.4 -6.8 L30.2 -9.1 L29.9 -11.4 L29.3 -13.7 L28.6 -16.0
L27.8 -18.2 L26.7 -20.4 L25.5 -22.6 L24.1 -24.7 L22.5 -26.7 L20.8 -28.6 L18.9 -30.4 L16.9 -32.1
L14.7 -33.7 L12.4 -35.1 L9.9 -36.3 L7.4 -37.4 L4.7 -38.4 L2.0 -39.1 L-0.9 -39.6 L-3.8 -40.0 L-6.7 -40.1
L-9.7 -40.0 L-12.8 -39.7 L-15.8 -39.2 L-18.8 -38.4 L-21.8 -37.4 L-24.8 -36.2 L-27.7 -34.7 L-30.5 -33.1
L-33.2 -31.2 L-35.8 -29.1 L-38.3 -26.7 L-40.6 -24.2 L-42.8 -21.5 L-44.8 -18.6 L-46.6 -15.5 L-48.2 -12.2
L-49.6 -8.8 L-50.8 -5.3 L-51.7 -1.6 L-52.3 2.1 L-52.7 6.0 L-52.8 9.9 L-52.6 13.8 L-52.1 17.8 L-51.3 21.8
L-50.2 25.8 L-48.8 29.7 L-47.2 33.6 L-45.2 37.4 L-42.9 41.1 L-40.3 44.6 L-37.5 48.0 L-34.3 51.2
L-30.9 54.3 L-27.3 57.1 L-23.4 59.6 L-19.3 61.9 L-14.9 64.0 L-10.4 65.7 L-5.7 67.1 L-0.9 68.2 L4.1 69.0
L9.2 69.4 L14.4 69.4 L19.6 69.0 L24.8 68.3 L30.1 67.2 L35.3 65.7 L40.5 63.7 L45.5 61.4 L50.5 58.7
L55.3 55.6 L59.9 52.1 L64.3 48.3 L68.5 44.1 L72.4 39.5 L76.0 34.6 L79.3 29.4 L82.3 23.9 L84.8 18.1
L87.0 12.1 L88.8 5.9 L90.1 -0.6 L91.0 -7.2 L91.4 -13.9 L91.3 -20.7 L90.7 -27.6 L89.6 -34.5 L87.9 -41.4
L85.8 -48.2 L83.1 -55.0 L80.0 -61.6 L76.3 -68.1 L72.0 -74.3 L67.3 -80.4 L62.1 -86.1 L56.5 -91.5
L50.4 -96.6 L43.8 -101.2 L36.8 -105.4 L29.5 -109.2 L21.8 -112.4 L13.8 -115.2 L5.5 -117.3 L-3.0 -118.9
L-11.7 -119.9 L-20.6 -120.3 L-29.6 -120.0 L-38.7 -119.0"""

def worldbuilding():
    c = ramp("worldbuilding")
    big = 8                                            # draw 8x bigger, then shrink to pixels
    im = Image.new("RGBA", (N * big, N * big), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = [tuple(map(float, p)) for p in re.findall(r"(-?\d+\.?\d*) (-?\d+\.?\d*)", SPIRAL)]
    s = 22.0 / 201.7 * big
    ox = (N * big - 156.1 * s) / 2
    f = lambda x, y: ((x + 58.8) * s + ox, (y + 126.3) * s + 1 * big)
    xy = [f(x, y) for x, y in pts]
    lip = [xy[-1], f(-33.1, -69.3), f(-12.9, -39.7)]
    d.line(xy, fill=c["m"], width=int(1.6 * big), joint="curve")
    d.line(lip, fill=c["m"], width=int(1.6 * big), joint="curve")
    for x0, y0, x1, y1 in ((91.4, -14.5, 30.5, -4.8), (83.0, 22.3, 27.7, 7.4),
                           (62.0, 50.4, 20.7, 16.8), (33.5, 66.2, 11.2, 22.1),
                           (3.3, 68.9, 1.1, 23.0), (-23.3, 59.7, -7.8, 19.9),
                           (-42.4, 41.8, -14.1, 13.9), (-51.8, 19.4, -17.3, 6.5),
                           (-51.3, -3.2, -17.1, -1.1), (-42.3, -22.1, -14.1, -7.4)):
        d.line((*f(x0, y0), *f(x1, y1)), fill=c["m"], width=int(0.9 * big))
    small = im.resize((N, N), Image.BOX)
    out, _ = canvas()
    for y in range(N):
        for x in range(N):
            if small.getpixel((x, y))[3] > 100:
                out.putpixel((x, y), c["m"])
    outline(out, c["d"])
    return out

ICONS = [ants, automation, education, games, music, worldbuilding]

if __name__ == "__main__":
    S = 8
    sheet = Image.new("RGBA", (len(ICONS) * (N * S + 16) + 16, N * S + 32), CARD + (255,))
    for i, f in enumerate(ICONS):
        im = f()
        im.save(HERE / f"{f.__name__}.png")
        sheet.alpha_composite(im.resize((N * S, N * S), Image.NEAREST), (16 + i * (N * S + 16), 16))
    sheet.save(HERE / "preview.png")
