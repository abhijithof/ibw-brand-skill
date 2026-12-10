#!/usr/bin/env python3
"""Measure an exported IBW piece against the brand limits.  python scripts/check.py piece.png [--print]

Measures only what pixels can show: size, how much bright colour, how dark the field is, and the light at the top edge.
It cannot judge the logo, the copy or the layout; use the checklist in SKILL.md for those. Needs: pip install pillow numpy
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

KNOWN = {(1080, 1350), (1080, 1080), (1080, 1920), (1600, 900), (1920, 1080), (1920, 1200), (4608, 1536)}


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not args:
        sys.exit(__doc__)
    is_print = "--print" in sys.argv
    im = Image.open(args[0])
    if im.mode != "RGB":
        base = Image.new("RGBA", im.size, (0, 0, 0, 255))
        im = Image.alpha_composite(base, im.convert("RGBA")).convert("RGB")
    W, H = im.size
    hsv = np.asarray(im.convert("HSV")).astype(float) / 255
    bright = float(((hsv[..., 1] > .5) & (hsv[..., 2] > .45)).mean() * 100)
    dark = float((hsv[..., 2] < .25).mean() * 100)
    rgb = np.asarray(im).astype(float)
    edge = rgb[: max(1, H // 200)].mean(0)
    chroma = float(np.percentile(edge.max(1) - edge.min(1), 90) / 255 * 100)
    res = []
    ok = any((W * k, H * k) in KNOWN for k in (1,)) or any(W % a == 0 and H % b == 0 and W // a == H // b for a, b in KNOWN)
    res.append(("ok" if ok or is_print else "CHECK", f"size {W}x{H}" + ("" if ok or is_print else " is not a standard IBW size")))
    if is_print:
        res.append(("ok" if bright <= 30 else "FAIL", f"bright colour {bright:.1f}% (2026 print pieces: 14-29%)"))
    else:
        res.append(("ok" if bright <= 7 else "CHECK" if bright <= 12 else "FAIL", f"bright colour {bright:.1f}% (2026 posts: 0.4-7%; a colourful photo or partner logo can push it up)"))
        res.append(("ok" if dark >= 55 else "CHECK" if dark >= 40 else "FAIL", f"dark field {dark:.0f}% of the canvas (aim for 55% or more)"))
        res.append(("ok" if chroma <= 45 else "FAIL", f"colour at the top edge {chroma:.0f}% (50% light reads about 35 here)"))
    print(Path(args[0]).name)
    for s, t in res:
        print(f"  {s:5} {t}")
    sys.exit(1 if any(s == "FAIL" for s, _ in res) else 0)


if __name__ == "__main__":
    main()
