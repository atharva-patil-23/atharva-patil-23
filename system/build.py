#!/usr/bin/env python3
"""Draws every graphic in the profile README into assets/.

    GH_TOKEN=... python3 system/build.py          # all graphics, fresh stats
    GH_TOKEN=... python3 system/build.py --live   # only the ones with numbers in them

Standard library only. Fonts are embedded, so the SVGs render the same everywhere.
"""
import base64
import datetime as dt
import json
import math
import os
import random
import sys
import urllib.request
from html import escape
from pathlib import Path

USER = "atharva-patil-23"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
FONTS = Path(__file__).resolve().parent / "fonts"

INK, PANEL, PANEL2 = "#02050d", "#050b1c", "#0a1838"
BLUE, ICE, TEXT, MUTED = "#3fa9ff", "#7fd4ff", "#e3f4ff", "#86a6cf"
VIOLET, LILAC = "#8b5cff", "#b79cff"


# ---------------------------------------------------------------- helpers
def font(name):
    data = base64.b64encode((FONTS / f"{name}.woff2").read_bytes()).decode()
    return f"@font-face{{font-family:{name};src:url(data:font/woff2;base64,{data}) format('woff2')}}"


def svg(w, h, body, label, css="", fonts=("body", "bold", "title"), defs=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label)}">
<title>{escape(label)}</title>
<style>{''.join(font(f) for f in fonts)}
text{{font-family:body,'Segoe UI',sans-serif;fill:{TEXT}}}
.b{{font-family:bold,'Segoe UI',sans-serif;font-weight:700}}
.t{{font-family:title,'Segoe UI',sans-serif;font-weight:700}}
.j{{font-family:brush,'Hiragino Mincho ProN','Yu Mincho',serif}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs>
<filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="5" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="soft" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="14"/></filter>
<linearGradient id="panel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PANEL2}"/><stop offset=".55" stop-color="{PANEL}"/><stop offset="1" stop-color="{INK}"/></linearGradient>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="{ICE}" opacity=".05"/></pattern>
{defs}</defs>
{body}
</svg>
"""


def t(x, y, s, size, cls="", fill=TEXT, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}" {extra} '
            f'style="font-size:{size}px;fill:{fill}">{escape(str(s))}</text>')


def cut(x, y, w, h, c):
    """Rectangle with its top-left and bottom-right corners cut off."""
    return f"M{x+c} {y}H{x+w}V{y+h-c}L{x+w-c} {y+h}H{x}V{y+c}Z"


def window(w, h, c=26, m=10):
    """The System window: glowing frame, inner hairline, corner brackets, scanlines."""
    x, y, W, H = m, m, w - 2 * m, h - 2 * m
    k = 46
    brackets = (f"M{x+W-k} {y-4}H{x+W+4}V{y+k}" f"M{x+k} {y+H+4}H{x-4}V{y+H-k}")
    return f"""<path d="{cut(x,y,W,H,c)}" fill="none" stroke="{BLUE}" stroke-width="7" opacity=".45" filter="url(#glow)"/>
<path d="{cut(x,y,W,H,c)}" fill="url(#panel)" stroke="{BLUE}" stroke-width="2"/>
<path d="{cut(x+8,y+8,W-16,H-16,c-4)}" fill="url(#scan)" stroke="{ICE}" stroke-opacity=".22"/>
<path d="{brackets}" fill="none" stroke="{ICE}" stroke-width="4"/>"""


# ---------------------------------------------------------------- shadow army
def soldier(kind, x, y, s, fill, delay, eye=LILAC):
    """One original shadow soldier silhouette; (x, y) is the point between its feet."""
    if kind == "knight":
        body = ("M-10 -150L-16 -138L-17 -122L-12 -112L-24 -110L-46 -104L-54 -88L-46 -78L-52 -40L-44 -36L-34 -66"
                "L-32 -34L-42 20H42L32 -34L34 -66L44 -36L52 -40L46 -78L54 -88L46 -104L24 -110L12 -112L17 -122L16 -138L10 -150Z")
        more = ("M-3 -148C-4 -172 -24 -184 -46 -176C-32 -170 -22 -160 -16 -146Z"   # plume
                "M47 -210L52 -226L57 -210L54 -204V20H50V-204Z")                    # spear
        eyes = [(-6, -130), (6, -130)]
    elif kind == "brute":
        body = ("M-16 -150L-32 -172L-28 -146L-26 -128L-52 -126L-82 -110L-92 -76L-88 -30L-94 -6L-72 -2L-64 -34L-62 -60"
                "L-52 -30L-56 20H56L52 -30L62 -60L64 -34L72 -2L94 -6L88 -30L92 -76L82 -110L52 -126L26 -128L28 -146L32 -172L16 -150L0 -156Z")
        more = "M-60 -124L-70 -146L-48 -127ZM60 -124L70 -146L48 -127Z"             # spikes
        eyes = [(-10, -136), (10, -136)]
    else:  # mage
        body = ("M0 -164L-18 -144L-22 -118L-36 -104L-42 -60L-38 -30L-54 20H54L38 -30L42 -60L36 -104L22 -118L18 -144Z")
        more = ("M-58 -170a11 11 0 1 1 .1 0ZM-60 -172H-56V20H-60Z"                 # staff
                "M-38 -90L-60 -84L-60 -74L-36 -72Z")
        eyes = [(-6, -132), (6, -132)]
    ex = "".join(f'<path d="M{a-5} {b-3}L{a+5} {b-3}L{a+(3 if a < 0 else -3)} {b+4}Z"/>' for a, b in eyes)
    halo = "".join(f'<circle cx="{a}" cy="{b}" r="7" opacity=".38" filter="url(#glow)"/>' for a, b in eyes)
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="{body}{more}" fill="{fill}"/>'
            f'<g class="eye" fill="{eye}" style="animation-delay:{delay:.2f}s">{halo}<g fill="#f4eeff">{ex}</g></g></g>')


EYE_CSS = """.eye{animation:eye 9s infinite both}
@keyframes eye{0%,6%{opacity:0}8%{opacity:1}10%{opacity:.25}12%,88%{opacity:1}96%,100%{opacity:0}}"""


def army(rng, w, base, n, scale, fill, first, jitter=18, gap=(0, 0)):
    kinds = ["knight", "mage", "knight", "brute", "knight"]
    step = w / n
    out = []
    for i in range(n):
        x = round(step * (i + .5) + rng.uniform(-jitter, jitter))
        if gap[0] < x < gap[1]:
            continue
        out.append(soldier(kinds[(i + first) % 5], x, base + rng.randint(-4, 8),
                           round(scale * rng.uniform(.92, 1.1), 2), fill, rng.uniform(0, 1.6)))
    return "".join(out)


def embers(rng, w, h, n, color, lo=0):
    out = []
    for _ in range(n):
        out.append(f'<circle class="em" cx="{rng.randint(lo, w)}" cy="{rng.randint(int(h*.55), h)}" r="{rng.uniform(1.2, 3.4):.1f}" '
                   f'fill="{color}" style="animation-duration:{rng.uniform(4, 9):.1f}s;animation-delay:-{rng.uniform(0, 9):.1f}s"/>')
    return "".join(out)


EMBER_CSS = "@keyframes em{0%{transform:translateY(40px);opacity:0}20%{opacity:.9}100%{transform:translateY(-260px);opacity:0}}.em{animation:em 6s linear infinite}"


# ---------------------------------------------------------------- hero
def hero():
    rng = random.Random(23)
    W, H, gx, gy = 1200, 500, 850, 215
    rings = ""
    for i, (rx, ry, w, dash, dur, col) in enumerate([
            (176, 214, 3, "90 26 14 30", 9, BLUE), (160, 196, 7, "220 60 40 50", 6, ICE), (143, 177, 2, "30 18", 12, LILAC),
            (128, 160, 5, "130 70 20 40", 7, BLUE), (108, 138, 3, "60 30 8 30", 5, ICE), (84, 110, 4, "90 60", 4, "#ffffff")]):
        total = sum(map(int, dash.split())) * (-1 if i % 2 else 1)
        rings += (f'<ellipse cx="{gx}" cy="{gy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" '
                  f'stroke-dasharray="{dash}" opacity=".85"><animate attributeName="stroke-dashoffset" from="0" to="{total}" dur="{dur}s" repeatCount="indefinite"/></ellipse>')
    bolts = ""
    for i in range(7):
        a = i * math.tau / 7 + .4
        x, y, d = gx + 170 * math.cos(a), gy + 206 * math.sin(a), ""
        d = f"M{x:.0f} {y:.0f}"
        for k in range(1, 5):
            r = 1 + k * .1
            d += f"L{gx+170*r*math.cos(a)+rng.uniform(-13,13):.0f} {gy+206*r*math.sin(a)+rng.uniform(-13,13):.0f}"
        bolts += f'<path class="bolt" d="{d}" style="animation-delay:{rng.uniform(0,4):.1f}s"/>'
    # the monarch, back to us, walking into the gate
    monarch = ("M0 -302L8 -290L19 -300L20 -285L32 -288L27 -273L35 -264L25 -257L21 -244L11 -233L12 -225L27 -232L35 -217L60 -207L70 -192"
               "L80 -154L91 -120L103 -92L106 -80L96 -74L86 -92L70 -120L55 -154L47 -142L41 -112L52 -74L70 -34L96 14L74 4L62 20L46 4L30 20L12 2"
               "L0 16L-14 2L-32 20L-46 4L-64 22L-76 4L-98 12L-70 -34L-52 -74L-41 -112L-47 -142L-55 -154L-70 -120L-86 -92L-96 -74L-106 -80L-103 -92"
               "L-91 -120L-80 -154L-70 -192L-60 -207L-35 -217L-27 -232L-12 -225L-11 -233L-21 -244L-26 -256L-36 -262L-28 -272L-35 -286L-21 -284L-22 -299L-9 -289Z")
    dagger = "M-5 -12L7 -14L10 -4L16 2Q34 30 30 76Q12 52 2 10L-4 6Z"
    blades = (f'<g fill="#cfefff" stroke="{ICE}" stroke-width="1.5" filter="url(#glow)"><path transform="translate(101 -76) rotate(-18)" d="{dagger}"/>'
              f'<path transform="translate(-101 -76) scale(-1 1) rotate(-18)" d="{dagger}"/></g>')
    body = f"""<clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath><g clip-path="url(#r)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<ellipse class="breathe" cx="{gx}" cy="{gy}" rx="330" ry="300" fill="url(#halo)"/>
<ellipse cx="{gx}" cy="{gy}" rx="172" ry="210" fill="url(#core)"/>{rings}
<g fill="none" stroke="#dff6ff" stroke-width="2.5" filter="url(#glow)">{bolts}</g>
{embers(rng, W, H, 34, ICE)}
<g opacity=".95">{army(rng, W, 452, 17, .62, '#0a1a3d', 2, 12, (700, 1000))}</g>
<rect y="350" width="{W}" height="150" fill="url(#fog)"/>
<g class="smoke" filter="url(#soft)" fill="{VIOLET}" opacity=".34">{''.join(f'<ellipse cx="{x}" cy="{rng.randint(430,490)}" rx="{rng.randint(50,110)}" ry="{rng.randint(18,40)}"/>' for x in range(0, W+1, 120))}</g>
<g transform="translate({gx} 452) scale(1.02)"><path d="{monarch}" fill="{INK}" stroke="{ICE}" stroke-width="2.5" stroke-linejoin="round"/>{blades}</g>
{army(rng, W, 512, 10, .84, INK, 0, 18, (690, 1010))}
<g class="title"><text x="62" y="172" class="t" style="font-size:118px;fill:{BLUE};opacity:.55" filter="url(#soft)">ATHARVA</text>
{t(62, 172, "ATHARVA", 118, "t", "#f5fbff")}{t(62, 274, "PATIL", 118, "t", "url(#name)")}</g>
<g><path d="M62 52H430" stroke="{BLUE}" stroke-width="2"/><path d="M62 46h46v12h-46z" fill="{BLUE}"/>
{t(440, 59, "A PLAYER HAS AWAKENED", 22, "b", ICE, extra='letter-spacing="2"')}</g>
{t(66, 322, "i build things. some of them actually work.", 29, "", "#cfe6fb")}
<g class="brush" filter="url(#glow)">{t(1116, 142, "起", 104, "j", LILAC, "middle")}{t(1116, 244, "き", 104, "j", LILAC, "middle")}{t(1116, 346, "ろ", 104, "j", LILAC, "middle")}</g>
</g>"""
    css = f"""{EYE_CSS}{EMBER_CSS}
.breathe{{transform-origin:{gx}px {gy}px;animation:br 5s ease-in-out infinite}}@keyframes br{{50%{{transform:scale(1.1);opacity:.75}}}}
.bolt{{animation:bolt 4s infinite both}}@keyframes bolt{{0%,82%,100%{{opacity:0}}84%,90%{{opacity:1}}87%{{opacity:.2}}}}
.smoke{{animation:sm 7s ease-in-out infinite}}@keyframes sm{{50%{{transform:translate(26px,-10px);opacity:.5}}}}
.title{{animation:gl 9s infinite}}@keyframes gl{{0%,5%,9%,100%{{transform:none}}6%{{transform:translateX(-7px) skewX(-5deg)}}7%{{transform:translateX(6px)}}8%{{transform:translateX(-2px)}}}}
.brush{{animation:bu 9s infinite both}}@keyframes bu{{0%,2%{{opacity:0}}7%,90%{{opacity:1}}100%{{opacity:0}}}}"""
    defs = f"""<linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#030816"/><stop offset=".6" stop-color="#071a40"/><stop offset="1" stop-color="#0d0a2c"/></linearGradient>
<radialGradient id="halo"><stop offset="0" stop-color="{BLUE}" stop-opacity=".75"/><stop offset=".5" stop-color="#1f5fd0" stop-opacity=".3"/><stop offset="1" stop-color="#1f5fd0" stop-opacity="0"/></radialGradient>
<radialGradient id="core"><stop offset="0" stop-color="#f4fcff"/><stop offset=".35" stop-color="#8bdcff"/><stop offset=".72" stop-color="#2179ea"/><stop offset="1" stop-color="#0c2f86"/></radialGradient>
<linearGradient id="fog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2f7a" stop-opacity="0"/><stop offset="1" stop-color="#1a1650" stop-opacity=".9"/></linearGradient>
<linearGradient id="name" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ICE}"/><stop offset="1" stop-color="{BLUE}"/></linearGradient>"""
    return svg(W, H, body, "Atharva Patil. i build things. some of them actually work. A hunter with two daggers stands before a glowing blue gate with a shadow army behind them.",
               css, ("body", "bold", "title", "brush"), defs)


# ---------------------------------------------------------------- section headers
def header(title, sub):
    W, H = 1200, 104
    half = len(title) * 15 + 64
    l, r = 600 - half, 600 + half
    body = f"""<g stroke="{BLUE}" stroke-width="2"><path d="M30 46H{l-26}"/><path d="M{r+26} 46H1170"/></g>
<path class="run" d="M30 46H{l-26}M1170 46H{r+26}" stroke="#fff" stroke-width="4" fill="none" stroke-dasharray="46 1200" stroke-linecap="round" filter="url(#glow)"/>
<path d="{cut(l,12,2*half,68,16)}" fill="{PANEL}" stroke="{BLUE}" stroke-width="2"/>
<path d="M{l-14} 46l10 -10l10 10l-10 10zM{r+14} 46l-10 -10l-10 10l10 10z" fill="{ICE}"/>
{t(600, 50, title, 40, "t", "#f5fbff", "middle")}{t(600, 72, sub, 19, "b", ICE, "middle", 'letter-spacing="3"')}"""
    return svg(W, H, body, f"{title}: {sub}", ".run{animation:run 3.6s linear infinite}@keyframes run{from{stroke-dashoffset:46}to{stroke-dashoffset:-600}}", ("bold", "title"))


# ---------------------------------------------------------------- status window
def status(s):
    W, H = 1200, 580
    hexa = lambda r: " ".join(f"{190+r*math.cos(math.radians(a)):.1f},{236+r*math.sin(math.radians(a)):.1f}" for a in range(30, 390, 60))
    rows = [("NAME", "ATHARVA PATIL"), ("JOB", "MONARCH OF SIDE PROJECTS"), ("TITLE", "THE ONE WHO SHIPS ALONE"), ("GUILD", "PUNE, INDIA")]
    info = "".join(t(372, 162 + i * 54, k, 26, "b", ICE, extra='letter-spacing="2"') + t(482, 162 + i * 54, v, 35, "b") for i, (k, v) in enumerate(rows))
    tiles = [("STR", s["contributions"], "contributions, 1 yr", 500), ("AGI", s["streak"], "best streak, 1 yr", 30), ("VIT", s["active"], "active days, 1 yr", 365),
             ("SENSE", s["merged"], "public PRs merged", 25), ("INT", s["languages"], "languages in repos", 12)]
    out = ""
    for i, (k, v, sub, cap) in enumerate(tiles):
        x = 52 + i * 221
        lit = max(1, round(min(1, v / cap) * 12))
        seg = "".join(f'<rect {"class=seg" if j < lit else ""} x="{x+16+j*15}" y="505" width="11" height="13" fill="{BLUE if j < lit else "#14305c"}" style="animation-delay:{j*.07+i*.15:.2f}s"/>'.replace("class=seg", 'class="seg"') for j in range(12))
        out += (f'<path d="{cut(x,382,212,150,14)}" fill="#071431" stroke="#1f4c8f"/>{t(x+16, 416, k, 29, "b", ICE)}'
                f'{t(x+196, 447, v, 64, "t", "#f5fbff", "end")}{t(x+16, 484, sub, 22, "", "#a9c5e8")}{seg}')
    body = f"""{window(W, H)}<path d="{cut(460,34,280,58,14)}" fill="{INK}" stroke="{ICE}" stroke-width="2"/>{t(600, 77, "STATUS", 42, "t", "#f5fbff", "middle")}
<polygon points="{hexa(112)}" fill="#071431" stroke="{BLUE}" stroke-width="3" filter="url(#glow)"/><polygon points="{hexa(97)}" fill="none" stroke="{ICE}" stroke-opacity=".4"/>
<g class="rE">{t(190, 272, "E", 110, "t", MUTED, "middle")}</g><g class="rS" filter="url(#glow)">{t(186, 272, "S", 110, "t", LILAC, "middle")}</g>
{t(190, 306, "RANK", 22, "b", ICE, "middle", 'letter-spacing="4"')}{info}
{t(1010, 190, "LEVEL", 28, "b", ICE, "middle", 'letter-spacing="4"')}<g filter="url(#glow)">{t(1008, 300, s["repos"], 124, "t", "#f5fbff", "middle")}</g>{t(1010, 334, "public repos", 23, "", "#a9c5e8", "middle")}
{out}<rect class="sweep" x="20" y="20" width="1160" height="70" fill="url(#sw)"/>"""
    css = """.rE{animation:e 8s infinite both}.rS{animation:s 8s infinite both}
@keyframes e{0%,22%{opacity:1}24%{opacity:.2}26%{opacity:1}29%,97%{opacity:0}100%{opacity:1}}
@keyframes s{0%,26%{opacity:0;transform:none}28%{opacity:1;transform:translateX(-9px)}30%{transform:translateX(7px)}32%,95%{opacity:1;transform:none}100%{opacity:0}}
.seg{animation:seg 8s infinite both}@keyframes seg{0%{opacity:.12}6%,100%{opacity:1}}
.sweep{animation:sw 6s linear infinite}@keyframes sw{from{transform:translateY(-10px)}to{transform:translateY(460px)}}
@media (prefers-reduced-motion:reduce){.rE,.sweep{opacity:0}}"""
    defs = f'<linearGradient id="sw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ICE}" stop-opacity="0"/><stop offset="1" stop-color="{ICE}" stop-opacity=".09"/></linearGradient>'
    label = "Status window. " + ", ".join(f"{k} {v} ({sub})" for k, v, sub, _ in tiles) + f", level {s['repos']} (public repos)"
    return svg(W, H, body, label, css, defs=defs)


# ---------------------------------------------------------------- contribution raid
def raid(s):
    weeks, W, H, x0, y0, step = s["weeks"], 1200, 330, 64, 128, 20.3
    top = max(d["contributionCount"] for w in weeks for d in w["contributionDays"])
    shade = ["#0d1f42", "#1b4f9c", "#2a7be0", "#4fb4ff", "#b6ecff"]
    cells, css, last, boss, starts = "", "", None, None, []
    for i, w in enumerate(weeks):
        css += f".w{i}{{animation-delay:{i*.085:.2f}s}}"
        m = dt.date.fromisoformat(w["contributionDays"][0]["date"]).strftime("%b").upper()
        if m != last:
            starts.append((i, m))
            last = m
        for d in w["contributionDays"]:
            n, day = d["contributionCount"], dt.date.fromisoformat(d["date"])
            row = (day.weekday() + 1) % 7
            x, y = x0 + i * step, y0 + row * step
            lvl = 0 if not n else min(4, 1 + int(3.999 * math.sqrt(n / top)))
            cells += f'<rect x="{x:.1f}" y="{y:.1f}" width="17" height="17" rx="3" fill="{shade[0]}"/>'
            if n:
                cells += f'<rect class="c w{i}" x="{x:.1f}" y="{y:.1f}" width="17" height="17" rx="3" fill="{shade[lvl]}"/>'
            if n == top and boss is None:
                boss = (x, y, day, n)
    # skip a label when the next month starts too close to it
    months = "".join(t(round(x0 + i * step), y0 - 10, m, 19, "b", MUTED) for k, (i, m) in enumerate(starts)
                     if (starts[k + 1][0] if k + 1 < len(starts) else len(weeks)) - i >= 2)
    bx, by, day, n = boss
    body = f"""{window(W, H)}{t(44, 68, "RAID LOG", 38, "t", "#f5fbff")}{t(236, 67, "every lit square is a mob. 365 days of farming.", 26, "", "#a9c5e8")}
{t(1156, 68, f"{s['contributions']} CLEARED", 36, "t", ICE, "end")}
{months}{cells}
<rect class="boss" x="{bx-4:.1f}" y="{by-4:.1f}" width="25" height="25" rx="5" fill="none" stroke="{LILAC}" stroke-width="3" filter="url(#glow)"/>
<path d="M{x0} 290h20v14h-20z" fill="none" stroke="{LILAC}" stroke-width="3"/>{t(x0+30, 305, f"BOSS DAY  {day.strftime('%b')} {day.day}, {day.year}  ·  {n} contributions", 25, "b", LILAC)}
<g class="blade"><path d="M0 100Q34 196 0 284Q16 196 0 100Z" fill="#fff" filter="url(#glow)"/><path d="M0 100Q34 196 0 284Q-50 196 0 100Z" fill="{BLUE}" opacity=".25"/></g>"""
    css += f""".c{{animation:c 9s infinite both}}@keyframes c{{0%{{opacity:.15;fill:#fff}}3%{{opacity:1;fill:#fff}}9%,94%{{opacity:1}}100%{{opacity:.15}}}}
.blade{{animation:bl 9s linear infinite}}@keyframes bl{{0%{{transform:translateX({x0-10}px);opacity:1}}50%{{transform:translateX({x0+53*step:.0f}px);opacity:1}}52%,100%{{transform:translateX({x0+53*step+10:.0f}px);opacity:0}}}}
.boss{{animation:bo 1.8s ease-in-out infinite}}@keyframes bo{{50%{{opacity:.35}}}}@media (prefers-reduced-motion:reduce){{.blade{{opacity:0}}}}"""
    return svg(W, H, body, f"{s['contributions']} GitHub contributions in the last year, busiest day {day} with {n}", css)


# ---------------------------------------------------------------- dungeon cards
DUNGEONS = [
    ("cha-agent", "S", "CHA EXPORT AGENT", ["WhatsApp agent that collects and checks", "customs documents for Indian exporters."], "THE PAPERWORK", "Claude · FastAPI · Twilio · SQLite"),
    ("mayfly", "A", "MAYFLY", ["A desktop pet that lives 6 to 10 days,", "writes you a letter, then dies for real."], "MORTALITY", "Electron · FastAPI · Next.js"),
    ("simpleforms", "A", "SIMPLEFORMS", ["One question at a time. No account to", "fill. Embeds anywhere in two lines."], "GREY BOX FORMS", "Next.js · Supabase · TypeScript"),
    ("flowai", "B", "FLOWAI", ["Task manager that ranks your work for", "you, with live team collaboration."], "THE BACKLOG", "React · Node · MongoDB · OpenAI"),
    ("convo", "B", "CONVO", ["Real-time chat with online status", "and saved message history."], "SOCKET TIMEOUT", "React · Express · MongoDB · Socket.IO"),
    ("devbay", "C", "DEVBAY", ["Minimal blogging platform for devs to", "share insights and tutorials."], "THE BLANK PAGE", "React · Express · MongoDB"),
]
RANK = {"S": LILAC, "A": "#ff7a90", "B": "#ffc457", "C": "#5fe0b0"}


def card(rank, name, lines, boss, stack):
    W, H, col = 590, 290, RANK[rank]
    hexa = " ".join(f"{86+52*math.cos(math.radians(a)):.1f},{84+52*math.sin(math.radians(a)):.1f}" for a in range(30, 390, 60))
    body = f"""{window(W, H, 22)}<polygon class="pulse" points="{hexa}" fill="{INK}" stroke="{col}" stroke-width="3" filter="url(#glow)"/>
{t(84, 104, rank, 58, "t", col, "middle")}{t(160, 78, name, 42, "t", "#f5fbff")}
{t(160, 112, "BOSS:", 23, "b", col)}{t(220, 112, boss, 23, "b", "#a9c5e8", extra='letter-spacing="1"')}
{t(36, 176, lines[0], 29)}{t(36, 209, lines[1], 29)}<path d="M36 228H554" stroke="#1f4c8f"/>{t(36, 259, stack, 24, "b", ICE)}
<g class="stamp">{t(554, 259, "CLEARED", 22, "b", col, "end", 'letter-spacing="2"')}</g>"""
    return svg(W, H, body, f"{rank}-rank dungeon cleared: {name}. {' '.join(lines)} Built with {stack}.",
               ".pulse{animation:p 3s ease-in-out infinite}@keyframes p{50%{stroke-opacity:.35}}.stamp{animation:st 5s infinite}@keyframes st{0%,44%,50%,100%{opacity:1}47%{opacity:.15}}")


# ---------------------------------------------------------------- footer
def invite():
    rng = random.Random(7)
    W, H = 1200, 380
    body = f"""<clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath><g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="url(#sky)"/>
<ellipse cx="600" cy="330" rx="620" ry="170" fill="{VIOLET}" opacity=".28" filter="url(#soft)"/>{embers(rng, W, H, 30, LILAC)}
{army(rng, W, 352, 19, .6, '#150f3a', 1, 10)}{army(rng, W, 396, 11, .86, INK, 3)}
<g transform="translate(250 22)">{window(700, 176)}{t(350, 78, "You have received a party invite.", 40, "b", "#f5fbff", "middle")}{t(350, 128, "ACCEPT?", 38, "t", ICE, "middle")}
<path class="cur" d="M436 102l20 12l-20 12z" fill="{ICE}"/></g></g>"""
    defs = '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#030816"/><stop offset="1" stop-color="#1c1250"/></linearGradient>'
    return svg(W, H, body, "System message: you have received a party invite. Accept?", EYE_CSS + EMBER_CSS + ".cur{animation:cu 1s steps(2) infinite}@keyframes cu{50%{opacity:0}}", defs=defs)


# ---------------------------------------------------------------- data
def fetch():
    token = os.environ.get("GH_TOKEN") or sys.exit("GH_TOKEN is not set")
    q = """query($u:String!,$s:String!){user(login:$u){
      repos:repositories(privacy:PUBLIC,ownerAffiliations:OWNER,first:100){totalCount nodes{isFork primaryLanguage{name}}}
      contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}
      search(type:ISSUE,query:$s){issueCount}}"""
    req = urllib.request.Request("https://api.github.com/graphql", method="POST",
                                 data=json.dumps({"query": q, "variables": {"u": USER, "s": f"author:{USER} is:pr is:merged is:public"}}).encode(),
                                 headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-readme"})
    with urllib.request.urlopen(req, timeout=30) as r:
        res = json.load(r)
    if res.get("errors"):
        sys.exit(f"GitHub API error: {res['errors']}")
    user, cal = res["data"]["user"], res["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    best = run = active = 0
    for d in (d for w in cal["weeks"] for d in w["contributionDays"]):
        run = run + 1 if d["contributionCount"] else 0
        active += bool(run)
        best = max(best, run)
    return {"contributions": cal["totalContributions"], "weeks": cal["weeks"], "streak": best, "active": active,
            "repos": user["repos"]["totalCount"], "merged": res["data"]["search"]["issueCount"],
            "languages": len({n["primaryLanguage"]["name"] for n in user["repos"]["nodes"] if n["primaryLanguage"] and not n["isFork"]})}


def main():
    OUT.mkdir(exist_ok=True)
    s = fetch()
    files = {"status.svg": status(s), "raid.svg": raid(s)}
    if "--live" not in sys.argv:
        files |= {"hero.svg": hero(), "invite.svg": invite(),
                  "h-dungeons.svg": header("DUNGEONS CLEARED", "PROJECTS"), "h-skills.svg": header("SKILL TREE", "TECH STACK"),
                  "h-quests.svg": header("QUEST LOG", "OPEN SOURCE"), "h-stats.svg": header("BATTLE RECORD", "GITHUB STATS")}
        files |= {f"dungeon-{slug}.svg": card(*rest) for slug, *rest in DUNGEONS}
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print({k: v for k, v in s.items() if k != "weeks"}, f"-> {len(files)} files")


if __name__ == "__main__":
    main()
