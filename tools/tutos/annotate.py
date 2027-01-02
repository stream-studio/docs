#!/usr/bin/env python3
"""Annotate a tutorial screenshot from a JSON file (arrows, boxes, numbered badges, labels).

Usage:
  python3 annotate.py capture.png annotations.json -o out.jpg [--width 1600] [--quality 85]
  python3 annotate.py --placeholder 1600x900 "nc-obs-03 · OBS: NDI Source" -o out.jpg   (grey card)

JSON format (coordinates are in pixels of the ORIGINAL capture, or 0-1 fractions if "units": "relative"):
{
  "units": "px",                        # "px" (default) or "relative"
  "color": "#FF3B30",                   # default color (any CSS hex)
  "crop": [x, y, w, h],                 # optional, applied before everything else (same units)
  "blur": [[x, y, w, h], ...],          # optional: hide private data (IP, e-mail, serials)
  "dim": true,                          # optional: darken everything outside the boxes
  "items": [
    {"type": "box",    "rect": [x, y, w, h], "radius": 12, "width": 6},
    {"type": "arrow",  "from": [x1, y1], "to": [x2, y2], "width": 8},
    {"type": "badge",  "at": [x, y], "n": 1, "size": 56},
    {"type": "label",  "at": [x, y], "text": "NDI Source", "size": 34, "bg": "#FF3B30", "fg": "#FFFFFF"}
  ]
}
Coordinates of crop/blur/items refer to the original capture (before crop); the script shifts them.
The output is resized to --width (default 1600 px) and saved as JPEG (or PNG if -o ends with .png).
Requires Pillow (on this Mac: /usr/bin/python3 has it).
"""
import argparse
import json
import math
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/Library/Fonts/Arial Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def font(size):
    for path in FONT_CANDIDATES:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def hex_rgb(value, alpha=255):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4)) + (alpha,)


class Mapper:
    """Converts spec coordinates (px or relative, pre-crop) to canvas pixels."""

    def __init__(self, w, h, units, crop):
        self.w, self.h, self.units = w, h, units
        self.ox, self.oy = 0, 0
        if crop:
            x, y, cw, ch = self.rect(crop, shift=False)
            self.ox, self.oy = x, y

    def pt(self, p, shift=True):
        x, y = p
        if self.units == "relative":
            x, y = x * self.w, y * self.h
        if shift:
            x, y = x - self.ox, y - self.oy
        return int(round(x)), int(round(y))

    def rect(self, r, shift=True):
        x, y = self.pt(r[:2], shift)
        w, h = (r[2] * self.w, r[3] * self.h) if self.units == "relative" else (r[2], r[3])
        return x, y, int(round(w)), int(round(h))


def draw_arrow(d, a, b, color, width):
    d.line([a, b], fill=color, width=width)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    head = width * 3.2
    left = (b[0] - head * math.cos(ang - 0.45), b[1] - head * math.sin(ang - 0.45))
    right = (b[0] - head * math.cos(ang + 0.45), b[1] - head * math.sin(ang + 0.45))
    d.polygon([b, left, right], fill=color)


def annotate(img, spec):
    units = spec.get("units", "px")
    color = hex_rgb(spec.get("color", "#FF3B30"))
    img = img.convert("RGBA")
    m = Mapper(img.width, img.height, units, spec.get("crop"))
    # Blur private areas first (original coordinates).
    for r in spec.get("blur", []):
        x, y, w, h = m.rect(r, shift=False)
        region = img.crop((x, y, x + w, y + h)).filter(ImageFilter.GaussianBlur(18))
        img.paste(region, (x, y))
    if spec.get("crop"):
        x, y, w, h = m.rect(spec["crop"], shift=False)
        img = img.crop((x, y, x + w, y + h))
    items = spec.get("items", [])
    if spec.get("dim"):
        shade = Image.new("RGBA", img.size, (0, 0, 0, 110))
        mask = Image.new("L", img.size, 255)
        md = ImageDraw.Draw(mask)
        for it in items:
            if it.get("type") == "box":
                x, y, w, h = m.rect(it["rect"])
                md.rounded_rectangle([x, y, x + w, y + h], radius=it.get("radius", 12), fill=0)
        img = Image.composite(Image.alpha_composite(img, shade), img, mask)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    scale = max(img.width, img.height) / 1600  # keep strokes readable on big captures
    for it in items:
        c = hex_rgb(it["color"]) if "color" in it else color
        t = it.get("type")
        if t == "box":
            x, y, w, h = m.rect(it["rect"])
            d.rounded_rectangle([x, y, x + w, y + h], radius=it.get("radius", 12),
                                outline=c, width=int(it.get("width", 6) * scale) or 1)
        elif t == "arrow":
            draw_arrow(d, m.pt(it["from"]), m.pt(it["to"]), c, int(it.get("width", 8) * scale) or 2)
        elif t == "badge":
            x, y = m.pt(it["at"])
            r = int(it.get("size", 56) * scale / 2)
            d.ellipse([x - r, y - r, x + r, y + r], fill=c, outline=(255, 255, 255, 255), width=max(2, r // 8))
            f = font(int(r * 1.2))
            d.text((x, y), str(it["n"]), font=f, fill=(255, 255, 255, 255), anchor="mm")
        elif t == "label":
            x, y = m.pt(it["at"])
            f = font(int(it.get("size", 34) * scale))
            bg = hex_rgb(it["bg"]) if "bg" in it else c
            fg = hex_rgb(it.get("fg", "#FFFFFF"))
            l, tp, rt, bt = d.textbbox((x, y), it["text"], font=f)
            pad = int(12 * scale)
            d.rounded_rectangle([l - pad, tp - pad, rt + pad, bt + pad], radius=pad, fill=bg)
            d.text((x, y), it["text"], font=f, fill=fg)
        else:
            raise ValueError(f"unknown item type: {t}")
    return Image.alpha_composite(img, overlay)


def placeholder(size, text):
    w, h = (int(v) for v in size.lower().split("x"))
    img = Image.new("RGBA", (w, h), (46, 50, 60, 255))
    d = ImageDraw.Draw(img)
    d.rectangle([12, 12, w - 13, h - 13], outline=(120, 126, 140, 255), width=4)
    f = font(max(18, w // 28))
    lines = text.split("\\n") if "\\n" in text else text.split(" · ")
    y = h // 2 - (len(lines) * f.size) // 2
    for line in lines:
        d.text((w // 2, y), line, font=f, fill=(225, 228, 235, 255), anchor="mt")
        y += int(f.size * 1.35)
    return img


def save(img, out, width, quality):
    if width and img.width > width:
        img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    if out.lower().endswith(".png"):
        img.save(out, optimize=True)
    else:
        img.convert("RGB").save(out, quality=quality, optimize=True, progressive=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("image", nargs="?", help="capture (PNG/JPG)")
    ap.add_argument("spec", nargs="?", help="annotations JSON")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--width", type=int, default=1600)
    ap.add_argument("--quality", type=int, default=85)
    ap.add_argument("--placeholder", metavar="WxH", help="make a grey placeholder card instead")
    a = ap.parse_args()
    if a.placeholder:
        save(placeholder(a.placeholder, a.image or "capture"), a.out, a.width, a.quality)
        return
    if not (a.image and a.spec):
        ap.error("image and spec are required")
    with open(a.spec, encoding="utf-8") as fh:
        spec = json.load(fh)
    save(annotate(Image.open(a.image), spec), a.out, a.width, a.quality)


if __name__ == "__main__":
    sys.exit(main())
