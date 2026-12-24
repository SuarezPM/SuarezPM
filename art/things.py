"""The project cards, the small icons and the footer, in the palette of the room."""
import math, pathlib, sys
from PIL import Image, ImageDraw
from room import rgb, shade, THEME

PAL = dict(k="#15141d", K="#2a2838", w="#f3efe2", W="#ffffff", s="#b9c3d0", S="#eef3f8", d="#7d8a9c", r="#d6453f", R="#8c2a28", y="#e6b93f", Y="#ffe48a",
           o="#e8944a", O="#b9672c", b="#3f6fb5", B="#274a80", g="#58b368", G="#2f7d4f", t="#3f7f7a", T="#2f625f", n="#8a5638", N="#54301f", m="#a8693f", p="#f3b6a8", c="#d9cdb0", C="#b8a982", v="#7a56a8")


def put(im, x, y, rows):
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch in PAL and 0 <= x + i < im.width and 0 <= y + j < im.height: im.putpixel((x + i, y + j), rgb(PAL[ch]) + ((255,) if im.mode == "RGBA" else ()))


def big(im, x, y, rows, k=2):
    one = Image.new("RGBA", (max(map(len, rows)), len(rows)), (0, 0, 0, 0)); put(one, 0, 0, rows)
    one = one.resize((one.width * k, one.height * k), Image.NEAREST); im.paste(one, (x, y), one)


def canvas(bg, bg2):
    im = Image.new("RGB", (96, 56), rgb(bg)); d = ImageDraw.Draw(im)
    for x in range(0, 96, 12): d.rectangle((x, 0, x + 5, 55), fill=rgb(bg2))
    return im, d, lambda x, y, w, h, c: d.rectangle((x, y, x + w - 1, y + h - 1), fill=rgb(PAL.get(c, c)))


KNIGHT = ["......rr.....", ".....rrrr....", "....rrsrr....", "...sssssss...", "..sSssssssd..", "..sSsssssdd..", "..skkkkkkkd..", "..sSkskskdd..", "..sSsssssdd..", "...sssssdd...", "..bbyyybbbs..", ".sbbbybbbbss.", ".ssbbybbbbdd.", ".ssbbybbbbdd.", "..dbbbbbbbd..", "...ssd.ssd...", "...ssd.ssd...", "..kkkk.kkkk.."]
CAT = ["o.....o......", "oo...oo......", "ooooooo......", "okoookoo.....", "oopppooo.....", ".oooooo......", "..oooooo.....", "..ooooooo..o.", "..oOooOoo..oo", "..oooooooo..o", "..oooooooo.oo", "..oo.ooooooo.", "..pp.ppooo..."]
CUP = ["yyyyyyyyyyy", "y.yYyyyyO.y", "y.yYyyyyO.y", "yyyYyyyyOyy", "...yYyyO...", "....yyO....", ".....y.....", ".....y.....", "...nnnnn...", "...nNNNn..."]
PAD = ["....kkkk........kkkk....", "..kkWWWWkkkkkkkkWWWWkk..", ".kWWkWWWWWWWWWWWWWWgWWk.", ".kWkkkWWWkkkkkkWWrWWbWk.", "kWWWkWWWWkbbbbkWWWWyWWWk", "kWWWWWWWWkkkkkkWWWWWWWWk", "kWWWWWkkkWWWWWWkkkWWWWWk", "kWWWWWkdkWWkkWWkdkWWWWWk", "kWWWWWkkkkkkkkkkkkWWWWWk", "kSWWWWk..........kWWWWSk", ".kSWWk............kWWSk.", "..kkk..............kkk.."]


