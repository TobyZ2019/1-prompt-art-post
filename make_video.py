#!/usr/bin/env python3
"""Render a 14s vertical promo video for 1 Prompt Art.

Creative: hook "What if a painting had a thousand authors?", then one shared
canvas visibly gains a new layer per prompt (dawn sky, violet mountains,
river and trees, stars and flowers), ending with the invite to add a prompt.
Frames are drawn with PIL; ffmpeg (called by the shell) encodes the MP4.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 720, 1280
FPS = 30
SECONDS = 14
FRAMES = FPS * SECONDS
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frames")
os.makedirs(OUT, exist_ok=True)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)


def lerp(a, b, t):
    return a + (b - a) * t


def mix(c1, c2, t):
    return tuple(int(lerp(a, b, t)) for a, b in zip(c1, c2))


# Canvas rectangle inside the frame
CX0, CY0, CX1, CY1 = 60, 150, 660, 850
CW, CH = CX1 - CX0, CY1 - CY0


def stage_sky(d, t):
    for y in range(CH):
        c = mix((255, 183, 120), (70, 90, 180), y / CH)
        d.line([(CX0, CY0 + y), (CX1, CY0 + y)], fill=c)
    # sun rising with t
    sx, sy, r = CX0 + CW * 0.72, CY0 + CH * lerp(0.55, 0.30, t), 62
    for rr in range(r + 46, r, -6):
        d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=(255, 205, 130))
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 226, 150))


def stage_mountains(d, t):
    base = CY0 + CH
    peaks = [(0.0, 0.62), (0.22, 0.34), (0.42, 0.58), (0.63, 0.28), (0.84, 0.52), (1.0, 0.40)]
    pts = [(CX0 + CW * x, CY0 + CH * lerp(1.0, y, t)) for x, y in peaks]
    d.polygon(pts + [(CX1, base), (CX0, base)], fill=(88, 62, 140))
    # snow caps
    for x, y in peaks[1::2]:
        px, py = CX0 + CW * x, CY0 + CH * lerp(1.0, y, t)
        d.polygon([(px - 34, py + 52), (px, py), (px + 34, py + 52), (px + 12, py + 38), (px, py + 54), (px - 14, py + 36)], fill=(245, 242, 255))


def stage_river(d, t):
    base = CY0 + CH
    # meadow
    d.rectangle([CX0, CY0 + CH * 0.78, CX1, base], fill=(64, 140, 92))
    # winding river, width grows with t
    pts_l, pts_r = [], []
    for i in range(41):
        v = i / 40
        cx = CX0 + CW * (0.5 + 0.20 * math.sin(v * 5.2))
        wdt = lerp(4, 26 + 46 * v, t)
        y = CY0 + CH * (0.60 + 0.40 * v)
        pts_l.append((cx - wdt, y))
        pts_r.append((cx + wdt, y))
    d.polygon(pts_l + pts_r[::-1], fill=(110, 190, 235))
    # trees pop in
    rng = random.Random(7)
    trees = [(rng.uniform(0.06, 0.94), rng.uniform(0.80, 0.96)) for _ in range(14)]
    for i, (tx, ty) in enumerate(trees):
        if t * len(trees) < i:
            continue
        x, y = CX0 + CW * tx, CY0 + CH * ty
        s = 16 + 22 * (ty - 0.78) / 0.18
        d.rectangle([x - 3, y - s * 0.5, x + 3, y], fill=(92, 60, 38))
        d.ellipse([x - s * 0.55, y - s * 1.5, x + s * 0.55, y - s * 0.35], fill=(38, 110, 66))


def stage_magic(d, t):
    rng = random.Random(11)
    # stars fade in across the sky
    for i in range(90):
        if t * 90 < i:
            continue
        x = CX0 + rng.uniform(0.02, 0.98) * CW
        y = CY0 + rng.uniform(0.02, 0.42) * CH
        r = rng.uniform(1.5, 3.6)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 220))
    # rainbow arc
    if t > 0.25:
        cols = [(235, 90, 90), (245, 170, 80), (250, 225, 110), (120, 205, 130), (110, 165, 240)]
        for i, c in enumerate(cols):
            r = 250 - i * 13
            d.arc([CX0 + CW / 2 - r, CY0 + CH * 0.72 - r, CX0 + CW / 2 + r, CY0 + CH * 0.72 + r],
                  start=180, end=180 + 180 * min(1.0, (t - 0.25) / 0.6), fill=c, width=11)
    # flowers in the meadow
    rng = random.Random(23)
    cols = [(255, 120, 160), (255, 210, 90), (200, 150, 255), (255, 255, 255)]
    for i in range(70):
        if t * 70 < i:
            continue
        x = CX0 + rng.uniform(0.03, 0.97) * CW
        y = CY0 + CH * rng.uniform(0.82, 0.985)
        r = rng.uniform(3, 6)
        d.ellipse([x - r, y - r, x + r, y + r], fill=cols[i % len(cols)])
    # birds
    for i in range(5):
        if t * 5 < i:
            continue
        x = CX0 + CW * (0.16 + 0.16 * i)
        y = CY0 + CH * (0.16 + 0.05 * (i % 2))
        d.arc([x - 16, y - 8, x, y + 8], 200, 340, fill=(40, 40, 70), width=3)
        d.arc([x, y - 8, x + 16, y + 8], 200, 340, fill=(40, 40, 70), width=3)


STAGES = [stage_sky, stage_mountains, stage_river, stage_magic]

# (start_sec, end_sec, headline lines, sub line)
CAPTIONS = [
    (0.0, 2.6, ["What if a painting had", "a thousand authors?"], "1 Prompt Art"),
    (2.6, 5.0, ["One shared artwork.", "Everyone adds to it."], "prompt 1: a dawn sky"),
    (5.0, 7.4, ["One prompt a day,", "painted into the whole picture."], "prompt 2: violet mountains"),
    (7.4, 9.8, ["An image AI paints", "each prompt in."], "prompt 3: a river, trees"),
    (9.8, 11.8, ["Every stage stays saved", "as its own moment."], "prompt 4: stars and flowers"),
    (11.8, 14.0, ["Add your prompt today."], "#1PromptArt  ·  1prompt.art"),
]


def draw_caption(d, sec):
    for start, end, lines, sub in CAPTIONS:
        if start <= sec < end:
            fade = min(1.0, (sec - start) / 0.35, (end - sec) / 0.25)
            col = mix((16, 18, 34), (255, 255, 255), max(0.0, fade))
            sub_col = mix((16, 18, 34), (255, 205, 130), max(0.0, fade))
            y = 905
            for line in lines:
                size = 46
                f = font(size)
                while d.textlength(line, font=f) > W - 60 and size > 20:
                    size -= 2
                    f = font(size)
                tw = d.textlength(line, font=f)
                d.text(((W - tw) / 2, y), line, font=f, fill=col)
                y += 58
            f = font(34, bold=False)
            tw = d.textlength(sub, font=f)
            d.text(((W - tw) / 2, y + 16), sub, font=f, fill=sub_col)
            return


def render_frame(idx):
    sec = idx / FPS
    img = Image.new("RGB", (W, H), (16, 18, 34))
    d = ImageDraw.Draw(img)
    # title
    f = font(40)
    title = "1 PROMPT ART"
    tw = d.textlength(title, font=f)
    d.text(((W - tw) / 2, 62), title, font=f, fill=(255, 255, 255))
    # canvas frame + blank canvas
    d.rectangle([CX0 - 10, CY0 - 10, CX1 + 10, CY1 + 10], fill=(240, 234, 222))
    d.rectangle([CX0, CY0, CX1, CY1], fill=(250, 247, 240))
    # stages: each gets a 2.4s window starting at 2.6s, drawn in order;
    # before its window a stage is absent, after it, fully present.
    clip = Image.new("RGB", (W, H), (0, 0, 0))
    cd = ImageDraw.Draw(clip)
    cd.rectangle([CX0, CY0, CX1, CY1], fill=(250, 247, 240))
    for i, stage in enumerate(STAGES):
        start = 2.6 + i * 2.4
        t = min(1.0, max(0.0, (sec - start) / 1.8))
        if t > 0:
            stage(cd, t)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rectangle([CX0, CY0, CX1, CY1], fill=255)
    img.paste(clip, (0, 0), mask)
    d = ImageDraw.Draw(img)
    d.rectangle([CX0 - 10, CY0 - 10, CX1 + 10, CY1 + 10], outline=(240, 234, 222), width=6)
    draw_caption(d, sec)
    # progress dots for the four prompts
    for i in range(4):
        x = W / 2 + (i - 1.5) * 44
        on = sec >= 2.6 + i * 2.4
        d.ellipse([x - 9, 1205, x + 9, 1223], fill=(255, 205, 130) if on else (70, 74, 100))
    img.save(os.path.join(OUT, f"f{idx:04d}.png"))


if __name__ == "__main__":
    for i in range(FRAMES):
        render_frame(i)
    print(f"wrote {FRAMES} frames to {OUT}")
