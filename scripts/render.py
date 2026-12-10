#!/usr/bin/env python3
"""Fill an IBW template and export a PNG.

  python scripts/render.py speaker-post out.png --set first=ADA --set last=LOVELACE --set "role=Founder | Example Co" --set photo=ada.png
  python scripts/render.py speaker-post out.png --size 1080x1080 ...
  python scripts/render.py --list

Writes the PNG and a self-contained .html next to it. Stops with a message when a slot is missing, a file does not
exist, a logo would be distorted or text runs off the canvas. Needs: pip install playwright && playwright install chromium
"""
import argparse
import base64
import html
import mimetypes
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
T = ROOT / "templates"
L = ROOT / "assets" / "logos" / "svg"
SIZES = {"speaker-post": ["1080x1350", "1080x1080", "1080x1920", "1600x900"], "keynote-post": ["1080x1350"], "sponsor-post": ["1080x1080"],
         "event-cover": ["1920x1080"], "campaign-post": ["1920x1200"], "announcement": ["1080x1350", "1080x1080", "1080x1920", "1600x900"]}
FILES = {"photo", "scene", "partner_logo", "title_sponsor"}


def uri(p):
    mime = mimetypes.guess_type(str(p))[0] or "application/octet-stream"
    if p.suffix == ".ttf":
        mime = "font/ttf"
    return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"


def logo(key):
    f = L / ("hashed-emergent-white.svg" if key == "hashed" else f"ibw2026-{key}.svg")
    if not f.exists():
        sys.exit(f"No logo called '{key}'. Choose from: " + ", ".join(sorted(x.stem.replace('ibw2026-', '') for x in L.glob('*.svg'))))
    return uri(f)


def fill(t, v):
    for k, d in re.findall(r"<!--defaults (\w+)=(.*?)-->", t):
        v.setdefault(k, d)
    t = re.sub(r"<!--(?!if |end|defaults).*?-->", "", t, flags=re.S)
    t = re.sub(r"<!--if (\w+)-->(.*?)<!--end-->", lambda m: m[2] if v.get(m[1]) else "", t, flags=re.S)
    missing = []

    def one(m):
        k, _, d = m[1].partition("=")
        if k.startswith("logo:"):
            n = k[5:]
            return logo(v[n[1:]] if n.startswith("@") else n)
        if k in FILES:
            p = Path(v[k]).expanduser() if v.get(k) else None
            if p is None:
                missing.append(k)
                return ""
            if not p.is_file():
                sys.exit(f"File for '{k}' not found: {p}")
            return uri(p)
        val = v.get(k) or re.sub(r"@(\w+)", lambda x: v.get(x[1], ""), d)
        if not val:
            missing.append(k)
        return html.escape(val)
    t = re.sub(r"\{\{(.*?)\}\}", one, t)
    if missing:
        sys.exit("Missing content: " + ", ".join(dict.fromkeys(missing)) + ". Ask the team for it; do not invent it.")
    return t


CHECK = """()=>{const W=innerWidth,H=innerHeight,o=[];
if(![...document.fonts].some(f=>f.family.includes('Jost')&&f.status==='loaded'))o.push('Jost did not load');
document.querySelectorAll('img').forEach(i=>{if(!i.naturalWidth){o.push('image failed: '+i.alt);return}
 if(getComputedStyle(i).objectFit!=='fill')return;const r=i.offsetWidth/i.offsetHeight,n=i.naturalWidth/i.naturalHeight;if(Math.abs(r/n-1)>.01)o.push('distorted image: '+i.alt)});
const box=document.querySelector('.frame-in'),R=box?box.getBoundingClientRect():{left:0,top:0,right:W,bottom:H},pad=box?40:60;
document.querySelectorAll('.name,.role,.headline,.kicker,.cta,.date-pill,.tier,.chip').forEach(e=>{const g=document.createRange();g.selectNodeContents(e);const r=g.getBoundingClientRect();
 if(r.left<R.left+pad-1||r.right>R.right-pad+1||r.bottom>R.bottom-pad+1)o.push('text too wide or too low: "'+e.innerText.replace(/\\n/g,' ')+'"')});
return o}"""


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("template", nargs="?")
    a.add_argument("out", nargs="?")
    a.add_argument("--size")
    a.add_argument("--scale", type=float, default=1, help="2 = double resolution")
    a.add_argument("--set", action="append", default=[], metavar="slot=value")
    a.add_argument("--list", action="store_true")
    a = a.parse_args()
    if a.list or not (a.template and a.out):
        for n, s in SIZES.items():
            print(f"{n}  ({', '.join(s)})\n  " + re.search(r"<!--(.*?)-->", (T / f"{n}.html").read_text(encoding="utf-8"), re.S)[1].strip().replace("\n", "\n  "))
        return
    if a.template not in SIZES:
        sys.exit("Unknown template. Choose from: " + ", ".join(SIZES))
    size = a.size or SIZES[a.template][0]
    if size not in SIZES[a.template]:
        sys.exit(f"{a.template} is designed for {', '.join(SIZES[a.template])}, not {size}. Build other sizes from references/formats.md.")
    w, h = map(int, size.split("x"))
    bad = [s for s in a.set if "=" not in s]
    if bad:
        sys.exit(f"Use slot=value, got: {bad[0]}")
    body = fill((T / f"{a.template}.html").read_text(encoding="utf-8"), dict(s.split("=", 1) for s in a.set))
    css = re.sub(r"url\(\.\./(.*?)\)", lambda m: f"url({uri(ROOT / m[1])})", (T / "ibw.css").read_text(encoding="utf-8"))
    doc = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>IBW {a.template}</title><style>{css}</style></head>'
           f'<body><div class="canvas s{size}" style="--w:{w};--h:{h}">{body}</div></body></html>')
    out = Path(a.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.with_suffix(".html").write_text(doc, encoding="utf-8")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=a.scale)
        pg.goto(out.with_suffix(".html").as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        issues = pg.evaluate(CHECK)
        pg.screenshot(path=str(out))
        b.close()
    print("saved", out)
    for i in issues:
        print("FIX:", i)
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
