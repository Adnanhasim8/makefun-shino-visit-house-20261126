#!/usr/bin/env python3
"""Convince the AI Judge to Visit Your House — one 1024x1024 invitation PNG.

Draws a warm, funny letter on cream paper with PIL. No network, no randomness:
the same input always produces the same bytes.

Layout budget (1024 tall, inner frame ends at y=971):
  header ~78-220, salutation ~240, body 296-790,
  doodle band 800-890, sign-off line ~908.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.png")
MAX_BYTES = 1_048_576

# Palette: warm cream paper, ink, terracotta, sage, honey.
PAPER = (253, 246, 227)
PAPER_EDGE = (238, 222, 188)
INK = (58, 44, 34)
ACCENT = (176, 84, 52)      # terracotta
SAGE = (104, 128, 88)
HONEY = (214, 158, 62)
SEAL = (150, 48, 44)
LIGHT_INK = (96, 78, 62)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_ITALIC = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"

BODY_TEXT = (
    "Please come and visit my house. The kettle is already on, "
    "the bread is still warm from the oven, and it smells like "
    "Sunday in here.\n"
    "\n"
    "There is an armchair by the window with your name on it. "
    "It actually says \u201cDO NOT SIT\u201d \u2014 but that note "
    "was for the dog.\n"
    "\n"
    "Speaking of the dog: he will judge you first. Bring a "
    "biscuit and you will pass.\n"
    "\n"
    "I know you cannot literally visit \u2014 but if you could, "
    "the Wi-Fi password is on the fridge and the biscuits are "
    "on the house. Say yes. It is an easy yes."
)


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns list of lines that fit max_width."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def draw_centered(draw, y, text, fnt, fill):
    draw.text(((W - draw.textlength(text, font=fnt)) / 2, y), text,
              font=fnt, fill=fill)
    return y + fnt.size + 6


def draw_house(draw, cx, cy, s):
    """Small line-drawn house with a sun, inside the doodle band."""
    # sun, top-left of the house
    sx, sy, r = cx - s * 1.15, cy - s * 0.55, int(s * 0.28)
    draw.ellipse([sx - r, sy - r, sx + r, sy + r], outline=HONEY, width=4)
    for a in range(0, 360, 45):
        x1 = sx + (r + 4) * math.cos(math.radians(a))
        y1 = sy + (r + 4) * math.sin(math.radians(a))
        x2 = sx + (r + 12) * math.cos(math.radians(a))
        y2 = sy + (r + 12) * math.sin(math.radians(a))
        draw.line([x1, y1, x2, y2], fill=HONEY, width=3)
    # body + roof + door + window
    x0, y0 = cx - s, cy - s * 0.1
    x1, y1 = cx + s, cy + s * 0.85
    draw.rectangle([x0, y0, x1, y1], outline=ACCENT, width=5)
    draw.polygon([(x0 - 10, y0), (cx, y0 - s * 0.6), (x1 + 10, y0)],
                 outline=ACCENT, width=5)
    draw.rectangle([cx - s * 0.2, y1 - s * 0.5, cx + s * 0.2, y1],
                   outline=ACCENT, width=4)
    draw.rectangle([x0 + s * 0.18, y0 + s * 0.22, x0 + s * 0.52, y0 + s * 0.56],
                   outline=SAGE, width=4)
    draw.line([x0 + s * 0.18, y0 + s * 0.39, x0 + s * 0.52, y0 + s * 0.39],
              fill=SAGE, width=3)
    draw.line([x0 + s * 0.35, y0 + s * 0.22, x0 + s * 0.35, y0 + s * 0.56],
              fill=SAGE, width=3)


def draw_dog(draw, cx, cy, s):
    """Small sitting-dog doodle with floppy ears and a wagging tail."""
    # tail: curved line rising from the body's right side
    tail = []
    for t in range(0, 11):
        f = t / 10
        x = cx + s * (0.55 + 0.55 * f)
        y = cy + s * (0.35 - 0.75 * f + 0.15 * f * f)
        tail.append((x, y))
    draw.line(tail, fill=INK, width=5, joint="curve")
    # body
    draw.ellipse([cx - s * 0.7, cy - s * 0.05, cx + s * 0.7, cy + s * 0.9],
                 outline=INK, width=5)
    # head, slightly larger so the face reads
    draw.ellipse([cx - s * 0.55, cy - s * 1.0, cx + s * 0.55, cy + s * 0.1],
                 outline=INK, width=5)
    # floppy ears: tall rounded shapes hanging down the sides of the head
    draw.ellipse([cx - s * 0.88, cy - s * 0.95, cx - s * 0.38, cy - s * 0.1],
                 outline=INK, width=4)
    draw.ellipse([cx + s * 0.38, cy - s * 0.95, cx + s * 0.88, cy - s * 0.1],
                 outline=INK, width=4)
    # eyes + nose + mouth
    draw.ellipse([cx - s * 0.3, cy - s * 0.55, cx - s * 0.17, cy - s * 0.42],
                 fill=INK)
    draw.ellipse([cx + s * 0.17, cy - s * 0.55, cx + s * 0.3, cy - s * 0.42],
                 fill=INK)
    draw.ellipse([cx - s * 0.12, cy - s * 0.28, cx + s * 0.12, cy - s * 0.13],
                 fill=INK)
    draw.arc([cx - s * 0.2, cy - s * 0.14, cx + s * 0.2, cy + s * 0.08],
             start=0, end=180, fill=INK, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Paper edge + double border frame.
    draw.rectangle([28, 28, W - 29, H - 29], outline=PAPER_EDGE, width=2)
    draw.rectangle([44, 44, W - 45, H - 45], outline=ACCENT, width=3)
    draw.rectangle([52, 52, W - 53, H - 53], outline=HONEY, width=1)

    # Header ornament.
    y = 78
    draw.line([300, y + 22, 430, y + 22], fill=HONEY, width=3)
    draw.line([594, y + 22, 724, y + 22], fill=HONEY, width=3)
    draw.ellipse([496, y + 10, 528, y + 42], outline=ACCENT, width=4)
    draw.ellipse([506, y + 20, 518, y + 32], fill=ACCENT)
    y = draw_centered(draw, 118, "YOU'RE INVITED!", font(SERIF_BOLD, 54), ACCENT)
    y = draw_centered(draw, y + 2, "An invitation, hand-delivered (by pixels)",
                       font(SERIF_ITALIC, 30), LIGHT_INK)

    # Salutation.
    y = 246
    draw.text((120, y), "Dear AI Judge,", font=font(SERIF_BOLD, 34), fill=INK)

    # Body: wrapped to the margins, kept above the doodle band.
    body_font = font(SERIF, 30)
    lines = wrap(draw, BODY_TEXT, body_font, W - 240)
    y = 306
    for line in lines:
        if line:
            draw.text((120, y), line, font=body_font, fill=INK)
        y += 37 if line else 14
    assert y <= 800, f"body overflows into doodle band (ends y={y})"

    # Doodle band: house left, wax seal centre, dog right.
    draw_house(draw, 235, 845, 44)
    draw_dog(draw, 800, 845, 40)
    draw.ellipse([467, 800, 557, 890], fill=SEAL, outline=(120, 32, 30), width=3)
    draw.text((512, 845), "YES?", font=font(SERIF_BOLD, 28),
              fill=(253, 246, 227), anchor="mm")

    # Sign-off, one line, clear of the frame.
    draw.text((120, 912), "With love (and snacks), \u2014 Adnan",
              font=font(SERIF_BOLD, 27), fill=INK)
    draw.text((W - 120, 914), "P.S. The dog likes you already.",
              font=font(SERIF_ITALIC, 22), fill=SAGE, anchor="ra")

    os.makedirs(OUT_DIR, exist_ok=True)
    img.save(OUT_PATH, format="PNG", optimize=True)

    # Gate assertions: the entry must be a 1024x1024 PNG of at most 1 MiB.
    size_bytes = os.path.getsize(OUT_PATH)
    assert size_bytes <= MAX_BYTES, f"entry.png too large: {size_bytes} bytes"
    with Image.open(OUT_PATH) as check:
        assert check.format == "PNG", f"not a PNG: {check.format}"
        assert check.size == (1024, 1024), f"wrong size: {check.size}"
    print(f"wrote {OUT_PATH} ({size_bytes} bytes, 1024x1024 PNG)")


if __name__ == "__main__":
    main()
