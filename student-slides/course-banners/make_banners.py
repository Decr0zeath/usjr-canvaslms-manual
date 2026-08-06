#!/usr/bin/env python3
"""Generate course card images for the orientation sandbox courses.

    python make_banners.py

Requires Pillow. Writes three PNGs beside this script.

Design constraints, both imposed by Canvas:

  * Canvas draws the course name over the card, and students can re-colour the
    card at will, so the artwork carries NO TEXT -- not even digits.
  * Canvas applies a colour overlay to card images by default (the one the
    student manual covers under "Viewing or Removing the Color Overlay").
    Artwork must still read once tinted, so these use high-contrast geometry on
    a mid-dark ground rather than fine detail or pale washes.

Output is 1600x900 -- the 16:9 the card crops to (it displays around 262x146),
large enough to double as a course front-page banner.

Everything is drawn at 2x and downsampled, which is what gives clean edges;
Pillow has no antialiased drawing of its own.
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).parent
W, H = 1600, 900
SS = 2  # supersample factor


# --- helpers ----------------------------------------------------------------

def canvas(top, bottom):
    """Base image with a vertical gradient from `top` to `bottom`."""
    img = Image.new("RGB", (W * SS, H * SS), top)
    d = ImageDraw.Draw(img)
    h = H * SS
    for y in range(h):
        t = y / (h - 1)
        d.line(
            [(0, y), (W * SS, y)],
            fill=tuple(round(a + (b - a) * t) for a, b in zip(top, bottom)),
        )
    return img.convert("RGBA")


def layer():
    return Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))


def glow(img, cx, cy, radius, color, alpha=46, steps=64):
    """Soft radial light, built from stacked ellipses."""
    lay = layer()
    d = ImageDraw.Draw(lay)
    for i in range(steps, 0, -1):
        r = radius * i / steps
        a = int(alpha * (1 - i / steps) ** 2)
        if a <= 0:
            continue
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color + (a,))
    return Image.alpha_composite(img, lay)


def grid(img, step, colour, width=None):
    """Faint square grid across the whole frame."""
    lay = layer()
    g = ImageDraw.Draw(lay)
    width = width or SS
    x = 0
    while x < W * SS + step:
        g.line([(x, 0), (x, H * SS)], fill=colour, width=width)
        x += step
    y = 0
    while y < H * SS + step:
        g.line([(0, y), (W * SS, y)], fill=colour, width=width)
        y += step
    return Image.alpha_composite(img, lay)


def seeded(n0):
    """Deterministic pseudo-random, so reruns are byte-identical."""
    state = [n0]

    def rnd(n):
        state[0] = (state[0] * 1103515245 + 12345) & 0x7FFFFFFF
        return state[0] % n

    return rnd


def finish(img, name):
    out = img.convert("RGB").resize((W, H), Image.LANCZOS)
    path = HERE / name
    out.save(path, "PNG", optimize=True)
    print(f"  {name}  {path.stat().st_size // 1024} KB")


# --- 1. Computer Math Prep --------------------------------------------------
# A binary tree: repeated halving, which is what the arithmetic of this course
# actually is. One root-to-leaf path is lit, like a traversal.

def build_compmath():
    img = canvas((24, 35, 86), (12, 18, 46))
    img = glow(img, W * SS * 0.50, H * SS * 0.30, W * SS * 0.58, (86, 128, 235), 62)
    img = grid(img, 56 * SS, (150, 180, 255, 15))

    levels = 4
    y0, y1 = H * SS * 0.17, H * SS * 0.84
    spread = W * SS * 0.90
    x_off = W * SS * 0.05
    radii = [27 * SS, 22 * SS, 17 * SS, 13 * SS]

    def pos(level, i):
        x = x_off + (i + 0.5) / (2 ** level) * spread
        y = y0 + level * (y1 - y0) / (levels - 1)
        return x, y

    # the lit traversal: root, right, left, right
    path = [(0, 0), (1, 1), (2, 2), (3, 5)]
    lit = set(path)
    lit_edges = {(path[k], path[k + 1]) for k in range(len(path) - 1)}

    dim_gold = (236, 197, 118, 96)
    bright = (255, 214, 138, 255)

    edges = layer()
    e = ImageDraw.Draw(edges)
    hot = layer()
    h = ImageDraw.Draw(hot)
    for level in range(levels - 1):
        for i in range(2 ** level):
            a = pos(level, i)
            for child in (2 * i, 2 * i + 1):
                b = pos(level + 1, child)
                if ((level, i), (level + 1, child)) in lit_edges:
                    h.line([a, b], fill=bright, width=int(5 * SS))
                else:
                    e.line([a, b], fill=dim_gold, width=int(3 * SS))
    img = Image.alpha_composite(img, edges)
    img = Image.alpha_composite(img, hot.filter(ImageFilter.GaussianBlur(10 * SS)))
    img = Image.alpha_composite(img, hot)

    nodes = layer()
    n = ImageDraw.Draw(nodes)
    glowing = layer()
    gl = ImageDraw.Draw(glowing)
    for level in range(levels):
        r = radii[level]
        for i in range(2 ** level):
            x, y = pos(level, i)
            box = [x - r, y - r, x + r, y + r]
            if (level, i) in lit:
                gl.ellipse(box, fill=bright)
            else:
                n.ellipse(box, fill=(26, 40, 96, 255),
                          outline=(150, 186, 255, 150), width=int(3 * SS))
    img = Image.alpha_composite(img, nodes)
    img = Image.alpha_composite(img, glowing.filter(ImageFilter.GaussianBlur(11 * SS)))
    img = Image.alpha_composite(img, glowing)

    finish(img, "banner-computer-math-prep.png")


# --- 2. Operating Systems ---------------------------------------------------
# Processes on a CPU timeline: swim lanes of scheduled slices over a faint
# grid of memory pages, with one moment marked.

def build_os():
    img = canvas((16, 50, 54), (8, 24, 30))
    img = glow(img, W * SS * 0.28, H * SS * 0.55, W * SS * 0.55, (40, 190, 160), 58)
    img = grid(img, 40 * SS, (110, 220, 195, 13))

    rnd = seeded(20260806)
    lanes = 7
    lane_h = int(H * SS * 0.062)
    top = H * SS * 0.10
    gap = (H * SS * 0.86 - lanes * lane_h) / (lanes - 1)

    shades = [
        (58, 176, 150, 235),
        (86, 205, 176, 235),
        (44, 150, 130, 235),
        (120, 228, 198, 235),
    ]

    bars = layer()
    b = ImageDraw.Draw(bars)
    for i in range(lanes):
        y = top + i * (lane_h + gap)
        # the lane's idle track
        b.rounded_rectangle(
            [0, y, W * SS, y + lane_h], radius=lane_h // 2,
            fill=(255, 255, 255, 12),
        )
        x = -rnd(180) * SS
        while x < W * SS:
            run = (90 + rnd(230)) * SS
            if rnd(10) > 2:  # some slots are idle
                b.rounded_rectangle(
                    [x, y, min(x + run, W * SS), y + lane_h],
                    radius=lane_h // 2, fill=shades[rnd(len(shades))],
                )
            x += run + (40 + rnd(150)) * SS
    img = Image.alpha_composite(img, bars)

    # the moment being scheduled
    mark = layer()
    m = ImageDraw.Draw(mark)
    mx = W * SS * 0.63
    m.line([(mx, H * SS * 0.03), (mx, H * SS * 0.97)],
           fill=(190, 255, 232, 190), width=int(4 * SS))
    img = Image.alpha_composite(img, mark.filter(ImageFilter.GaussianBlur(9 * SS)))
    img = Image.alpha_composite(img, mark)

    finish(img, "banner-operating-systems.png")


# --- 3. Electronic Word Processing ------------------------------------------
# A fanned stack of documents: ruled text with a ragged right edge, a heading
# rule, and a caret on the front page.

def make_page(pw, ph):
    """One document page, ruled like a block of set text."""
    pg = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(pg)
    d.rectangle([0, 0, pw - 1, ph - 1], fill=(250, 243, 229, 255))

    ink = (108, 82, 58, 255)
    margin = int(pw * 0.13)
    y = int(ph * 0.11)
    lh = int(ph * 0.036)

    # heading rule -- heavier and short
    d.rectangle([margin, y, margin + int(pw * 0.46), y + int(lh * 0.44)],
                fill=(176, 118, 54, 255))
    y += int(lh * 2.1)

    # body, in paragraphs, with a ragged last line in each
    widths = [0.74, 0.71, 0.75, 0.68, 0.41,
              0.73, 0.70, 0.74, 0.72, 0.52,
              0.75, 0.69, 0.73, 0.36]
    caret = None
    for frac in widths:
        if y + lh > ph * 0.93:
            break
        x1 = margin + int(pw * frac)
        d.rectangle([margin, y, x1, y + int(lh * 0.30)], fill=ink)
        if frac < 0.45:          # end of a paragraph
            caret = (x1, y)
            y += int(lh * 1.7)
        else:
            y += lh
    return pg, caret, lh


def build_wordprocessing():
    img = canvas((178, 118, 54), (92, 52, 24))
    img = glow(img, W * SS * 0.34, H * SS * 0.34, W * SS * 0.62, (255, 216, 154), 96)

    pw, ph = int(560 * SS), int(760 * SS)

    # back to front: angle, centre x, centre y, opacity
    fan = [
        (-11.0, 0.335, 0.58, 150),
        (5.5, 0.475, 0.53, 200),
        (-2.5, 0.625, 0.50, 255),
    ]
    for i, (angle, fx, fy, alpha) in enumerate(fan):
        pg, caret, lh = make_page(pw, ph)
        if alpha < 255:
            pg.putalpha(pg.getchannel("A").point(lambda v: v * alpha // 255))

        front = i == len(fan) - 1
        if front and caret:
            d = ImageDraw.Draw(pg)
            d.rectangle(
                [caret[0] + int(10 * SS), caret[1] - int(lh * 0.20),
                 caret[0] + int(10 * SS) + int(4 * SS), caret[1] + int(lh * 0.62)],
                fill=(206, 92, 40, 255),
            )

        # drop shadow, then the page
        sh = Image.new("RGBA", pg.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle([0, 0, pg.size[0] - 1, pg.size[1] - 1],
                                     fill=(30, 16, 8, 120))
        sh = sh.rotate(angle, expand=True, resample=Image.BICUBIC)
        sh = sh.filter(ImageFilter.GaussianBlur(14 * SS))
        rot = pg.rotate(angle, expand=True, resample=Image.BICUBIC)

        cx, cy = W * SS * fx, H * SS * fy
        for src, dx, dy in ((sh, 10 * SS, 16 * SS), (rot, 0, 0)):
            lay = layer()
            lay.paste(src,
                      (int(cx - src.size[0] / 2 + dx), int(cy - src.size[1] / 2 + dy)),
                      src)
            img = Image.alpha_composite(img, lay)

    finish(img, "banner-electronic-word-processing.png")


if __name__ == "__main__":
    print("writing banners:")
    build_compmath()
    build_os()
    build_wordprocessing()
