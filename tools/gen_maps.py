import random, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
G = 70
OUT = "/home/claude/bleach-ttrpg-spirit-pressure/roll20"
F = lambda n, b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), n)

def noise_base(w, h, rgb, amp=10, seed=1):
    rng = np.random.default_rng(seed)
    base = np.zeros((h, w, 3), dtype=np.float32) + np.array(rgb, dtype=np.float32)
    n = rng.normal(0, amp, (h // 4 + 1, w // 4 + 1, 1)).astype(np.float32)
    n = np.kron(n, np.ones((4, 4, 1), dtype=np.float32))[:h, :w]
    base += n
    return Image.fromarray(np.clip(base, 0, 255).astype("uint8")).convert("RGBA")

def glow(img, pts, col, r=26, a=150, core=5):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x, y) in pts:
        d.ellipse([x - r, y - r, x + r, y + r], fill=col + (a,))
    lay = lay.filter(ImageFilter.GaussianBlur(r * 0.8))
    img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    for (x, y) in pts:
        d.ellipse([x - core, y - core, x + core, y + core], fill=(255, 244, 210, 255))

def stones(img, box, rgb, seed, size=(26, 40), amp=14):
    rng = random.Random(seed); d = ImageDraw.Draw(img, "RGBA")
    x0, y0, x1, y1 = box
    y = y0
    while y < y1:
        x = x0 - rng.randint(0, 20)
        h = rng.randint(size[0], size[1])
        while x < x1:
            w = rng.randint(size[0], size[1] + 14)
            k = rng.randint(-amp, amp)
            c = tuple(max(0, min(255, v + k)) for v in rgb)
            d.rounded_rectangle([x + 1, y + 1, x + w - 1, y + h - 1], 5, fill=c + (255,), outline=(0, 0, 0, 70))
            x += w
        y += h

def shadow(img, box, off=8, a=110, blur=7):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = box
    d.rectangle([x0 + off, y0 + off, x1 + off, y1 + off], fill=(0, 0, 0, a))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur)))

def stall(img, sx, sy, wsq, hsq, col, seed):
    x0, y0, x1, y1 = sx * G, sy * G, (sx + wsq) * G, (sy + hsq) * G
    shadow(img, (x0, y0, x1, y1))
    d = ImageDraw.Draw(img)
    d.rectangle([x0, y0, x1, y1], fill=(96, 66, 40, 255), outline=(30, 20, 10, 255), width=3)
    sw = 14; i = 0
    for x in range(x0 + 3, x1 - 3, sw):
        c = col if i % 2 == 0 else (235, 225, 205)
        d.rectangle([x, y0 + 3, min(x + sw, x1 - 3), y1 - 3], fill=c + (255,)); i += 1
    rng = random.Random(seed)
    for _ in range(wsq * 2):
        cx = rng.randint(x0 + 16, x1 - 16); cy = rng.randint(y0 + 16, y1 - 16)
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(rng.randint(120, 230), rng.randint(60, 150), 60, 140))

def tree(img, cx, cy, r, seed):
    rng = random.Random(seed); d = ImageDraw.Draw(img, "RGBA")
    shadow(img, (cx - r, cy - r, cx + r, cy + r), off=10, a=90, blur=9)
    for i in range(5):
        rr = r - i * 6; ox = rng.randint(-5, 5); oy = rng.randint(-5, 5)
        g = 38 + i * 12
        d.ellipse([cx - rr + ox, cy - rr + oy, cx + rr + ox, cy + rr + oy], fill=(g - 12, g + 32, g - 8, 255))