def cards(out):
    im, d, R = canvas("#33405e", "#38466a")  # agentguard: a knight at the gate
    R(0, 46, 96, 10, "#55616f"); [R(x, 46, 1, 10, "#434d5a") for x in range(6, 96, 14)]; R(0, 46, 96, 1, "#76838f")
    R(28, 8, 52, 38, "#7d8a9c"); [R(28 + 8 * k, 4, 5, 4, "#7d8a9c") for k in range(7)]
    for y in range(12, 46, 6): R(28, y, 52, 1, "#667385"); [R(x, y - 6, 1, 6, "#667385") for x in range(30 + (y // 6 % 2) * 6, 80, 12)]
    R(42, 18, 24, 28, "k"); d.pieslice((42, 10, 65, 30), 180, 360, fill=rgb(PAL["k"]))
    for x in range(44, 66, 5): top = 12 if 47 < x < 62 else 17; R(x, top, 2, 46 - top, "#a5b0be")
    for y in (20, 28, 36): R(42, y, 24, 1, "#a5b0be")
    big(im, 6, 12, KNIGHT)
    im.save(out / "_agentguard.png")

    im, d, R = canvas("#f0c987", "#edc27a")  # kitty-code: a cat at a small machine
    R(0, 44, 96, 12, "m"); R(0, 44, 96, 1, "#c98a55"); R(0, 50, 96, 1, "n")
    R(40, 12, 40, 28, "c"); R(40, 12, 40, 2, "w"); R(40, 38, 40, 2, "C"); R(44, 16, 32, 19, "k"); R(52, 40, 16, 4, "C")
    for k, (x, w, c) in enumerate([(0, 8, "g"), (3, 14, "Y"), (3, 10, "w"), (6, 16, "g"), (3, 7, "o"), (0, 4, "g")]): R(47 + x, 18 + k * 3, w, 1, c)
    R(52, 33, 3, 1, "w"); big(im, 8, 19, CAT)
    im.save(out / "_kitty.png")

    im, d, R = canvas("#2f6f6b", "#347873")  # codesearch: a magnifier over the books
    R(0, 42, 96, 3, "m"); R(0, 45, 96, 11, "N"); R(0, 45, 96, 1, "k"); x = 6
    for k in range(22):
        w, h = 3 + k * 7 % 3, 18 + k * 11 % 12; c = ["r", "y", "b", "c", "o", "v", "g", "n"][k * 3 % 8]
        if x + w > 91: break
        R(x, 42 - h, w, h, c); R(x, 42 - h, 1, h, "#ffffff" if False else "w") if k % 4 == 0 else None; R(x + 1, 45 - h, w - 1, 1, "Y"); x += w
    d.ellipse((43, 9, 69, 35), fill=rgb("#e9f4f1"), outline=rgb(PAL["k"]), width=3); d.arc((45, 11, 67, 33), 190, 260, fill=rgb(PAL["W"]), width=2)
    for k, (a, w, c) in enumerate([(0, 9, "v"), (2, 12, "b"), (2, 8, "G"), (0, 5, "r")]): R(50 + a, 16 + k * 4, w, 2, c)
    for k in range(13): R(65 + k, 31 + k, 4, 3, "k" if k < 3 else "n"); 
    im.save(out / "_codesearch.png")

    im, d, R = canvas("#6d3a5c", "#743f63")  # sealchain: a sealed letter
    R(26, 8, 44, 42, "#4f2843"); R(24, 6, 44, 42, "c"); R(24, 6, 44, 1, "w"); R(24, 46, 44, 2, "C"); R(22, 4, 48, 4, "w"); R(22, 7, 48, 1, "C")
    for k, w in enumerate([30, 34, 26, 32, 18]): R(30, 13 + k * 4, w, 1, "n")
    d.ellipse((50, 30, 66, 46), fill=rgb(PAL["R"])); d.ellipse((51, 30, 65, 44), fill=rgb(PAL["r"])); put(im, 54, 34, ["....Y....", "...YYY...", ".YYYYYYY.", "..YYYYY..", "..YY.YY..", "..Y...Y.."]); R(52, 45, 4, 7, "R"); R(60, 45, 4, 7, "R")
    for k in range(3):
        for sx in (3 + k * 7, 70 + k * 8): d.rounded_rectangle((sx, 25, sx + 8, 30), 2, outline=rgb(PAL["y"] if k % 2 else PAL["Y"]))
    im.save(out / "_sealchain.png")

    im, d, R = canvas("#2c3f7d", "#304587")  # AnyPS5: a pad
    for x, y in [(8, 8), (84, 12), (14, 40), (80, 42), (50, 5)]: R(x, y, 2, 2, "#5b74c4")
    big(im, 9, 24, ["....kkk..", "...kkkkk.", "...kWkWk.", "...kyyyk.", "..kkwwwkk", ".kkwwwwwk", ".kkwwwwwk", ".kkwwwwwk", "..kwwwwk.", ".yyy.yyy."])
    big(im, 34, 22, PAD)
    im.save(out / "_anyps5.png")

    im, d, R = canvas("#1f5e78", "#236782")  # Synthex: a net of pages, signed
    pages = [(10, 10), (12, 34), (70, 8), (72, 34)]
    for x, y in pages: d.line((48, 28, x + 7, y + 7), fill=rgb("#7fc4d8"), width=1)
    for x, y in pages: R(x, y, 14, 14, "w"); R(x, y, 14, 3, "r" if x < 40 else "y"); [R(x + 2, y + 5 + 3 * k, 9 - k * 2, 1, "d") for k in range(3)]
    R(37, 16, 22, 24, "k"); R(38, 17, 20, 22, "S"); R(38, 17, 20, 4, "t"); put(im, 42, 24, ["........gg", ".......gg.", "gg....gg..", ".gg..gg...", "..gggg....", "...gg....."])
    im.save(out / "_synthex.png")
    for f in out.glob("_*.png"):
        Image.open(f).resize((96 * 5, 56 * 5), Image.NEAREST).quantize(48).save(out / f"card-{f.name[1:]}", optimize=True); f.unlink()


ICONS = {
    "now": ["................", "..kkkkkkkkkkkk..", "..kwwwwwwwwwwk..", "..kwKKKKKKKKwk..", "..kwKggggKKKwk..", "..kwKKKKKKKKwk..", "..kwKKYYYYYKwk..", "..kwKKKKKKKKwk..", "..kwKoooKKKKwk..", "..kwKKKKKKKKwk..", "..kwwwwwwwwwwk..", "..kkkkkkkkkkkk..", ".....kwwwwk.....", "...kkkkkkkkkk...", "...kccccccccck..", "...kkkkkkkkkkk.."],
    "papers": ["................", "...kkkkkkkkk....", "..kwwwwwwwwkk...", ".kcwwwwwwwwkck..", ".kckwnnnnnwkkk..", "..kkwwwwwwwwk...", "...kwnnnnnnwk...", "...kwwwwwwwwk...", "...kwnnnnnwwk...", "...kwwwwwwwwk...", "...kwnnnnwrrkk..", "..kkwwwwwrrrrk..", ".kcckkkkkkrrkck.", ".kccccccccrRcck.", "..kkkkkkkkkkkk..", "................"],
    "work": ["................", "............kkk.", "...........kSSk.", "..........kSsk..", ".........kSsk...", "........kSsk....", ".......kSsk.....", "......kSsk......", "..kk.kSsk.......", "..kykSsk........", "...kyyk.........", "...kkyyk........", "..knkkyk........", ".knk..kk........", ".kk.............", "................"],
    "wins": ["................", "...kkkkkkkkkk...", ".kkyyYyyyyyOkkk.", ".kykyYyyyyyOkyk.", ".kykyYyyyyyOkyk.", ".kykyYyyyyyOkyk.", "..kkyYyyyyyOkk..", "....kyYyyyOk....", ".....kyyyOk.....", "......kyOk......", "......kyOk......", ".....kyyyOk.....", "....kkkkkkkk....", "....knnnnnNk....", "....kkkkkkkk....", "................"],
}


def icons(out):
    for name, rows in ICONS.items():
        im = Image.new("RGBA", (16, 16), (0, 0, 0, 0)); put(im, 0, 0, rows)
        halo = Image.new("RGBA", (18, 18), (0, 0, 0, 0))  # a light edge, so that the black outline shows in the dark theme
        for y in range(16):
            for x in range(16):
                if im.getpixel((x, y))[3]:
                    for a, b in ((0, 1), (2, 1), (1, 0), (1, 2)):
                        halo.putpixel((x + a, y + b), rgb("#d9cdb0") + (255,))
        halo.paste(im, (1, 1), im); halo.resize((108, 108), Image.NEAREST).save(out / f"icon-{name}.png", optimize=True)


SHIP = ["....................k...............", "....................kkkkkk..........", "....................kkwwkk..........", "....................kkkkk...........", "....................n...............", "............wwwwwwwwn...............", "............wwwwwwwwwn......n.......", "...........wwwwwwwwwwn......n.......", "...........wwwwkkwwwwn.wwwwwn.......", "...........wwwwkkwwwwn.wwwwwn.......", "...........wwwwwwwwwwnwwwwwwn.......", "...........ccccccccccnwwwwwwn.......", "....................n.ccccccn....nn.", "............ccccccccn.......n..nnn..", "nnn.................n.......n.nn....", "nynnn...............n.......nnnn....", "nnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn....", ".nmmmmmmmmmmmmmmmmmmmmmmmmmmmnn.....", ".nnykkynnnykkynnnykkynnnykkynn......", "..nnnnnnnnnnnnnnnnnnnnnnnnnnn.......", "...NNNNNNNNNNNNNNNNNNNNNNNNN........", "....NNNNNNNNNNNNNNNNNNNNNNN........."]


def sea(out, n=24):
    W, H = 320, 48
    for theme, t in THEME.items():
        night, frames = theme == "night", []
        for f in range(n):
            im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
            for i, c in enumerate(t["sky"]): d.rectangle((0, i * 9, W, i * 9 + 8), fill=rgb(c))
            for i in range(3):
                for x in range(i % 2, W, 2): im.putpixel((x, 8 + i * 9), rgb(t["sky"][i + 1]))
            if night:
                for k in range(46):
                    if (f + k * 5) % n > 3: im.putpixel((k * 73 % W, k * 31 % 26), rgb("#ffffff" if k % 3 else "#aab4ff"))
            else:
                for x, y, w in [(30, 6, 26), (118, 12, 18), (276, 5, 22)]:
                    x += f // 8; d.rectangle((x, y, x + w, y + 2), fill=(255,) * 3); d.rectangle((x + 5, y - 2, x + w - 7, y), fill=(255,) * 3)
            d.ellipse((258, 8, 274, 24), fill=rgb(t["orb"]))
            if night: d.rectangle((262, 13, 264, 15), fill=rgb(t["orb2"])); d.rectangle((268, 17, 270, 18), fill=rgb(t["orb2"]))
            d.rectangle((0, 34, W, H), fill=rgb(t["sea"]))
            put(im, 62, 15 + (1 if (f // 6) % 2 else 0), SHIP)
            for row, (y, step, w, v) in enumerate([(34, 11, 5, 1), (37, 17, 7, -1), (41, 23, 9, 1), (45, 29, 11, -1)]):
                for k in range(-2, W // step + 3):
                    x = k * step + v * f * step // n
                    d.rectangle((x, y, x + w - 1, y), fill=rgb(t["sea2"]) if row % 2 == 0 else shade(t["sea2"], -.25))
            if night:
                for k in range(5): d.rectangle((259 + (k * 3 + f // 6) % 6, 35 + k * 3, 267 + (k * 5 + f // 6) % 7, 35 + k * 3), fill=rgb(t["orb2"]))
            frames.append(im.resize((W * 4, H * 4), Image.NEAREST))
        frames[0].save(out / f"sea-{theme}.webp", save_all=True, append_images=frames[1:], duration=150, loop=0, lossless=True, method=4)


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); cards(out); icons(out); sea(out)
