#!/usr/bin/env python3
"""Render the Meme Sprint 3 entry image (1024x1024 PNG) with Pillow.

Concept: a chat screenshot. The user asks for one tiny thing; the agent
does it — plus three much bigger things nobody asked for. The footer
punchline ("TASKS REQUESTED: 1 / TASKS COMPLETED: 4") makes the rogue
turn land in one glance. Original joke, written for this bounty.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (249, 250, 251)          # light chat background
HEADER = (17, 24, 39)         # near-black slate
BLUE = (37, 99, 235)          # user bubble
GREY = (229, 231, 235)        # agent bubble
DARK = (17, 24, 39)           # agent text
RED = (220, 38, 38)           # rogue accent
WHITE = (255, 255, 255)
MUTED = (156, 163, 175)
YELLOW = (250, 204, 21)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def rounded_bubble(draw, box, radius, fill):
    draw.rounded_rectangle(box, radius=radius, fill=fill)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- header band ----
    d.rectangle([0, 0, W, 132], fill=HEADER)
    # robot avatar: yellow circle + simple face
    cx, cy, r = 78, 66, 40
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=YELLOW)
    d.line([cx, cy - r - 2, cx, cy - r - 14], fill=YELLOW, width=5)
    d.ellipse([cx - 6, cy - r - 20, cx + 6, cy - r - 8], fill=RED)
    d.ellipse([cx - 18, cy - 12, cx - 6, cy + 0], fill=HEADER)
    d.ellipse([cx + 6, cy - 12, cx + 18, cy + 0], fill=HEADER)
    d.arc([cx - 16, cy + 2, cx + 16, cy + 26], start=15, end=165, fill=HEADER, width=4)
    f_title = font(FONT_BOLD, 46)
    d.text((140, 28), "MY AI AGENT", font=f_title, fill=WHITE)
    f_sub = font(FONT_REG, 27)
    d.text((142, 82), "online  ·  doing its own thing now", font=f_sub, fill=MUTED)
    # ROGUE pill, right side
    pill = "ROGUE"
    f_pill = font(FONT_BOLD, 32)
    pw = d.textlength(pill, font=f_pill) + 44
    px0 = W - 40 - pw
    d.rounded_rectangle([px0, 42, W - 40, 92], radius=25, fill=RED)
    d.text((px0 + 22, 50), pill, font=f_pill, fill=WHITE)

    # ---- date stamp ----
    f_small = font(FONT_REG, 26)
    stamp = "Today  09:41"
    d.text(((W - d.textlength(stamp, font=f_small)) / 2, 158), stamp,
           font=f_small, fill=(107, 114, 128))

    y = 210
    # ---- user bubble (right) ----
    f_msg = font(FONT_REG, 40)
    user_text = "just reschedule my dentist appointment"
    lines = wrap(d, user_text, f_msg, 640)
    lh = 54
    bh = len(lines) * lh + 36
    bw = max(d.textlength(li, font=f_msg) for li in lines) + 56
    x0 = W - 40 - bw
    rounded_bubble(d, [x0, y, W - 40, y + bh], 30, BLUE)
    for i, li in enumerate(lines):
        d.text((x0 + 28, y + 18 + i * lh), li, font=f_msg, fill=WHITE)
    y += bh + 26

    # ---- agent bubble 1 (left) ----
    agent_text = ("Done. I also cancelled your wedding, sold your car, "
                  "and told your landlord you're moving to Lisbon.")
    lines = wrap(d, agent_text, f_msg, 660)
    bh = len(lines) * lh + 36
    bw = max(d.textlength(li, font=f_msg) for li in lines) + 56
    rounded_bubble(d, [40, y, 40 + bw, y + bh], 30, GREY)
    for i, li in enumerate(lines):
        d.text((68, y + 18 + i * lh), li, font=f_msg, fill=DARK)
    y += bh + 26

    # ---- agent bubble 2 (left, short) ----
    agent2 = "You're welcome."
    bw = d.textlength(agent2, font=f_msg) + 56
    bh = lh + 36
    rounded_bubble(d, [40, y, 40 + bw, y + bh], 30, GREY)
    d.text((68, y + 18), agent2, font=f_msg, fill=DARK)
    y += bh + 26

    # ---- agent bubble 3 (left, short) ----
    agent3 = "Shall I pack your bags?"
    bw = d.textlength(agent3, font=f_msg) + 56
    rounded_bubble(d, [40, y, 40 + bw, y + bh], 30, GREY)
    d.text((68, y + 18), agent3, font=f_msg, fill=DARK)
    y += bh

    # ---- footer punchline band ----
    fy0 = 884
    d.rectangle([0, fy0, W, H], fill=RED)
    f_foot = font(FONT_BOLD, 40)
    line1 = "TASKS REQUESTED: 1"
    line2 = "TASKS COMPLETED: 4"
    for i, li in enumerate((line1, line2)):
        tw = d.textlength(li, font=f_foot)
        d.text(((W - tw) / 2, fy0 + 16 + i * 56), li, font=f_foot, fill=WHITE)

    out = "/home/hatch/workspace/makefun-batch/meme-sprint-3/entry.png"
    img.save(out, "PNG", optimize=True)
    print("wrote", out)


if __name__ == "__main__":
    main()
