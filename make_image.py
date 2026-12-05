#!/usr/bin/env python3
"""Draw the front page for 5 December 2026 as a clean newspaper image.

Every story below was first reported on Saturday 5 December 2026 (checked
against the day's news wires before drawing). The picture is drawn with
Pillow and DejaVu fonts, so every letter is crisp — no generated text.

Run: python3 make_image.py   (writes entry.png, 1024x1024 JPEG)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (22, 22, 28)
NAVY = (22, 35, 63)
AMBER = (212, 160, 60)
GREY = (90, 92, 102)
RULE = (180, 172, 155)

F = "/usr/share/fonts/truetype/dejavu/"
serif_b = lambda s: ImageFont.truetype(F + "DejaVuSerif-Bold.ttf", s)
sans_b = lambda s: ImageFont.truetype(F + "DejaVuSans-Bold.ttf", s)
sans = lambda s: ImageFont.truetype(F + "DejaVuSans.ttf", s)


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_panel(d, x, y, w, h, color, kicker, headline, summary, icon):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=(255, 255, 255),
                        outline=(205, 198, 182), width=1)
    d.rectangle([x, y, x + w, y + 6], fill=color)
    tx = x + 16
    d.text((tx, y + 18), kicker, font=sans_b(15), fill=color)
    hl = wrap(d, headline, sans_b(24), w - 110)
    ly = y + 44
    for line in hl[:2]:
        d.text((tx, ly), line, font=sans_b(24), fill=INK)
        ly += 29
    sm = wrap(d, summary, sans(17), w - 110)
    for line in sm[:3]:
        d.text((tx, ly + 4), line, font=sans(17), fill=(52, 54, 64))
        ly += 21
    # Icon: a soft disc with a single bold glyph, right side.
    cx, cy = x + w - 52, y + h - 52
    d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=color + (28,))
    d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], outline=color, width=2)
    d.text((cx, cy), icon, font=sans_b(34), fill=color, anchor="mm")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)
    d.rectangle([12, 12, W - 13, H - 13], outline=RULE, width=1)

    # ---- Masthead ----
    d.rectangle([12, 12, W - 13, 128], fill=NAVY)
    d.text((W // 2, 52), "THE WORLD TODAY", font=serif_b(62), fill=(255, 255, 255), anchor="mm")
    d.text((W // 2, 104), "SATURDAY  ·  5  DECEMBER  2026", font=sans_b(24), fill=AMBER, anchor="mm")

    # ---- Lead story: Abu Dhabi talks ----
    d.text((36, 152), "DIPLOMACY  ·  ABU DHABI", font=sans_b(19), fill=(185, 28, 28))
    lead_head = ["TALKS END — ENVOYS HEAD", "TO MOSCOW AND DUBLIN"]
    ly = 182
    for line in lead_head:
        d.text((36, ly), line, font=serif_b(38), fill=INK)
        ly += 44
    lead_sum = ("Trilateral talks between the United States, Russia and Ukraine "
                "ended in Abu Dhabi with no breakthrough. Washington's envoys now "
                "fly to Moscow and Dublin to meet Putin and Zelensky.")
    sy = ly + 8
    for line in wrap(d, lead_sum, sans(19), 620):
        d.text((36, sy), line, font=sans(19), fill=(52, 54, 64))
        sy += 26

    # Lead map: three cities, dashed routes.
    mx0, my0, mx1, my1 = 700, 150, 988, 318
    d.rounded_rectangle([mx0, my0, mx1, my1], radius=8, fill=(226, 236, 246),
                        outline=(180, 196, 214), width=1)
    dublin, moscow, abudhabi = (748, 196), (940, 188), (844, 284)
    for (px, py) in (dublin, moscow):
        x0, y0 = abudhabi
        steps = 14
        for i in range(steps):
            t0, t1 = i / steps, (i + 0.5) / steps
            d.line([x0 + (px - x0) * t0, y0 + (py - y0) * t0,
                    x0 + (px - x0) * t1, y0 + (py - y0) * t1],
                   fill=(70, 90, 120), width=2)
    for (px, py), name, dy in ((dublin, "DUBLIN", -16), (moscow, "MOSCOW", -16),
                                (abudhabi, "ABU DHABI", 14)):
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(185, 28, 28))
        d.text((px, py + dy), name, font=sans_b(14), fill=INK, anchor="mm")

    d.line([36, 350, W - 36, 350], fill=RULE, width=2)

    # ---- Six stories ----
    panels = [
        ((185, 28, 28), "KYIV  ·  UKRAINE", "Strikes kill 25; German embassy damaged",
         "Russian airstrikes hit Kyiv, killing 25 people. Germany summoned "
         "Moscow's envoy after its embassy was damaged.", "✹"),
        ((194, 65, 12), "SAROV  ·  RUSSIA", "Blast at nuclear centre kills five",
         "An explosion at Russia's largest nuclear research centre in Sarov "
         "killed five staff. Officials say there is no radiation risk.", "▲"),
        ((21, 128, 61), "NEW DELHI  ·  INDIA", "RBI lifts rate to 6% to tame inflation",
         "India's central bank raised its key rate by half a point, its latest "
         "move against stubborn prices.", "%"),
        ((109, 40, 217), "MARKETS", "Bitcoin slides below $50,000",
         "The token fell under $50,000 as worries over encryption security "
         "rattled crypto markets.", "B"),
        ((30, 90, 180), "CHESS  ·  WORLD CHAMPIONSHIP", "Gukesh–Sindarov Game 9 ends in draw",
         "The 41-move draw leaves Sindarov two points ahead with the title "
         "race running short.", "♞"),
        ((51, 65, 85), "WASHINGTON", "Bolton sentenced to six months",
         "Former Trump national security adviser John Bolton was jailed for "
         "six months over classified material.", "⚖"),
    ]
    px0, py0, pw, ph, gap = 36, 366, 464, 172, 20
    for i, (color, kicker, head, summ, icon) in enumerate(panels):
        x = px0 + (i % 2) * (pw + gap)
        y = py0 + (i // 2) * (ph + gap)
        draw_panel(d, x, y, pw, ph, color, kicker, head, summ, icon)

    # ---- Footer strip ----
    fy0 = 934
    d.rectangle([12, fy0, W - 13, H - 13], fill=NAVY)
    d.text((36, fy0 + 16), "ALSO TODAY:", font=sans_b(17), fill=AMBER)
    also = ("Cheetah gives birth to four cubs at Kuno, India  ·  Winter rains flood "
            "Gaza displacement camps  ·  King Charles III unveils principles on AI risks")
    ay = fy0 + 40
    for line in wrap(d, also, sans(16), W - 72):
        d.text((36, ay), line, font=sans(16), fill=(255, 255, 255))
        ay += 21
    img.save("entry.png", "JPEG", quality=88)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
