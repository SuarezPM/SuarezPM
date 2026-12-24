"""The header: a room with books, music, two screens, a knight's helmet and a pirate flag. 320 x 128 pixels, day and night."""
import math, random
from PIL import Image, ImageDraw

W, H, FLOOR, N = 320, 128, 104, 24
THEME = {
    "night": dict(wall="#2b2650", wall2="#312b5a", trim="#1d1938", base="#3a3168", floor="#5a3a3c", floor2="#4b2f36", gap="#392430",
                  sky=("#10143a", "#1a2050", "#2a2f6b", "#46407f"), sea="#1b2a5c", sea2="#4d6bb0", city="#0c0f2b", lit="#ffd36b",
                  orb="#fff3c9", orb2="#e3cf98", frame="#8a5a3c", frame2="#6b432f", curtain="#8c2f45", curtain2="#6e2239", rug="#6b2a4a", rug2="#8f3b58"),
    "day": dict(wall="#f1dfc0", wall2="#ead5b2", trim="#c9ac84", base="#dcc198", floor="#c08a5a", floor2="#b27d50", gap="#94643f",
                sky=("#6cc3f2", "#8fd3f6", "#b5e3f8", "#dff3f7"), sea="#3f8fc9", sea2="#c9ecfa", city="#7ba3bd", lit="#a9c8d8",
                orb="#fff2a8", orb2="#ffd95e", frame="#a8693f", frame2="#84502f", curtain="#d95763", curtain2="#b8414f", rug="#b4485e", rug2="#d3667a")}
BOOKS = ["#c8473f", "#e0903a", "#e8c65a", "#5e9e56", "#3f8f8a", "#4a72b8", "#7a56a8", "#b65a8a", "#d9cdb0", "#8a4a34", "#36506e"]


