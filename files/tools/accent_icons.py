"""Generates the app icon in every accent colour.

    python tools/accent_icons.py

Writes assets/accent/<rrggbb>.ico (Windows: window, taskbar, shortcuts) and
assets/accent/<rrggbb>.png (Linux menu icon). The gradient
math matches `accent_stops` in src/ui/mod.rs, so the in-app logo looks the same.
"""
import colorsys
import os
from PIL import Image

ACCENTS = [0xFF0033, 0xF0307E, 0xAB47BC, 0x3EA6FF, 0x00BFA5, 0x2BA640, 0xFFA000]
BRAND = 0xF0307E
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "accent")
S = 1024  # drawn large, scaled down for smooth edges


def rgb(c):
    return ((c >> 16) & 255, (c >> 8) & 255, c & 255)


def hsl_shift(c, dh, sk, lk):
    r, g, b = (x / 255 for x in rgb(c))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    h = (h + dh / 360.0) % 1.0
    s = max(0.0, min(1.0, s * sk))
    l = max(0.0, min(1.0, l * lk))
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return (round(r * 255), round(g * 255), round(b * 255))


def stops(accent):
    if accent == BRAND:
        return [rgb(0xFF5A5F), rgb(0xF0307E), rgb(0x7A3CF5)]
    return [hsl_shift(accent, -12, 1.0, 1.18), rgb(accent), hsl_shift(accent, 32, 0.95, 0.72)]


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def logo(accent):
    """Renders assets/logo.svg with the gradient recoloured for `accent`."""
    import cairosvg
    a, b, c = stops(accent)
    svg = open(os.path.join(os.path.dirname(__file__), "..", "assets", "logo.svg"), encoding="utf-8").read()
    hx = lambda t: "#%02X%02X%02X" % t
    svg = svg.replace("#FF5A5F", hx(a)).replace("#F0307E", hx(b)).replace("#7A3CF5", hx(c))
    cairosvg.svg2png(bytestring=svg.encode(), write_to="/tmp/_logo.png", output_width=S, output_height=S)
    return Image.open("/tmp/_logo.png").convert("RGBA")


def main():
    os.makedirs(OUT, exist_ok=True)
    for a in ACCENTS:
        img = logo(a)
        name = f"{a:06x}"
        img.resize((256, 256), Image.LANCZOS).save(os.path.join(OUT, name + ".png"))
        img.resize((256, 256), Image.LANCZOS).save(
            os.path.join(OUT, name + ".ico"), sizes=[(16, 16), (20, 20), (24, 24), (32, 32), (40, 40), (48, 48), (64, 64), (128, 128), (256, 256)]
        )
        print("wrote", name)


if __name__ == "__main__":
    main()