def grid(img, w, h, label=True):
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, w + 1, G): d.line([x, 0, x, h], fill=(255, 255, 255, 46), width=1)
    for y in range(0, h + 1, G): d.line([0, y, w, y], fill=(255, 255, 255, 46), width=1)
    if label:
        f = F(15, True)
        for i in range(w // G):
            d.text((i * G + 4, 2), str(i + 1), font=f, fill=(255, 255, 255, 170))
        for j in range(h // G):
            d.text((3, j * G + 18), chr(65 + j) if j < 26 else "", font=f, fill=(255, 255, 255, 170))

def tag(img, x, y, text, col=(228, 112, 30), w=None):
    d = ImageDraw.Draw(img, "RGBA"); f = F(20, True)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x + tw + 18, y + 34], 8, fill=(10, 10, 14, 225), outline=col + (255,), width=3)
    d.text((x + 9, y + 5), text, font=f, fill=(255, 255, 255, 255))

def ring(img, cx, cy, r, col, w=5):
    d = ImageDraw.Draw(img, "RGBA"); d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=w)

def title(img, text):
    d = ImageDraw.Draw(img, "RGBA"); f = F(26, True)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([G // 2, img.size[1] - G + 8, G // 2 + tw + 30, img.size[1] - 8], 10, fill=(10, 10, 14, 230))
    d.text((G // 2 + 15, img.size[1] - G + 17), text, font=f, fill=(255, 255, 255, 255))
    f2 = F(16); d.text((G // 2 + 15, img.size[1] - G + 48 - 18), "", font=f2)

# =====================================================================  MAP 1  MARKET STREET  (30 x 20)
def market(gm):
    W, H = 30 * G, 20 * G
    img = noise_base(W, H, (30, 40, 30), 7, 2)
    # river road (cobbles) x 22..25, river x 25..30
    stones(img, (0, 6 * G, 22 * G, 14 * G), (82, 78, 86), 3)
    stones(img, (22 * G, 0, 25 * G, H), (92, 86, 92), 4)
    d = ImageDraw.Draw(img, "RGBA")
    # side lanes: packed earth
    d.rectangle([0, 5 * G, 22 * G, 6 * G], fill=(60, 52, 44, 255)); d.rectangle([0, 14 * G, 22 * G, 15 * G], fill=(60, 52, 44, 255))
    # water
    water = noise_base(5 * G, H, (16, 44, 70), 6, 5); img.paste(water, (25 * G, 0))
    d = ImageDraw.Draw(img, "RGBA"); rng = random.Random(7)
    for _ in range(90):
        x = rng.randint(25 * G + 10, W - 10); y = rng.randint(0, H); l = rng.randint(24, 60)
        d.arc([x, y, x + l, y + 12], 0, 180, fill=(120, 170, 210, 90), width=2)
    d.rectangle([25 * G - 6, 0, 25 * G, H], fill=(70, 66, 72, 255))
    # trees & rocks
    for i, (tx, ty) in enumerate([(1, 1), (5, 1.4), (10, 0.9), (15, 1.5), (20, 1), (2, 18), (7, 18.6), (12, 18), (17, 18.5), (21, 18)]):
        tree(img, int(tx * G), int(ty * G), 48, i)
    # stalls
    cols = [(190, 50, 50), (50, 120, 190), (200, 150, 50), (60, 150, 90), (150, 70, 150), (200, 90, 40)]
    for i, sx in enumerate([2, 7, 12, 17]): stall(img, sx, 3, 3, 2 + (1 if False else 0), cols[i % 6], 10 + i)
    for i, sx in enumerate([4, 9, 14, 18]): stall(img, sx, 15, 3, 2, cols[(i + 2) % 6], 20 + i)
    # food cart
    shadow(img, (10 * G, 9 * G, 12 * G, 10 * G + 35))
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([10 * G, 9 * G, 12 * G, 10 * G + 35], 8, fill=(150, 60, 40, 255), outline=(30, 10, 10, 255), width=3)
    d.rectangle([10 * G + 10, 9 * G + 10, 12 * G - 10, 10 * G + 20], fill=(70, 70, 76, 255))
    for k in range(3): d.ellipse([10 * G + 25 + k * 38, 9 * G + 16, 10 * G + 45 + k * 38, 9 * G + 36], fill=(240, 140, 40, 255))
    d.ellipse([10 * G + 6, 10 * G + 22, 10 * G + 40, 10 * G + 56], fill=(20, 20, 20, 255)); d.ellipse([12 * G - 40, 10 * G + 22, 12 * G - 6, 10 * G + 56], fill=(20, 20, 20, 255))
    # crates, barrels, planters
    for (cx, cy) in [(6, 7), (8, 12), (16, 7), (18, 12), (13, 6.3), (20, 10), (3, 10), (14, 13)]:
        x, y = int(cx * G), int(cy * G); shadow(img, (x, y, x + 55, y + 55), 6, 100, 5)
        d.rectangle([x, y, x + 55, y + 55], fill=(110, 80, 50, 255), outline=(40, 25, 10, 255), width=3)
        d.line([x, y, x + 55, y + 55], fill=(60, 40, 20, 255), width=3); d.line([x + 55, y, x, y + 55], fill=(60, 40, 20, 255), width=3)
    # festival string lights across the street
    pts = []
    for sx in (5, 11, 17):
        x = sx * G
        d.line([x, 3 * G, x, 17 * G], fill=(30, 26, 20, 150), width=3)
        for y in range(int(3.5 * G), 17 * G, 70): pts.append((x, y))
    glow(img, pts, (255, 190, 90), 34, 150, 6)
    # river lanterns
    rl = [(rng.randint(25 * G + 20, W - 20), rng.randint(20, H - 20)) for _ in range(70)]
    glow(img, rl, (255, 150, 70), 22, 130, 5)
    img = img.convert("RGBA")
    if gm:
        grid(img, W, H)
        tag(img, 1 * G + 8, 8 * G + 20, "PARTY STARTS HERE", (80, 200, 120))
        tag(img, 22 * G - 40, 2 * G, "RIVER ROAD: Kaede escapes", (230, 70, 70))
        tag(img, 9 * G + 10, 11 * G - 8, "Food cart: fire, DC 12 Dex, 1d6", (240, 150, 40))
        tag(img, 1 * G + 8, 0 * G + 14, "Stalls: cover (half). Bystanders everywhere", (120, 160, 255))
        d = ImageDraw.Draw(img, "RGBA")
        d.line([4 * G, 7 * G + 34, 22 * G, 7 * G + 34], fill=(230, 70, 70, 220), width=4)
        d.text((9 * G, 7 * G + 38), "about 100 ft", font=F(18, True), fill=(255, 255, 255, 230))
        title(img, "Scene 2 · Market Street · 5 ft per square")
    return img.convert("RGB")

# =====================================================================  MAP 2  SHRINE PATH  (24 x 32)
def shrine(gm):
    W, H = 24 * G, 32 * G
    img = noise_base(W, H, (22, 34, 24), 7, 11)
    d = ImageDraw.Draw(img, "RGBA")
    # river at the bottom
    water = noise_base(W, 3 * G, (16, 44, 70), 6, 12); img.paste(water.convert("RGB"), (0, 29 * G))
    d = ImageDraw.Draw(img, "RGBA"); rng = random.Random(3)
    for _ in range(60):
        x = rng.randint(0, W - 40); y = rng.randint(29 * G + 20, H); d.arc([x, y, x + rng.randint(24, 60), y + 12], 0, 180, fill=(120, 170, 210, 90), width=2)
    # reeds
    for i in range(70):
        x = rng.randint(0, 12 * G); y = rng.randint(27 * G + 20, 29 * G + 10)
        d.line([x, y, x + rng.randint(-8, 8), y - rng.randint(25, 50)], fill=(120, 150, 70, 230), width=3)
    # path (polyline)
    path = [(5.0, 28.8), (6, 24.5), (6.5, 23), (9, 21), (12, 19.5), (12, 16), (10, 13), (10, 9), (12, 6.5), (12, 3)]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    pp = [(x * G, y * G) for x, y in path]
    for i in range(len(pp) - 1):
        ld.line([pp[i], pp[i + 1]], fill=(98, 90, 82, 255), width=3 * G)
    for (x, y) in pp: ld.ellipse([x - 1.5 * G, y - 1.5 * G, x + 1.5 * G, y + 1.5 * G], fill=(98, 90, 82, 255))
    tex = Image.new("RGBA", (W, H), (0, 0, 0, 0)); stones(tex, (0, 0, W, H), (104, 96, 88), 5, (22, 34), 12)
    mask = lay.split()[3]; tex.putalpha(mask); img.alpha_composite(tex)
    d = ImageDraw.Draw(img, "RGBA")
    # trees along both sides
    rng = random.Random(9)
    for i in range(70):
        tx = rng.randint(0, 23 * G); ty = rng.randint(0, 25 * G)
        # keep away from path
        near = min(math.hypot(tx - px, ty - py) for (px, py) in pp)
        if near < 2.2 * G: continue
        tree(img, tx, ty, rng.randint(38, 58), i)
    # stone lantern shrine clearing (roofed) at (8..16, 14..18)
    shadow(img, (8 * G, 14 * G, 16 * G, 18 * G), 12, 120, 10)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([8 * G, 14 * G, 16 * G, 18 * G], fill=(88, 80, 74, 255), outline=(40, 34, 30, 255), width=4)
    stones(img, (8 * G + 4, 14 * G + 4, 16 * G - 4, 18 * G - 4), (96, 88, 82), 31, (24, 34), 10)
    d = ImageDraw.Draw(img, "RGBA")
    for px_ in (8.1, 15.5): d.rectangle([px_ * G, 14.1 * G, px_ * G + 26, 14.1 * G + 26], fill=(60, 36, 30, 255))
    d.rectangle([8 * G, 14 * G, 16 * G, 14 * G + 10], fill=(110, 50, 44, 255))
    for (lx, ly) in [(9, 15), (9, 17), (15, 15), (15, 17), (12, 14.4), (12, 17.6), (10.5, 16), (13.5, 16)]:
        x, y = int(lx * G), int(ly * G); d.rectangle([x - 16, y - 16, x + 16, y + 16], fill=(150, 146, 140, 255), outline=(30, 30, 30, 255), width=3); d.rectangle([x - 7, y - 7, x + 7, y + 7], fill=(60, 56, 52, 255))
    # gate at the top (x 9..15, y 2..4)
    for px_ in (9.2, 14.2): d.rectangle([px_ * G, 2.2 * G, px_ * G + 40, 4.2 * G], fill=(150, 40, 36, 255), outline=(40, 10, 10, 255), width=3)
    d.rectangle([8.6 * G, 1.9 * G, 15.4 * G, 2.5 * G], fill=(170, 46, 40, 255), outline=(40, 10, 10, 255), width=3)
    d.rectangle([9 * G, 2.9 * G, 15 * G, 3.2 * G], fill=(130, 36, 32, 255))
    # prayer slips wall
    for i in range(60):
        x = rng.randint(int(9.2 * G), int(14.6 * G)); y = rng.randint(int(3.4 * G), int(4.4 * G))
        d.rectangle([x, y, x + 8, y + 18], fill=(240, 235, 215, 255))
    # dim lanterns along the path
    dl = []
    for i in range(len(pp) - 1):
        for t in (0.35, 0.8):
            x = pp[i][0] + (pp[i + 1][0] - pp[i][0]) * t + 1.8 * G * (1 if i % 2 else -1); y = pp[i][1] + (pp[i + 1][1] - pp[i][1]) * t
            dl.append((x, y))
    glow(img, dl, (200, 210, 255), 20, 90, 5)
    # mist near the gate
    mist = Image.new("RGBA", (W, H), (0, 0, 0, 0)); md = ImageDraw.Draw(mist)
    for _ in range(40):
        x = rng.randint(6 * G, 18 * G); y = rng.randint(0, 6 * G); r = rng.randint(50, 110)
        md.ellipse([x - r, y - r, x + r, y + r], fill=(220, 230, 240, 38))
    img.alpha_composite(mist.filter(ImageFilter.GaussianBlur(30)))
    # name lantern glow among reeds (player sees a faint lantern, not marked)
    glow(img, [(3.6 * G, 28.4 * G)], (255, 210, 150), 24, 90, 6)
    glow(img, [(10 * G, 14.4 * G)], (210, 230, 255), 20, 70, 4)
    if gm:
        grid(img, W, H)
        tag(img, 0 * G + 10, 25.4 * G, "1  NAME LANTERN: Lore 13 + Sleight of Hand 13", (80, 200, 120))
        tag(img, 7 * G, 12.8 * G, "2  STONE LANTERN: Str 14 or Intimidation 14", (80, 200, 120))
        tag(img, 7.3 * G, 5 * G, "3  LANTERN OF NAMES: Insight 15", (80, 200, 120))
        tag(img, 7 * G, 29.2 * G, "Start: festival side (river bank)", (120, 160, 255))
        tag(img, 13.2 * G, 0 * G + 12, "To the Sealed Hall", (230, 70, 70))
        title(img, "Scene 3 · Shrine Path · 5 ft per square")
    return img.convert("RGB")

# =====================================================================  MAP 3  SEALED HALL  (24 x 20)
def hall(gm):
    W, H = 24 * G, 20 * G
    img = noise_base(W, H, (44, 46, 58), 6, 21)
    stones(img, (0, 0, W, H), (60, 62, 76), 22, (30, 52), 10)
    d = ImageDraw.Draw(img, "RGBA")
    # walls: thick carved border
    d.rectangle([0, 0, W, G], fill=(22, 22, 30, 255)); d.rectangle([0, H - G // 2, W, H], fill=(22, 22, 30, 255))
    d.rectangle([0, 0, G, H], fill=(22, 22, 30, 255)); d.rectangle([W - G, 0, W, H], fill=(22, 22, 30, 255))
    for k in range(3, 22, 3):
        d.rectangle([k * G, 0, k * G + 40, G - 10], fill=(34, 34, 46, 255), outline=(10, 10, 14, 255)); d.rectangle([k * G, H - G // 2 + 6, k * G + 40, H], fill=(34, 34, 46, 255))
    # entrance steps at south
    for s in range(4):
        d.rectangle([10 * G, H - G // 2 - (s + 1) * 12, 14 * G, H - G // 2 - s * 12], fill=(70 + s * 8, 70 + s * 8, 84 + s * 8, 255), outline=(20, 20, 26, 255))
    # altar / dais at north
    d.rectangle([9 * G, G, 15 * G, 3 * G], fill=(74, 70, 86, 255), outline=(14, 14, 20, 255), width=4)
    d.rectangle([11 * G, G + 10, 13 * G, 1.8 * G], fill=(120, 36, 36, 255), outline=(14, 10, 10, 255), width=3)
    # pillars
    for (px, py) in [(4, 4), (18, 4), (4, 14), (18, 14), (4, 9), (19, 9)]:
        x, y = px * G, py * G; shadow(img, (x, y, x + 2 * G - 14, y + 2 * G - 14), 12, 130, 9)
        d.rounded_rectangle([x, y, x + 2 * G - 14, y + 2 * G - 14], 10, fill=(96, 98, 112, 255), outline=(20, 20, 28, 255), width=4)
        d.ellipse([x + 22, y + 22, x + 2 * G - 36, y + 2 * G - 36], outline=(60, 62, 76, 255), width=3)
    # sigil circle
    cx, cy = 12 * G, 10 * G
    for r, w in [(5.6 * G, 6), (5.0 * G, 3), (3.5 * G, 3)]: d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(200, 205, 230, 190), width=w)
    for k in range(12):
        a = k * math.pi / 6; x1 = cx + math.cos(a) * 3.5 * G; y1 = cy + math.sin(a) * 3.5 * G; x2 = cx + math.cos(a + math.pi * 5 / 6) * 3.5 * G; y2 = cy + math.sin(a + math.pi * 5 / 6) * 3.5 * G
        d.line([x1, y1, x2, y2], fill=(200, 205, 230, 70), width=2)
    # crack in the floor where the Menos rises (2x2 at x 11..13, y 9..11)
    d.polygon([(cx - 70, cy), (cx - 30, cy - 80), (cx + 10, cy - 36), (cx + 60, cy - 90), (cx + 80, cy), (cx + 40, cy + 70), (cx - 10, cy + 40), (cx - 50, cy + 80)], fill=(8, 6, 10, 255))
    d.line([(cx - 70, cy), (cx - 130, cy + 30)], fill=(8, 6, 10, 255), width=6); d.line([(cx + 80, cy), (cx + 150, cy - 30)], fill=(8, 6, 10, 255), width=6)
    # lanterns on the ring (12)
    ring_pts = []
    for k in range(12):
        a = k * math.pi / 6 - math.pi / 2; ring_pts.append((cx + math.cos(a) * 5.0 * G, cy + math.sin(a) * 5.0 * G))
    glow(img, ring_pts, (225, 235, 255), 40, 170, 9)
    glow(img, [(cx, cy)], (160, 70, 255), 60, 70, 3)
    # wall braziers
    glow(img, [(2 * G, 3 * G), (22 * G, 3 * G), (2 * G, 16 * G), (22 * G, 16 * G)], (255, 160, 80), 36, 120, 7)
    # mist
    rng = random.Random(4); mist = Image.new("RGBA", (W, H), (0, 0, 0, 0)); md = ImageDraw.Draw(mist)
    for _ in range(30):
        x = rng.randint(0, W); y = rng.randint(0, H); r = rng.randint(50, 100); md.ellipse([x - r, y - r, x + r, y + r], fill=(210, 220, 240, 26))
    img.alpha_composite(mist.filter(ImageFilter.GaussianBlur(26)))
    if gm:
        grid(img, W, H)
        d = ImageDraw.Draw(img, "RGBA")
        d.rectangle([11 * G, 9 * G, 13 * G, 11 * G], outline=(230, 70, 70, 255), width=5)
        tag(img, 13.2 * G, 11.3 * G, "MENOS (2x2) starts here", (230, 70, 70))
        d.rectangle([12 * G - 30, 3 * G + 10, 12 * G + 30, 3 * G + 50], outline=(230, 150, 40, 255), width=5)
        tag(img, 13.2 * G, 3.1 * G, "HAYAMI starts here (30 ft from Menos)", (240, 150, 40))
        tag(img, 1.2 * G, 18.4 * G, "ENTRANCE: party enters", (80, 200, 120))
        tag(img, 1.2 * G, 1.3 * G, "12 ring lanterns: 3 actions to snuff, DC 14", (120, 160, 255))
        for k, (x, y) in enumerate(ring_pts):
            d.text((x - 6, y - 36), str(k + 1), font=F(16, True), fill=(255, 255, 255, 230))
        title(img, "Scene 4 · The Sealed Hall · 5 ft per square")
    return img.convert("RGB")

if __name__ == "__main__":
    for nm, fn in [("1_Market_Street", market), ("2_Shrine_Path", shrine), ("3_Sealed_Hall", hall)]:
        fn(False).save(f"{OUT}/maps/{nm}_players.png", optimize=True)
        fn(True).save(f"{OUT}/maps/{nm}_GM.png", optimize=True)
        print(nm)