def rgb(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
def mix(a, b, t): return tuple(round(x + (y - x) * t) for x, y in zip(a, b))
def shade(c, t): return mix(rgb(c), (0, 0, 0) if t < 0 else (255, 255, 255), abs(t))


def sprite(im, x, y, rows, pal):
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c in pal and 0 <= x + i < W and 0 <= y + j < H: im.putpixel((x + i, y + j), rgb(pal[c]) if isinstance(pal[c], str) else pal[c])


def frame(theme, f):
    t, night, rng = THEME[theme], theme == "night", random.Random(5)
    im = Image.new("RGB", (W, H), rgb(t["wall"])); d = ImageDraw.Draw(im)
    R = lambda x, y, w, h, c: d.rectangle((x, y, x + w - 1, y + h - 1), fill=rgb(c) if isinstance(c, str) else c)
    # wall and floor
    for x in range(0, W, 16): R(x, 0, 8, FLOOR, t["wall2"])
    R(0, FLOOR - 14, W, 14, t["base"]); R(0, FLOOR - 15, W, 1, t["trim"]); R(0, FLOOR - 2, W, 2, t["trim"])
    for y in range(FLOOR, H, 6):
        R(0, y, W, 6, t["floor"] if (y // 6) % 2 else t["floor2"]); R(0, y, W, 1, t["gap"])
        for x in range((y * 7) % 40, W, 44): R(x, y, 1, 6, t["gap"])
    # rug
    R(108, 111, 136, 12, t["rug"]); R(104, 113, 144, 8, t["rug"]); R(110, 113, 132, 1, t["rug2"]); R(110, 120, 132, 1, t["rug2"])
    for x in range(114, 240, 8): R(x, 116, 4, 2, t["rug2"])

    # window: sky, moon or sun, the sea and a tower
    wx, wy, ww, wh = 96, 14, 60, 50
    R(wx - 3, wy - 3, ww + 6, wh + 6, t["frame2"]); R(wx - 2, wy - 2, ww + 4, wh + 4, t["frame"])
    for i, c in enumerate(t["sky"]): R(wx, wy + i * 10, ww, 10, c)
    for i in range(3):  # dither between the bands
        for x in range(wx + i % 2, wx + ww, 2): R(x, wy + 9 + i * 10, 1, 1, t["sky"][i + 1])
    if night:
        for k in range(16):
            x, y = wx + 2 + rng.randrange(ww - 4), wy + 1 + rng.randrange(24)
            if (f + k * 5) % N > 3: R(x, y, 1, 1, "#ffffff" if k % 3 else "#aab4ff")
    d.ellipse((wx + 40, wy + 4, wx + 51, wy + 15), fill=rgb(t["orb"]))
    if night:
        R(wx + 43, wy + 7, 2, 2, t["orb2"]); R(wx + 47, wy + 10, 2, 1, t["orb2"]); R(wx + 45, wy + 12, 1, 1, t["orb2"])
    else:
        cx = wx + 4 + (f // 6) % 4
        R(cx, wy + 8, 14, 3, "#ffffff"); R(cx + 3, wy + 6, 7, 2, "#ffffff"); R(cx + 20, wy + 18, 10, 2, "#ffffff")
    R(wx, wy + 40, ww, 10, t["sea"])
    for k in range(7): R(wx + (k * 9 + (f // 4) * (1 if k % 2 else -1)) % (ww - 5), wy + 42 + k % 4 * 2, 4, 1, t["sea2"])
    city = t["city"]
    for x, w, h in [(0, 6, 8), (6, 5, 12), (11, 4, 6), (29, 6, 9), (35, 5, 5)]: R(wx + x, wy + 40 - h, w, h, city)
    R(wx + 16, wy + 20, 12, 20, city); R(wx + 18, wy + 15, 8, 5, city); R(wx + 20, wy + 11, 4, 4, city); R(wx + 21, wy + 7, 2, 4, city)
    R(wx + 16, wy + 17, 2, 3, city); R(wx + 26, wy + 17, 2, 3, city)
    for x, y in [(18, 23), (21, 23), (24, 23), (18, 27), (24, 27), (21, 31), (18, 35), (24, 35), (21, 17), (2, 34), (8, 31), (31, 33)]:
        if (x * 3 + y + f // 8) % 5 or not night: R(wx + x, wy + y, 1, 2, t["lit"])
    R(wx + ww // 2 - 1, wy, 2, wh, t["frame"]); R(wx, wy + 25, ww, 2, t["frame"]); R(wx - 5, wy + wh + 2, ww + 10, 3, t["frame"]); R(wx - 5, wy + wh + 4, ww + 10, 1, t["frame2"])
    for side in (0, 1):  # curtains
        for k in range(9):
            x = wx - 6 + k if side == 0 else wx + ww + 5 - k
            R(x, wy - 5, 1, 50 - (k // 3) * 5, t["curtain"] if k % 3 else t["curtain2"])
    R(wx - 10, wy - 7, ww + 20, 2, t["frame2"])

    # bookshelf
    bx, by, bw, bh = 10, 16, 68, 88
    R(bx, by, bw, bh, "#6b3f2a"); R(bx + 3, by + 3, bw - 6, bh - 6, "#3a2119")
    rng = random.Random(12)
    for s in range(4):
        y0 = by + 3 + s * 21; floor = y0 + 18
        x = bx + 4
        while x < bx + bw - 7:
            w = rng.choice([2, 3, 3, 4]); h = rng.randrange(10, 16); c = rng.choice(BOOKS)
            if (s == 0 and x > bx + 38) or (s == 2 and bx + 24 < x < bx + 44) or (s == 3 and x > bx + 46): x += 1; continue
            R(x, floor - h, w, h, c); R(x, floor - h, 1, h, shade(c, .22)); 
            if w > 2: R(x + 1, floor - h + 3, w - 1, 1, shade(c, .45)); R(x + 1, floor - 3, w - 1, 1, shade(c, -.3))
            x += w
        R(bx + 2, floor, bw - 4, 3, "#8a5638"); R(bx + 2, floor + 2, bw - 4, 1, "#54301f")
    R(bx, by, 1, bh, "#8a5638"); R(bx - 1, by - 2, bw + 2, 3, "#8a5638"); R(bx - 1, by, bw + 2, 1, "#54301f")
    sprite(im, bx + 45, by + 5, [  # a knight's helmet
        "......rr....", ".....rrrr...", "....rrsrr...", "...sssssss..", "..sSssssssd.", "..sSsssssdd.", "..skkkkkkkd.", "..sSkskskdd.", "..sSssssddd.",
        "..sSkskskdd.", "...sssssdd..", "...sSssssd..", "..ssssssddd.", ".sSSsssssddd", ".ddddddddddd"],
        dict(r="#d6453f", s="#b9c3d0", S="#eef3f8", d="#7d8a9c", k="#1c2130"))
    sprite(im, bx + 27, by + 49, [  # a plant
        "....g..g....", ".g..gG.g.g..", "..gGgGgGg...", "g.gGGgGg.gg.", ".gGgGGgGGg..", "..gGgGgGg...", "...gGGGg....", "....pppp....", "...pppppp...", "...pPPPPp...", "....pppp....", "....pppp...."],
        dict(g="#58b368", G="#2f7d4f", p="#c96b43", P="#e58b5c"))
    sprite(im, bx + 50, by + 76, ["..wwwww..", ".wwwwwww.", ".wkkwkkw.", ".wkkwkkw.", ".wwwkwww.", "..wwwww..", "..wkwkw..", "..wwwww.."], dict(w="#efe6cf", k="#2a1c22"))

    # pirate flag, sword and shield on the wall
    fx, fy = 252, 14
    R(fx - 2, fy - 2, 1, 32, "#8a5638")
    for x in range(36):
        dy = round(math.sin((x / 6) - f / N * 2 * math.pi) * 1.3 * x / 36)
        R(fx + x, fy + dy, 1, 22, "#15141d" if (x + f // 3) % 12 > 2 else "#23222f")
    sway = round(math.sin(2.6 - f / N * 2 * math.pi) * .7)
    sprite(im, fx + 11, fy + 3 + sway, ["...wwwwwww...", "..wwwwwwwww..", "..wkkwwwkkw..", "..wkkwwwkkw..", "..wwwwkwwww..", "...wwwwwww...", "w...wkwkw...w", "ww..wwwww..ww", "..ww.....ww..", "....wwwww....", "..ww.....ww..", "ww.........ww", "w...........w"],
           dict(w="#f3efe2", k="#15141d"))
    sprite(im, 298, 16, ["ssssssssssssss", "sbbbbbbyyyyyys", "sbbbbbbyyyyyys", "sbbwbbbyykyyys", "sbwwwbbykkkyys", "sbbwbbbyykyyys", "sbbbbbbyyyyyys", "syyyyyybbbbbbs", "syyyyyybbbbbbs", ".syykyybbwbbs.", ".sykkkybwwwbs.", "..sykyybbwbs..", "..syyyybbbbs..", "...syyybbbs...", "....syybbs....", ".....sybs.....", "......ss......"],
           dict(s="#c9d2dd", b="#3f6fb5", y="#e6b93f", w="#f4f6f8", k="#8a5a1f"))

    # desk
    dx, dy, dw = 124, 78, 118
    R(dx, dy, dw, 4, "#a8693f"); R(dx, dy, dw, 1, "#c98a55"); R(dx, dy + 4, dw, 1, "#5d3826")
    for x in (dx + 3, dx + dw - 7): R(x, dy + 5, 4, 28, "#7a4a30"); R(x, dy + 5, 1, 28, "#a8693f")
    R(dx + dw - 32, dy + 5, 25, 20, "#8a5638"); R(dx + dw - 30, dy + 7, 21, 7, "#a8693f"); R(dx + dw - 30, dy + 16, 21, 7, "#a8693f")
    R(dx + dw - 21, dy + 10, 3, 1, "#e6b93f"); R(dx + dw - 21, dy + 19, 3, 1, "#e6b93f")
    # left screen: a corridor with a door, and a shot now and then
    mx, my = 134, 46
    R(mx, my, 40, 28, "#1b1d27"); R(mx, my, 40, 1, "#3b4052"); R(mx + 16, my + 28, 8, 3, "#1b1d27"); R(mx + 11, my + 31, 18, 1, "#3b4052")
    R(mx + 2, my + 2, 36, 23, "#4a332a"); R(mx + 2, my + 2, 36, 7, "#2b2222"); R(mx + 2, my + 17, 36, 8, "#5e4a38")
    for k in range(7): R(mx + 2 + k, my + 2 + k, 1, 23 - 2 * k, shade("#7a4a34", -k * .06)); R(mx + 37 - k, my + 2 + k, 1, 23 - 2 * k, shade("#7a4a34", -k * .06))
    R(mx + 13, my + 7, 14, 12, "#a02420"); R(mx + 14, my + 8, 12, 11, "#c6332c"); R(mx + 19, my + 8, 1, 11, "#7c1a18"); R(mx + 15, my + 12, 3, 2, "#ffd36b")
    shot = f % 12 in (2, 3)
    if shot: R(mx + 18, my + 15, 5, 5, "#ffe48a"); R(mx + 19, my + 13, 3, 9, "#ffb03a"); R(mx + 16, my + 17, 9, 1, "#ffb03a")
    R(mx + 18, my + 20 + (1 if shot else 0), 5, 5, "#8f98a8"); R(mx + 19, my + 19 + (1 if shot else 0), 3, 2, "#c9d2dd")
    R(mx + 2, my + 24, 36, 2, "#6d727e"); R(mx + 4, my + 24, 5, 1, "#e04a3f"); R(mx + 30, my + 24, 5, 1, "#e04a3f"); R(mx + 18, my + 23, 4, 3, "#e2a77f")
    # right screen: code that scrolls
    nx, ny = 194, 48
    R(nx, ny, 36, 26, "#1b1d27"); R(nx, ny, 36, 1, "#3b4052"); R(nx + 14, ny + 26, 8, 3, "#1b1d27"); R(nx + 9, ny + 29, 18, 1, "#3b4052")
    R(nx + 2, ny + 2, 32, 21, "#10131f")
    code = [(0, 9, "#c792ea"), (2, 14, "#82aaff"), (4, 11, "#7fd6a4"), (4, 17, "#e6e9f2"), (6, 9, "#ffcb6b"), (4, 6, "#e6e9f2"), (2, 4, "#c792ea"), (0, 0, "#000000"), (0, 12, "#7fd6a4"), (2, 18, "#82aaff"), (2, 10, "#ffcb6b"), (0, 3, "#c792ea")]
    for k in range(9):
        a, w, c = code[(k + f // 4) % 12]
        if w: R(nx + 4 + a, ny + 4 + k * 2, w, 1, c)
    # lamp, mate, keyboard
    R(238, 74, 1, 4, "#15141d")
    R(230, 77, 9, 1, "#d6453f"); R(234, 62, 1, 15, "#d6453f"); R(229, 58, 10, 1, "#d6453f"); R(228, 59, 12, 3, "#d6453f"); R(230, 62, 8, 1, "#ffe48a" if night else "#f0e2c0")
    sprite(im, 126, 68, ["....m..", "...m...", "..bmbb.", ".bggggb", ".bBbbbb", ".bBbbbb", "..bbbb.", "..bbb..", "..bbbb.", "......."][:10], dict(m="#c9d2dd", b="#7a4a2c", B="#a86a42", g="#5e9e56"))
    for k in range(3):
        if (f + k * 8) % N < 16: R(129 + round(math.sin((f + k * 8) / 3)), 66 - ((f + k * 8) % N) // 3, 1, 1, "#ffffff" if night else "#ffffff")

    # Pablo from behind, with headphones, in his chair
    bob = 1 if f % 12 in (5, 6, 7) else 0
    cx = 184
    hair, hair2, skin, hood, hood2 = "#3b2620", "#553629", "#e0a47c", "#3f7f7a", "#2f625f"
    d.rounded_rectangle((cx - 8, 55 + bob, cx + 7, 72 + bob), 5, fill=rgb(hair)); R(cx - 6, 57 + bob, 5, 2, hair2); R(cx - 7, 60 + bob, 2, 5, hair2)
    R(cx - 4, 71 + bob, 8, 5, skin); R(cx - 4, 73 + bob, 8, 1, shade(skin, -.2))
    d.arc((cx - 10, 52 + bob, cx + 9, 74 + bob), 180, 360, fill=rgb("#e8e4da"), width=2)
    R(cx - 12, 62 + bob, 4, 8, "#d6453f"); R(cx + 8, 62 + bob, 4, 8, "#d6453f"); R(cx - 12, 63 + bob, 1, 6, "#8c2a28"); R(cx + 11, 63 + bob, 1, 6, "#8c2a28")
    d.rounded_rectangle((cx - 17, 76, cx + 16, 104), 6, fill=rgb(hood)); R(cx - 9, 74, 18, 5, hood2); R(cx - 7, 73, 14, 2, hood); R(cx - 17, 86, 2, 16, hood2); R(cx + 15, 86, 2, 16, hood2)
    arm = 1 if f % 4 < 2 else 0
    R(cx - 24, 82 - arm, 9, 5, hood); R(cx + 15, 81 + arm, 9, 5, hood); R(cx - 27, 80 - arm, 4, 4, skin); R(cx + 23, 79 + arm, 4, 4, skin)
    d.rounded_rectangle((cx - 14, 84, cx + 13, 108), 4, fill=rgb("#23222f")); d.rounded_rectangle((cx - 12, 86, cx + 11, 105), 3, fill=rgb("#34334a")); R(cx - 12, 95, 24, 1, "#23222f")
    R(cx - 2, 108, 4, 6, "#23222f"); R(cx - 12, 114, 24, 2, "#23222f"); 
    for x in (cx - 12, cx - 1, cx + 9): R(x, 116, 3, 2, "#15141d")

    # the record player and its records
    px, py = 254, 80
    R(px, py + 4, 56, 24, "#7a4a30"); R(px, py + 4, 56, 1, "#a8693f"); R(px + 2, py + 8, 25, 17, "#3a2119"); R(px + 29, py + 8, 25, 17, "#23222f")
    x = px + 3
    for k in range(11): R(x, py + 9 + k % 3, 2, 16 - k % 3, BOOKS[(k * 4) % 11]); x += 2
    d.ellipse((px + 34, py + 10, px + 48, py + 24), fill=rgb("#3b4052")); d.ellipse((px + 38, py + 14, px + 44, py + 20), fill=rgb("#15141d")); R(px + 40, py + 16, 2, 2, "#8f98a8")
    R(px + 3, py + 28, 3, 3, "#54301f"); R(px + 50, py + 28, 3, 3, "#54301f")
    R(px + 6, py - 1, 40, 5, "#b9793f"); R(px + 6, py - 1, 40, 1, "#dba062")
    d.ellipse((px + 9, py - 5, px + 33, py), fill=rgb("#15141d")); d.ellipse((px + 17, py - 4, px + 25, py - 1), fill=rgb("#d6453f")); R(px + 21, py - 3, 1, 1, "#f3efe2")
    a = f / N * 4 * math.pi
    for s in (0, math.pi): R(round(px + 21 + math.cos(a + s) * 9), round(py - 2.5 + math.sin(a + s) * 1.6), 2, 1, "#6d7590")
    R(px + 38, py - 6, 2, 6, "#c9d2dd"); R(px + 29, py - 6, 10, 1, "#c9d2dd"); R(px + 28, py - 6, 2, 2, "#e8e4da")
    note = ["..nnn", "..n.n", "..n.n", "nnnnn", "nn.nn"]
    for k, c in enumerate(["#ffd36b", "#7fd6a4", "#ff8fa3"]):
        p = (f + k * 8) % N
        if p < 20: sprite(im, px + 12 + k * 9 + round(math.sin(p / 3 + k) * 2), py - 12 - p, note if k % 2 == 0 else ["..n", "..nn", "..n", "nnn", "nn."], dict(n=c if night else shade(c, -.25)))

    # the cat asleep on the rug
    kx, ky = 216, 108
    up = 1 if f % N < 12 else 0
    d.rounded_rectangle((kx, ky + 1 - up, kx + 23, ky + 9), 4, fill=rgb("#e8944a")); R(kx + 6, ky + 1 - up, 2, 4, "#b9672c"); R(kx + 11, ky + 1 - up, 2, 4, "#b9672c"); R(kx + 16, ky + 2 - up, 2, 4, "#b9672c")
    sprite(im, kx - 5, ky, ["o...o....", "oo.oo....", "ooooooo..", "ooooooo..", "kkokkooo.", ".ooooooo."], dict(o="#f0a55c", k="#5d3018", p="#f3b6a8"))
    R(kx + 21, ky + 7, 6, 3, "#e8944a"); R(kx + 25, ky + 5, 2, 3, "#b9672c")

    if night: im = light(im, f)
    return im


def light(im, f):
    """Stepped pools of light: the lamp, the two screens and the moon."""
    px = im.load()
    glow = 1.35 if f % 12 in (2, 3) else 1
    lamps = [(234, 63, 46, (1.15, .62, .10)), (154, 62, 34, (.62 * glow, .26 * glow, .08)), (212, 62, 32, (.10, .28, .50)), (142, 34, 40, (.10, .16, .34))]
    for y in range(H):
        for x in range(W):
            gain = [.84, .84, .88]
            for lx, ly, rad, col in lamps:
                q = 1 - math.hypot(x - lx, (y - ly) * 1.1) / rad
                if q > 0:
                    q = int(q * 4 + (.5 if (x + y) % 2 else .28)) / 4  # few steps, with a dithered edge
                    for i in range(3): gain[i] += col[i] * q
            px[x, y] = tuple(min(255, int(c * g)) for c, g in zip(px[x, y], gain))
    return im


if __name__ == "__main__":
    import sys
    out, scale = sys.argv[1], 4
    for theme in THEME:
        fr = [frame(theme, f).resize((W * scale, H * scale), Image.NEAREST) for f in range(N)]
        fr[0].save(f"{out}/room-{theme}.webp", save_all=True, append_images=fr[1:], duration=130, loop=0, lossless=True, method=4)
