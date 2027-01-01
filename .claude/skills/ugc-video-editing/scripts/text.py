"""On-screen text for original-colour (HDR) frames, without touching the rest of the picture.

layers([(line, font file, width in pixels), ...]) once, then put(frame, layers) on every
3 x 1920 x 1080 yuv444p10le frame.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
WHITE = (.93, .93, .93)  # HLG signal. Same level as a white sock; lower looks grey.


def yuv(c):
    r, g, b = c
    y = .2627 * r + .678 * g + .0593 * b
    return 64 + 876 * y, 512 + 896 * (b - y) / 1.8814, 512 + 896 * (r - y) / 1.4746


def layers(lines, top=330, gap=26, colour=WHITE, thicken=()):
    """thicken: fonts to draw slightly heavier, for thin strokes over white products."""
    out, every, y = [], Image.new("L", (W, H), 0), top
    for i, (words, font, width) in enumerate(lines):
        if width > 920:
            raise ValueError("keep lines inside the safe area")
        size = 20
        while ImageDraw.Draw(every).textlength(words, font=ImageFont.truetype(font, size + 1)) <= width:
            size += 1
        f, m = ImageFont.truetype(font, size), Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(m)
        y += -d.textbbox((0, 0), "H", font=f, anchor="ls")[1] + (gap if i else 0)
        d.text((W / 2, y), words, font=f, fill=255, anchor="ms", stroke_width=2 if font in thicken else 0)
        out.append((np.asarray(m, np.float32) / 255, yuv(colour)))
        every.paste(255, mask=m)
    fat = every.filter(ImageFilter.MaxFilter(7))

    def soft(r, k):
        return np.clip(np.asarray(fat.filter(ImageFilter.GaussianBlur(r)), np.float32) / 255 * k, 0, 1)
    return 1 - (1 - .72 * soft(5, 1.3)) * (1 - .45 * soft(26, 1.5)), out


def put(frame, made):
    shadow, lines = made
    a = frame.astype(np.float32)
    for ch in range(3):
        r = a[ch] * (1 - shadow) + (72 if ch == 0 else 512) * shadow
        for m, c in lines:
            r = r * (1 - m) + c[ch] * m
        a[ch] = np.rint(r)
    return a.astype(np.uint16)
