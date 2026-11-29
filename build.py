#!/usr/bin/env python3
"""Builds index.html for the WAFFA Holiday Gift Shop from data/brands.json.

Run: python3 build.py
Edit data/brands.json (add/remove brands, change sections), then rebuild.
Each brand: name, url, desc, founder, year, byline, slug, logo (path under logos/ or "" to show the name as text).
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
CONFIG = json.loads((ROOT / "data" / "site.json").read_text())
DATA = json.loads((ROOT / "data" / "brands.json").read_text())

e = lambda s: escape(str(s or ""), quote=True)
PAD = "clamp(16px,4vw,56px)"


def card(it):
    if it.get("logo"):
        mark = f'<img src="{e(it["logo"])}" alt="{e(it["name"])} logo" loading="lazy" style="max-width:100%;max-height:100px;object-fit:contain;display:block">'
    else:
        mark = f'<span style="font-family:\'DM Serif Display\',Georgia,serif;font-size:28px;color:#0f2b52;text-align:center">{e(it["name"])}</span>'
    return f'''<a class="tag" href="{e(it["url"])}" target="_blank" rel="noopener">
<span class="hole" aria-hidden="true"></span>
<div class="mark">{mark}</div>
<h3>{e(it["name"])}</h3>
<p class="desc">{e(it["desc"])}</p>
<div class="from"><p class="lbl">From the founder</p><p class="by">{e(it["byline"])}</p></div>
</a>'''


def section(s):
    n = len(s["items"])
    cards = "\n".join(card(it) for it in s["items"])
    return f'''<section id="{e(s["id"])}" class="cat">
<div class="cathead"><h2>{e(s["title"])}</h2><p>{e(s["sub"])} &middot; {n} brand{"s" if n != 1 else ""}</p></div>
<div class="row">
{cards}
</div>
</section>'''


sections = [s for s in DATA["sections"] if s["items"]]
total = sum(len(s["items"]) for s in sections)
nav = "\n".join(f'<a href="#{e(s["id"])}">{e(s["title"])}</a>' for s in sections)
submit = CONFIG.get("submit_url") or ""
cta = (f'<a class="cta" href="{e(submit)}" target="_blank" rel="noopener">Complete the form</a>' if submit else "")
title = CONFIG["title"]
desc = f"{total} gifts from companies founded by Wharton and Penn alumnae, curated by WAFFA."

html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<link rel="icon" href="waffa-logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@400;500;700&display=swap">
<style>
*{{box-sizing:border-box}}
body{{margin:0;font-family:'DM Sans',Arial,sans-serif;color:#fff;background:#0f2b52;min-width:320px}}
a:focus-visible{{outline:3px solid #f3c969;outline-offset:3px}}
header{{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;padding:14px {PAD};background:#fff}}
header img{{height:36px;width:auto;display:block}}
header span{{font-size:14px;font-weight:700;color:#a80532;letter-spacing:.08em;text-transform:uppercase}}
.hero{{position:relative;overflow:hidden;padding:clamp(48px,8vw,104px) {PAD}}}
.ribbon-v{{position:absolute;top:0;bottom:0;left:62%;width:clamp(28px,4vw,52px);background:#a80532}}
.ribbon-h{{position:absolute;left:0;right:0;top:58%;height:clamp(28px,4vw,52px);background:#a80532}}
.bow{{position:absolute;left:calc(62% - 60px);top:calc(58% - 74px)}}
.herotext{{position:relative;max-width:640px;background:#0f2b52;padding:28px 28px 28px 0}}
h1{{margin:0;font-family:'DM Serif Display',Georgia,serif;font-weight:400;font-size:clamp(42px,7.6vw,96px);line-height:.98}}
.lede{{margin:22px 0 0;font-size:clamp(17px,1.9vw,21px);line-height:1.55;color:#d8e0f3;max-width:520px}}
nav{{padding:0 {PAD} 8px;display:flex;flex-wrap:wrap;gap:10px}}
nav a{{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;background:#1d3f70;color:#fff;font-size:15px;font-weight:500;text-decoration:none}}
nav a:hover{{background:#2a5290}}
main{{padding-bottom:64px}}
.cat{{padding-top:56px;scroll-margin-top:8px}}
.cathead{{padding:0 {PAD};display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 18px;margin-bottom:20px}}
.cathead h2{{margin:0;font-family:'DM Serif Display',Georgia,serif;font-weight:400;font-size:clamp(30px,3.6vw,44px)}}
.cathead p{{margin:0;font-size:16px;color:#9fb2e8}}
.row{{display:flex;gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;padding:12px {PAD} 24px}}
.tag{{flex:0 0 250px;scroll-snap-align:start;position:relative;display:flex;flex-direction:column;background:#fffdf8;color:#1b2a3a;text-decoration:none;border-radius:14px;padding:34px 20px 20px;min-height:350px;transition:transform .15s}}
.tag:hover{{transform:translateY(-4px) rotate(-1deg)}}
.hole{{position:absolute;top:12px;left:50%;margin-left:-8px;width:16px;height:16px;border-radius:50%;background:#0f2b52;border:3px solid #d9c7a3}}
.mark{{height:110px;display:flex;align-items:center;justify-content:center;margin:6px 0 16px}}
.tag h3{{margin:0;font-size:18px;font-weight:700}}
.desc{{margin:6px 0 0;font-size:15px;line-height:1.45;color:#3d4757;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}}
.from{{margin-top:auto;padding-top:14px;border-top:1.5px dashed #d9c7a3}}
.lbl{{margin:0;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#a80532}}
.by{{margin:2px 0 0;font-size:15px;font-weight:500;color:#1b2a3a}}
footer{{background:#a80532;padding:48px {PAD};display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between}}
footer h2{{margin:0 0 8px;font-family:'DM Serif Display',Georgia,serif;font-weight:400;font-size:clamp(26px,3vw,34px)}}
footer p{{margin:0;font-size:16px;line-height:1.5;color:#fbe3e8}}
.cta{{display:inline-flex;align-items:center;min-height:48px;padding:0 26px;border-radius:999px;background:#fff;color:#a80532;font-weight:700;font-size:16px;text-decoration:none}}
.fine{{padding:20px {PAD};font-size:13px;color:#9fb2e8;background:#0b2242}}
.fine a{{color:#d8e0f3}}
@media (min-width:900px){{.row{{flex-wrap:wrap;overflow:visible}}.tag{{flex:0 0 calc((100% - 60px)/4)}}}}
@media (min-width:1400px){{.tag{{flex-basis:calc((100% - 80px)/5)}}}}
@media (max-width:640px){{.ribbon-v,.ribbon-h,.bow{{display:none}}.herotext{{padding:0}}}}
@media (prefers-reduced-motion:reduce){{.tag{{transition:none}}.tag:hover{{transform:none}}}}
</style>
</head>
<body>
<header>
<a href="https://hellowaffa.org"><img src="waffa-logo.png" alt="WAFFA, Wharton Alumnae Founders and Funders Association"></a>
<span>{e(CONFIG["badge"])}</span>
</header>
<section class="hero">
<div class="ribbon-v" aria-hidden="true"></div>
<div class="ribbon-h" aria-hidden="true"></div>
<svg class="bow" width="170" height="120" viewBox="0 0 170 120" fill="none" aria-hidden="true"><path d="M85 60C60 20 20 10 18 40c-2 26 40 26 67 20zM85 60c25-40 65-50 67-20 2 26-40 26-67 20z" fill="#c41e45" stroke="#7d0425" stroke-width="3"/><circle cx="85" cy="60" r="14" fill="#7d0425"/></svg>
<div class="herotext">
<h1>Gifts wrapped up by Wharton women.</h1>
<p class="lede">The WAFFA Holiday Gift Shop: {total} brands founded by Wharton and Penn alumnae. Tap a tag to shop the founder&rsquo;s own store.</p>
</div>
</section>
<nav aria-label="Gift categories">
{nav}
</nav>
<main>
{"".join(section(s) for s in sections)}
</main>
<footer>
<div style="max-width:560px">
<h2>{e(CONFIG["footer_title"])}</h2>
<p>{e(CONFIG["footer_text"])}</p>
</div>
{cta}
</footer>
<div class="fine">Curated by the <a href="https://hellowaffa.org">Wharton Alumnae Founders &amp; Funders Association</a>. Links go to each founder&rsquo;s own store.</div>
</body>
</html>
'''
(ROOT / "index.html").write_text(html)
print(f"Built index.html: {total} brands in {len(sections)} sections")
