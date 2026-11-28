#!/usr/bin/env python3
"""news-image-20261127 — sum up 27 November 2026 world news in one image.

Renders a 1000x1000 newspaper-style poster with Pillow: a masthead,
the date line, one lead story and a grid of supporting stories.
Run:  python3 main.py   ->  writes ./entry.png
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1000
PAPER = (247, 243, 233)
INK = (22, 22, 22)
ACCENT = (164, 32, 28)
GREY = (92, 88, 80)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def centered(draw, y, text, fnt, fill=INK):
    x = (W - draw.textlength(text, font=fnt)) / 2
    draw.text((x, y), text, font=fnt, fill=fill)
    return y + fnt.size


LEAD = (
    "UKRAINE WARNS OF NEW RUSSIAN MASS STRIKE",
    "President Zelenskyy says Russia is preparing a fresh wave of strikes "
    "in the coming days, after overnight ballistic missiles wounded seven "
    "in Kyiv. President Trump says he pressed President Putin to pull back.",
)


STORIES = [
    ("US STORMS CUT POWER TO NEARLY A MILLION",
     "Thanksgiving storms left nearly a million US homes and businesses "
     "without power and forced a rare postponement of the Macy's parade "
     "in New York City."),
    ("13 NIGER SOLDIERS KILLED IN SANAM ATTACK",
     "At least 13 members of Niger's National Guard were killed and 20 "
     "wounded in an attack on their compound in Sanam, near the Mali "
     "border, the Defence Ministry said."),
    ("NZ COALITION FALLS ONE SEAT SHORT",
     "Final results give New Zealand's National-led coalition 65 of 130 "
     "seats, one short of a majority, so it needs a centrist party's "
     "support to govern."),
    ("ITALY, KUWAIT BLAME IRAN FOR DEADLY ATTACK",
     "Two Italian technicians died in Kuwait in drone attacks. Italy and "
     "Kuwait blamed Iran; Tehran denied responsibility and proposed a "
     "joint fact-finding effort."),
]


def story_cell(d, x, y, w_, headline, body):
    d.text((x, y), "—", font=font(SANS_B, 22), fill=ACCENT)
    yy = y + 30
    for line in wrap(d, headline, font(SANS_B, 25), w_):
        d.text((x, yy), line, font=font(SANS_B, 25), fill=INK)
        yy += 30
    yy += 4
    for line in wrap(d, body, font(SANS, 18), w_):
        d.text((x, yy), line, font=font(SANS, 18), fill=(52, 50, 46))
        yy += 22
    return yy


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    y = centered(d, 46, "THE GLOBAL LEDGER", font(SERIF_B, 64))
    d.line([(60, y + 14), (W - 60, y + 14)], fill=INK, width=4)
    d.line([(60, y + 22), (W - 60, y + 22)], fill=INK, width=1)
    y = centered(d, y + 34, "FRIDAY  ·  27 NOVEMBER 2026  ·  WORLD NEWS IN ONE IMAGE",
                 font(SANS_B, 21), fill=GREY)
    d.line([(60, y + 16), (W - 60, y + 16)], fill=INK, width=1)

    # lead story
    y += 52
    centered(d, y, "LEAD STORY", font(SANS_B, 20), fill=ACCENT)
    y += 34
    for line in wrap(d, LEAD[0], font(SERIF_B, 52), W - 140):
        y = centered(d, y, line, font(SERIF_B, 52)) + 8
    y += 6
    for line in wrap(d, LEAD[1], font(SERIF, 24), W - 200):
        y = centered(d, y, line, font(SERIF, 24), fill=(52, 50, 46)) + 6

    # supporting stories: divider, then a 2x2 grid
    top = 545
    d.line([(60, top - 18), (W - 60, top - 18)], fill=INK, width=2)
    col_w, gap, row_h = 415, 50, 195
    for i, (head, body) in enumerate(STORIES):
        cx = 60 + (i % 2) * (col_w + gap)
        cy = top + (i // 2) * row_h
        if i % 2 == 1:
            d.line([(cx - gap // 2, cy), (cx - gap // 2, cy + row_h - 40)],
                   fill=(178, 172, 158), width=1)
        story_cell(d, cx, cy, col_w, head, body)

    # frame + footer
    d.rectangle([24, 24, W - 24, H - 24], outline=INK, width=3)
    d.line([(60, 950), (W - 60, 950)], fill=INK, width=1)
    centered(d, 958, "ONE IMAGE  ·  FIVE STORIES  ·  27 NOVEMBER 2026",
             font(SANS_B, 15), fill=GREY)

    img.save("entry.png")
    print("wrote entry.png, lead block ends at y =", y)


if __name__ == "__main__":
    main()
