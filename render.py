#!/usr/bin/env python3
"""Render Endgame Labs social slides (1080x1350 JPEG) from a week's posts.json.

Usage: python3 render.py weeks/2026-12-07/posts.json [--out images]
Writes images/<date>-<slug>/NN.jpg and prints the file list.
Needs: pip install playwright && python3 -m playwright install chromium
(or an existing Chrome at /usr/bin/google-chrome).
"""
import html, json, os, sys, argparse
from playwright.sync_api import sync_playwright

ACCENTS = {
    "heat": "#FF7A3D", "ice": "#6FD3FF", "psych": "#B8F26A",
    "systems": "#A98BFF", "numbers": "#FFD25A", "team": "#FF8A80", "risk": "#FF5D6C",
}
W, H = 1080, 1350

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased}
.s{position:relative;width:1080px;height:1350px;padding:96px 88px 88px;display:flex;flex-direction:column}
.dark{background:radial-gradient(circle at 105% 108%,color-mix(in srgb,var(--a) 22%,transparent) 0,transparent 48%),#0B1622;color:#F3F1EC}
.paper{background:#F4F1EA;color:#0B1622}
.bar{position:absolute;top:0;left:0;right:0;height:14px;background:linear-gradient(90deg,#6FD3FF 0%,#9FE3FF 30%,#FFD25A 65%,#FF7A3D 100%)}
.top{display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:24px;letter-spacing:.22em}
.brand{opacity:.92}
.dark .brand span{color:var(--a)}
.paper .brand span{color:#0B1622;opacity:.55}
.tag{font-size:20px;letter-spacing:.18em;padding:10px 18px;border-radius:999px;border:2px solid var(--a);color:var(--a)}
.paper .tag{color:#0B1622;border-color:#0B1622}
.main{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0;overflow:hidden}
.fit{overflow:hidden}
h1{font-family:'Inter Display','Inter',sans-serif;font-weight:900;letter-spacing:-.025em;line-height:1.02}
h2{font-family:'Inter Display','Inter',sans-serif;font-weight:800;letter-spacing:-.02em;line-height:1.08}
.cover h1{font-size:104px}
.cover .sub{margin-top:44px;font-size:38px;line-height:1.35;opacity:.78;font-weight:500;max-width:860px}
.hl{color:var(--a)}
.paper .hl{color:#0B1622;background:linear-gradient(180deg,transparent 62%,var(--a) 62%)}
.num{font-family:'Inter Display','Inter',sans-serif;font-weight:900;font-size:150px;line-height:1;color:transparent;-webkit-text-stroke:3px var(--a);margin-bottom:36px}
.point h2{font-size:78px}
.body{white-space:pre-line;margin-top:36px;font-size:44px;line-height:1.42;font-weight:450;opacity:.86}
.big{font-family:'Inter Display','Inter',sans-serif;font-weight:900;font-size:300px;line-height:.9;letter-spacing:-.05em;color:var(--a)}
.paper .big{color:#0B1622}
.stat h2{margin-top:40px;font-size:62px}
.close h1{font-size:96px}
.src{font-size:24px;line-height:1.4;opacity:.6;margin-top:28px;font-weight:500}
.foot{display:flex;justify-content:space-between;align-items:flex-end;font-size:24px;font-weight:600;letter-spacing:.08em;opacity:.7;margin-top:32px}
.swipe{color:var(--a);opacity:1;font-weight:800;letter-spacing:.12em}
.paper .swipe{color:#0B1622}
.rule{width:120px;height:10px;background:var(--a);border-radius:6px;margin-bottom:44px}
.paper .rule{background:#0B1622}

.kicker{font-size:24px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--a);margin-bottom:28px}
.paper .kicker{color:#0B1622;opacity:.6}
.flow h2{font-size:64px;margin-bottom:44px}
.steps{display:flex;flex-direction:column;gap:0}
.step{display:grid;grid-template-columns:190px 1fr;gap:28px;align-items:start;position:relative;padding-bottom:40px}
.step:last-child{padding-bottom:0}
.step:not(:last-child)::after{content:"";position:absolute;left:94px;top:64px;bottom:6px;width:3px;background:linear-gradient(var(--a),transparent)}
.lab{justify-self:stretch;text-align:center;font-weight:800;font-size:24px;letter-spacing:.14em;padding:14px 10px;border-radius:12px;border:2px solid var(--a);color:var(--a);background:color-mix(in srgb,var(--a) 10%,transparent)}
.stxt{font-size:40px;line-height:1.35;font-weight:500;padding-top:6px}
.prompt h2{font-size:60px;margin-bottom:34px}
.box{position:relative;border-radius:22px;border:2px solid color-mix(in srgb,var(--a) 70%,transparent);background:#060E17;padding:56px 44px 40px;font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-size:33px;line-height:1.5;white-space:pre-wrap;color:#E8EDF2}
.box .ph{color:var(--a)}
.boxtag{position:absolute;top:-20px;left:36px;background:var(--a);color:#0B1622;font-family:'Inter',sans-serif;font-weight:800;font-size:20px;letter-spacing:.16em;padding:8px 16px;border-radius:8px}
.statement h1{font-size:96px}
.statement .body{margin-top:44px}
"""

FIT_JS = """
() => {
  const main = document.querySelector('.main');
  const nodes = [...main.querySelectorAll('h1,h2,.body,.sub,.big,.num,.stxt,.box,.lab,.kicker')];
  const base = nodes.map(n => parseFloat(getComputedStyle(n).fontSize));
  let k = 1;
  while (main.scrollHeight > main.clientHeight + 1 && k > 0.45) {
    k -= 0.03;
    nodes.forEach((n, i) => n.style.fontSize = (base[i] * k) + 'px');
  }
  return k;
}
"""


def rich(text):
    """Escape text; **word** becomes accent-highlighted."""
    t = html.escape(text or "")
    parts = t.split("**")
    return "".join(f'<span class="hl">{p}</span>' if i % 2 else p for i, p in enumerate(parts))


def slide_html(post, slide, idx, total):
    accent = ACCENTS.get(post.get("accent", "heat"), "#FF7A3D")
    theme = "paper" if post.get("theme") == "paper" else "dark"
    kind = slide.get("type", "point")
    tag = html.escape(post.get("pillar", "").upper())
    if kind == "cover":
        inner = f'<div class="rule"></div><h1>{rich(slide["title"])}</h1>' + (
            f'<p class="sub">{rich(slide.get("sub", ""))}</p>' if slide.get("sub") else "")
    elif kind == "stat":
        inner = f'<div class="big">{rich(slide["big"])}</div><h2>{rich(slide["title"])}</h2>' + (
            f'<p class="body">{rich(slide["body"])}</p>' if slide.get("body") else "") + (
            f'<p class="src">{rich(slide["source"])}</p>' if slide.get("source") else "")
    elif kind == "close":
        inner = f'<div class="rule"></div><h1>{rich(slide["title"])}</h1>' + (
            f'<p class="body">{rich(slide.get("body", ""))}</p>' if slide.get("body") else "")
    elif kind == "flow":
        steps = "".join(f'<div class="step"><div class="lab">{html.escape(st.get("label", "").upper())}</div><div class="stxt">{rich(st.get("text", ""))}</div></div>' for st in slide.get("steps", []))
        inner = (f'<div class="kicker">{html.escape(slide["kicker"])}</div>' if slide.get("kicker") else "") + \
            f'<h2>{rich(slide["title"])}</h2><div class="steps">{steps}</div>'
    elif kind == "prompt":
        txt = html.escape(slide.get("prompt", ""))
        import re as _re
        txt = _re.sub(r"(\[[^\]]+\])", r'<span class="ph">\1</span>', txt)
        inner = f'<h2>{rich(slide["title"])}</h2><div class="box"><span class="boxtag">COPY THIS</span>{txt}</div>' + (
            f'<p class="src">{rich(slide["source"])}</p>' if slide.get("source") else "")
    elif kind == "statement":
        inner = f'<div class="rule"></div><h1>{rich(slide["title"])}</h1>' + (
            f'<p class="body">{rich(slide.get("body", ""))}</p>' if slide.get("body") else "") + (
            f'<p class="src">{rich(slide["source"])}</p>' if slide.get("source") else "")
    else:  # point
        inner = (f'<div class="num">{html.escape(slide.get("num", ""))}</div>' if slide.get("num") else "") + \
            (f'<div class="kicker">{html.escape(slide["kicker"])}</div>' if slide.get("kicker") else "") + \
            f'<h2>{rich(slide["title"])}</h2>' + (
            f'<p class="body">{rich(slide.get("body", ""))}</p>' if slide.get("body") else "") + (
            f'<p class="src">{rich(slide["source"])}</p>' if slide.get("source") else "")
    left = "FOR AIRCON BUSINESS OWNERS" if idx == 0 else f"{idx + 1:02d} / {total:02d}"
    right = '<span class="swipe">SWIPE &rarr;</span>' if (idx == 0 and total > 1) else (
        f"{idx + 1:02d} / {total:02d}" if idx == 0 else "")
    if total == 1:
        left, right = "FOR AIRCON BUSINESS OWNERS", ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="s {theme} {kind}" style="--a:{accent}"><div class="bar"></div>
<div class="top"><div class="brand">ENDGAME<span> LABS</span></div><div class="tag">{tag}</div></div>
<div class="main"><div class="fit">{inner}</div></div>
<div class="foot"><div>{left}</div><div>{right}</div></div></div></body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("posts")
    ap.add_argument("--out", default="images")
    a = ap.parse_args()
    posts = json.load(open(a.posts))
    written = []
    with sync_playwright() as p:
        exe = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for post in posts:
            folder = os.path.join(a.out, f'{post["date"]}-{post["slug"]}')
            os.makedirs(folder, exist_ok=True)
            slides = post["slides"]
            for i, s in enumerate(slides):
                page.set_content(slide_html(post, s, i, len(slides)), wait_until="load")
                page.evaluate("document.fonts.ready")
                k = page.evaluate(FIT_JS)
                path = os.path.join(folder, f"{i + 1:02d}.jpg")
                page.screenshot(path=path, type="jpeg", quality=90, clip={"x": 0, "y": 0, "width": W, "height": H})
                written.append(path)
                if k < 0.99:
                    print(f"  note: {path} text scaled to {k:.2f}", file=sys.stderr)
        browser.close()
    print("\n".join(written))


if __name__ == "__main__":
    main()
