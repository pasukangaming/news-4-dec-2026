#!/usr/bin/env python3
"""Render THE WORLD TODAY — a newspaper front page summing up
Friday 4 December 2026 world news — as a 1024x1024 PNG.

Build-time only. The graded entrypoint (main.ts) merely copies the
rendered entry.png; it never draws and never touches the network.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
INK = (26, 26, 26)
PAPER = (253, 248, 238)
RED = (158, 27, 32)
BLUE = (24, 62, 110)
GREY = (96, 90, 80)
RULE = (26, 26, 26)
SKY = (196, 222, 235)
SUN = (232, 176, 44)
FLAG_YELLOW = (252, 209, 22)
FLAG_BLUE = (0, 56, 147)
FLAG_RED = (206, 17, 38)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"  # no italic shipped; regular serif reads as a deck
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, y, weight=2):
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=weight)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------
    mast = font(SERIF_B, 62)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 28), title, font=mast, fill=INK)

    dateline = font(SANS_B, 17)
    left = "FRIDAY 4 DECEMBER 2026"
    right = "ONE DAY  •  ONE PAGE  •  THE WORLD"
    d.text((MARGIN, 106), left, font=dateline, fill=RED)
    rw = d.textlength(right, font=dateline)
    d.text((W - MARGIN - rw, 106), right, font=dateline, fill=INK)
    rule(d, 136, 3)
    rule(d, 142, 1)

    # ---- Lead headline --------------------------------------------
    y = 156
    head = font(SERIF_B, 50)
    for line in ["GONZÁLEZ", "COMES HOME"]:
        d.text((MARGIN, y), line, font=head, fill=INK)
        y += 58
    y += 2

    sub = font(SERIF_I, 21)
    y = draw_wrapped(
        d, MARGIN, y,
        "Exiled opposition leader lands in Caracas after two years in Spain — "
        "crowds chant \u201celections now\u201d as Machado presses for a vote next year.",
        sub, W - 2 * MARGIN, fill=GREY)
    y += 8

    # ---- Lead illustration: plane landing, flag, crowd -------------
    pic_top = y
    pic_h = 168
    pic_bot = pic_top + pic_h
    # sky
    d.rectangle([MARGIN, pic_top, W - MARGIN, pic_bot], fill=SKY)
    # sun
    cx, cy, r = W - 190, pic_top + 42, 28
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SUN)
    # distant hills
    d.polygon([(MARGIN, pic_bot - 48), (330, pic_top + 88),
               (560, pic_bot - 48)], fill=(148, 178, 148))
    d.polygon([(430, pic_bot - 48), (700, pic_top + 98),
               (W - MARGIN, pic_bot - 48)], fill=(120, 158, 128))
    # runway
    d.polygon([(MARGIN, pic_bot), (W - MARGIN, pic_bot),
               (W - MARGIN, pic_bot - 24), (MARGIN, pic_bot - 24)],
              fill=(70, 70, 74))
    for i in range(9):
        x0 = MARGIN + 40 + i * 100
        d.rectangle([x0, pic_bot - 13, x0 + 52, pic_bot - 9], fill=(250, 250, 250))
    # aeroplane in profile, flying right: slim fuselage, small tail fin,
    # one swept wing, cockpit window
    px, py = 300, pic_top + 62
    d.polygon([(px - 104, py - 4), (px - 78, py - 4), (px - 88, py - 42),
               (px - 106, py - 42)], fill=INK)                            # tail fin
    d.ellipse([px - 118, py - 13, px + 118, py + 13], fill=INK)          # fuselage
    d.polygon([(px - 10, py + 6), (px + 22, py + 6), (px - 6, py + 44),
               (px - 32, py + 44)], fill=INK)                             # wing, swept back
    d.ellipse([px + 86, py - 7, px + 114, py + 7], fill=PAPER)           # cockpit
    # Venezuelan flag on a pole
    fx, fy = W - MARGIN - 150, pic_bot - 26
    d.rectangle([fx, fy - 128, fx + 5, fy], fill=INK)
    for i, col in enumerate([FLAG_YELLOW, FLAG_BLUE, FLAG_RED]):
        d.rectangle([fx + 5, fy - 128 + i * 26, fx + 113, fy - 102 + i * 26],
                    fill=col)
    # cheering crowd: heads and shoulders along the runway
    import random
    rng = random.Random(4)
    for i in range(26):
        hx = MARGIN + 24 + i * 34 + rng.randint(-6, 6)
        hy = pic_bot - 34 - rng.randint(0, 10)
        d.ellipse([hx - 7, hy - 7, hx + 7, hy + 7], fill=(52, 44, 38))
        d.pieslice([hx - 13, hy + 4, hx + 13, hy + 30], 180, 360,
                   fill=(52, 44, 38))
    # caption
    cap = font(SANS, 13)
    d.text((MARGIN, pic_bot + 6),
           "González, 77, is greeted in Caracas after two years of exile in Spain.",
           font=cap, fill=GREY)
    y = pic_bot + 30

    # ---- Lead body, two columns ------------------------------------
    body = font(SERIF, 15)
    col_w = (W - 2 * MARGIN - 28) // 2
    left_text = (
        "Edmundo González Urrutia, 77, landed in Venezuela on Thursday "
        "after two years of exile in Spain, greeted by crowds and by Nobel "
        "laureate María Corina Machado. He fled an arrest warrant after the "
        "EU named him the true winner of the 2024 election.")
    right_text = (
        "Nicolás Maduro was forced from power by US troops in January and "
        "is jailed in New York awaiting trial on narco-terrorism charges he "
        "denies. Machado is now pushing for elections next year — a vote "
        "Europe will watch closely.")
    y1 = draw_wrapped(d, MARGIN, y, left_text, body, col_w)
    y2 = draw_wrapped(d, MARGIN + col_w + 28, y, right_text, body, col_w)
    y = max(y1, y2) + 12
    rule(d, y, 2)
    y += 14

    # ---- Secondary stories, two columns of three -------------------
    stories = [
        ("GULF SHIPPING",
         "Attacks surge on a vital Gulf shipping lane",
         "Strikes near Oman\u2019s Musandam Peninsula intensify; Iran says "
         "more tankers have hit sea mines."),
        ("GAZA",
         "500 troops set for Gaza within two months",
         "A US general outlines an international stabilisation force; "
         "Al Jazeera reports the first deployment in about 60 days."),
        ("WASHINGTON",
         "Huang grilled over chips \u2018smuggled\u2019 to China",
         "Nvidia\u2019s chief faces a televised Senate hearing and "
         "acknowledges improper smuggling of its chips."),
        ("WHITE HOUSE",
         "Trump signs permitting overhaul, touts Keystone XL",
         "The president signs the bipartisan bill and uses the ceremony "
         "to promote the pipeline."),
        ("UKRAINE",
         "Kyiv mourns 13 as Berlin summons envoy",
         "Russian strikes kill more civilians; Germany pledges more "
         "IRIS-T missiles after a drone hit its Kyiv embassy."),
        ("SERBIA",
         "Ruling party boycotts vote, clearing student favourite",
         "Vučić\u2019s party pulls out of the 27 December presidential "
         "race; the Student List nominee leads."),
    ]
    kick = font(SANS_B, 13)
    shead = font(SERIF_B, 19)
    sbody = font(SERIF, 14)
    col_x = [MARGIN, MARGIN + col_w + 28]
    row_y = y
    for i, (kicker, headline, text) in enumerate(stories):
        x = col_x[i % 2]
        yy = row_y + (i // 2) * 96
        d.text((x, yy), kicker, font=kick, fill=RED)
        yy += 20
        yy = draw_wrapped(d, x, yy, headline, shead, col_w, leading=23)
        draw_wrapped(d, x, yy, text, sbody, col_w, leading=18, fill=GREY)
    y = row_y + 3 * 96 + 4
    rule(d, y, 2)
    y += 10

    # ---- Footer ticker ----------------------------------------------
    ticker = font(SANS_B, 12)
    tick = ("INDIA HIKES RATES  •  BITCOIN SLUMPS  •  GAIA FINDS EXOPLANETS  •  "
            "KIM HOME BY TRAIN  •  EU CUTS PLEDGES  •  WOODS RETURNS")
    band_h = 30
    d.rectangle([MARGIN, y, W - MARGIN, y + band_h], fill=INK)
    lw = d.textlength(tick, font=ticker)
    d.text(((W - lw) / 2, y + 7), tick, font=ticker, fill=(250, 250, 250))
    y += band_h + 8

    foot = font(SANS, 12)
    note = "THE WORLD TODAY — Friday 4 December 2026 — a make.fun bounty entry"
    nw = d.textlength(note, font=foot)
    d.text(((W - nw) / 2, y), note, font=foot, fill=GREY)

    img.save("entry.png", optimize=True)
    print(f"saved entry.png {img.size}")


if __name__ == "__main__":
    main()
