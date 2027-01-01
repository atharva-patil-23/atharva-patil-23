#!/usr/bin/env python3
"""Draws the banner, headings and project cards into assets/*.webp. Type only, no illustrations.

    CHROME=/path/to/chrome python3 system/type.py      (needs Chrome and Pillow)

Run by hand when the wording changes. The daily chart is system/build.py.
"""
import os
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "assets"
RED, BLACK, WHITE, GREY = "#d10a1e", "#08080a", "#f4f1ec", "#a39e98"
HEADS = [("projects", "PROJECTS"), ("open-source", "OPEN SOURCE"), ("stack", "STACK"), ("stats", "STATS")]
CARDS = [
    ("cha-agent", "CHA AGENT", ["WhatsApp agent that collects and checks", "customs documents for Indian exporters"], "CLAUDE / FASTAPI / TWILIO / SQLITE"),
    ("mayfly", "MAYFLY", ["Desktop pet that lives 6 to 10 days, writes", "you a letter, then dies for real"], "ELECTRON / FASTAPI / NEXT.JS"),
    ("simpleforms", "SIMPLEFORMS", ["One question at a time. No account needed,", "embeds in two lines"], "NEXT.JS / SUPABASE / TYPESCRIPT"),
    ("flowai", "FLOWAI", ["AI task manager with live collaboration"], "REACT / NODE.JS / MONGODB / OPENAI"),
    ("convo", "CONVO", ["Real-time chat"], "REACT / EXPRESS / MONGODB / SOCKET.IO"),
    ("devbay", "DEVBAY", ["Blogging platform for developers"], "REACT / EXPRESS / MONGODB"),
]

WICKET = ["Change the roles that may create a component", "Do not store a page after its session ends", "Look up stored pages under the right lock",
          "Use long for upload and stored page sizes", "Generate the key of a session only once"]
ALSO = [("pipedream", "PIPEDREAM", "Calendar component fix"), ("stdlib", "STDLIB", "EditorConfig lint fixes"), ("layer5", "LAYER5", "Code of Conduct heading")]


def worn(name, freq, cut, seed):
    """Ink wear: eats small flecks out of whatever it is applied to."""
    return (f'<filter id="{name}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="{freq} {freq*2.4}" numOctaves="5" seed="{seed}"/>'
            f'<feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 14 0 0 0 {cut}"/><feComposite in="SourceGraphic" operator="in"/></filter>')


def text(x, y, s, size, font, fill=WHITE, extra=""):
    return f'<text x="{x}" y="{y}" style="font:400 {size}px {font}" fill="{fill}" {extra}>{s}</text>'


def svg(w, h, body, defs=""):
    grain = '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="8"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 .5 0 0 0 -.16"/></filter>'
    return w, h, (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs>{defs}{grain}</defs><rect width="{w}" height="{h}" fill="{BLACK}"/>{body}'
                  f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity=".14"/></svg>')


def banner():
    glow = f'<radialGradient id="glow" cx=".82" cy=".4" r=".6"><stop offset="0" stop-color="#4a060d"/><stop offset="1" stop-color="{BLACK}" stop-opacity="0"/></radialGradient>'
    return svg(1692, 540, f'''<rect width="1692" height="540" fill="url(#glow)"/>
<g filter="url(#fleck)">{text(64, 350, "ATHARVA", 304, "anton", extra='textLength="966"')}{text(1078, 350, "PATIL", 304, "anton", "none", f'stroke="{WHITE}" stroke-width="4" textLength="548"')}</g>
<rect x="68" y="404" width="9" height="88" fill="{RED}"/>{text(104, 440, "I BUILD THINGS. SOME OF THEM ACTUALLY WORK.", 46, "barlowb", extra='letter-spacing="2"')}
{text(104, 491, "APPLIED AI / FULL STACK / PUNE", 35, "barlow", GREY, 'letter-spacing="3"')}''', glow + worn("fleck", .045, -2.7, 9))


def heading(name, seed):
    return svg(1692, 150, f'''<path d="M0 0H34L10 150H0Z" fill="{RED}"/><g filter="url(#fleck)">{text(70, 117, name, 102, "anton", extra='letter-spacing="2"')}</g>''', worn("fleck", .055, -2.7, 12 + seed))


def card(i, name, lines, tools):
    body = f'<path d="M0 .75H846M.75 0V300" stroke="#26262b" stroke-width="1.5"/><g filter="url(#fleck)">{text(44, 116, name, 84, "anton")}</g>'
    body += text(802, 84, f"{i + 1:02}", 44, "anton", RED, 'text-anchor="end"')
    body += "".join(text(46, 170 + k * 43, s, 39, "barlow", "#dcd7d0") for k, s in enumerate(lines))
    return svg(846, 300, body + text(46, 272, tools, 28, "barlowb", "#ef4a58", 'letter-spacing="2"'), worn("fleck", .05, -2.7, 20 + i))


def wicket():
    body = f'<path d="M0 .75H846" stroke="#26262b" stroke-width="1.5"/><g filter="url(#fleck)">{text(44, 112, "APACHE WICKET", 84, "anton")}</g>'
    body += text(46, 162, f"{len(WICKET)} PULL REQUESTS MERGED", 31, "barlowb", "#ef4a58", 'letter-spacing="2"')
    return svg(846, 423, body + "".join(text(46, 216 + k * 43, s, 36, "barlow", "#dcd7d0") for k, s in enumerate(WICKET)), worn("fleck", .05, -2.7, 31))


def also(i, name, line):
    body = f'<path d="M0 .75H564M.75 0V190" stroke="#26262b" stroke-width="1.5"/><g filter="url(#fleck)">{text(44, 102, name, 68, "anton")}</g>'
    return svg(564, 190, body + text(46, 154, line, 38, "barlow", "#dcd7d0"), worn("fleck", .05, -2.7, 40 + i))


def render(name, art):
    w, h, markup = art
    fonts = "".join(f"@font-face{{font-family:{f};src:url(file://{ROOT}/fonts/{f}.woff2)}}" for f in ("anton", "barlow", "barlowb"))
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        page, shot = Path(tmp, "p.html"), Path(tmp, "s.png")
        page.write_text(f"<!doctype html><meta charset=utf-8><style>{fonts}body{{margin:0}}svg{{display:block}}text{{white-space:pre}}</style>{markup}", encoding="utf-8")
        subprocess.run([os.environ["CHROME"], "--headless", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={tmp}/u",
                        f"--window-size={w},{h}", "--virtual-time-budget=3000", f"--screenshot={shot}", page.as_uri()], capture_output=True, timeout=60, check=True)
        Image.open(shot).convert("RGB").save(OUT / f"{name}.webp", quality=88, method=6)


if __name__ == "__main__":
    jobs = [("banner", banner())] + [(f"h-{s}", heading(name, i)) for i, (s, name) in enumerate(HEADS)] + [(c[0], card(i, *c[1:])) for i, c in enumerate(CARDS)]
    jobs += [("wicket", wicket())] + [(a[0], also(i, *a[1:])) for i, a in enumerate(ALSO)]
    with ThreadPoolExecutor(6) as pool:
        list(pool.map(lambda j: render(*j), jobs))
