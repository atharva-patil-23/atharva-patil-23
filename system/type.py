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
RED, BLACK, WHITE, SOFT, GREY = "#d10a1e", "#08080a", "#f4f1ec", "#dcd7d0", "#a39e98"
LOOSE = 'letter-spacing="1"'
HEADS = [("projects", "PROJECTS"), ("open-source", "OPEN SOURCE"), ("stack", "STACK"), ("stats", "STATS")]
CARDS = [
    ("cha-agent", "CHA AGENT", ["WhatsApp agent that collects and checks", "customs documents for Indian exporters"], "Claude, FastAPI, Twilio, SQLite"),
    ("mayfly", "MAYFLY", ["Desktop pet that lives 6 to 10 days, writes", "you a letter, then dies for real"], "Electron, FastAPI, Next.js"),
    ("simpleforms", "SIMPLEFORMS", ["One question at a time. No account needed,", "embeds in two lines"], "Next.js, Supabase, TypeScript"),
    ("flowai", "FLOWAI", ["AI task manager with live collaboration"], "React, Node.js, MongoDB, OpenAI"),
    ("convo", "CONVO", ["Real-time chat"], "React, Express, MongoDB, Socket.IO"),
    ("devbay", "DEVBAY", ["Blogging platform for developers"], "React, Express, MongoDB"),
]

ALSO = [("pipedream", "PIPEDREAM", "Calendar component fix"), ("stdlib", "STDLIB", "EditorConfig lint fixes"), ("layer5", "LAYER5", "Code of Conduct heading")]
STACK = [("Languages", "Python, TypeScript, JavaScript"), ("Frontend", "React, Next.js, Tailwind, Electron"), ("Backend", "Node.js, Express, FastAPI"),
         ("Data", "MongoDB, PostgreSQL, Supabase, Redis"), ("AI", "Claude API, OpenAI, LangChain,"), ("", "LangGraph, ChromaDB"), ("Learning", "RAG, multi-agent systems, AWS")]
LINE = "#1f1f23"


def text(x, y, s, size, font, fill=WHITE, extra=""):
    return f'<text x="{x}" y="{y}" style="font:400 {size}px {font}" fill="{fill}" {extra}>{s}</text>'


def svg(w, h, body, defs=""):
    return w, h, f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs>{defs}</defs><rect width="{w}" height="{h}" fill="{BLACK}"/>{body}</svg>'


def banner():
    glow = f'<radialGradient id="glow" cx=".82" cy=".4" r=".6"><stop offset="0" stop-color="#4a060d"/><stop offset="1" stop-color="{BLACK}" stop-opacity="0"/></radialGradient>'
    return svg(1692, 540, f'''<rect width="1692" height="540" fill="url(#glow)"/>
{text(64, 350, "ATHARVA", 304, "anton", extra='textLength="966"')}{text(1078, 350, "PATIL", 304, "anton", "none", f'stroke="{WHITE}" stroke-width="4" textLength="548"')}
{text(68, 440, "I build things. Some of them actually work.", 48, "barlow")}{text(68, 494, "Applied AI, full stack, Pune", 38, "barlow", GREY)}''', glow)


def heading(name):
    return svg(1692, 140, f'<path d="M0 0H34L11 140H0Z" fill="{RED}"/>{text(68, 106, name, 88, "anton", extra=LOOSE)}')


def card(name, lines, tools):
    body = f'<path d="M0 1H846M0 0V300" stroke="{LINE}" stroke-width="2"/>{text(68, 112, name, 72, "anton", extra=LOOSE)}'
    body += "".join(text(68, 168 + k * 43, s, 39, "barlow", SOFT) for k, s in enumerate(lines))
    return svg(846, 300, body + text(68, 264, tools, 32, "barlow", GREY))


def wicket():
    body = f'<path d="M0 1H846" stroke="{LINE}" stroke-width="2"/>{text(68, 170, "APACHE WICKET", 72, "anton", extra=LOOSE)}'
    for k, s in enumerate(["Session, page storage, upload and permission", "fixes in the Java web framework"]):
        body += text(68, 232 + k * 45, s, 39, "barlow", SOFT)
    return svg(846, 423, body + text(68, 336, "5 pull requests merged", 32, "barlow", GREY))


def also(name, line):
    return svg(564, 190, f'<path d="M0 1H564M0 0V190" stroke="{LINE}" stroke-width="2"/>{text(68, 98, name, 56, "anton", extra=LOOSE)}{text(68, 148, line, 35, "barlow", GREY)}')


def stack():
    body = f'<path d="M0 1H846" stroke="{LINE}" stroke-width="2"/>'
    for k, (label, tools) in enumerate(STACK):
        body += text(68, 92 + k * 54, label, 36, "barlow", GREY) + text(244, 92 + k * 54, tools, 39, "barlow")
    return svg(846, 476, body)


def render(name, art):
    w, h, markup = art
    fonts = "".join(f"@font-face{{font-family:{f};src:url(file://{ROOT}/fonts/{f}.woff2)}}" for f in ("anton", "barlow"))
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        page, shot = Path(tmp, "p.html"), Path(tmp, "s.png")
        page.write_text(f"<!doctype html><meta charset=utf-8><style>{fonts}body{{margin:0}}svg{{display:block}}text{{white-space:pre}}</style>{markup}", encoding="utf-8")
        subprocess.run([os.environ["CHROME"], "--headless", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={tmp}/u",
                        f"--window-size={w},{h}", "--virtual-time-budget=3000", f"--screenshot={shot}", page.as_uri()], capture_output=True, timeout=60, check=True)
        Image.open(shot).convert("RGB").save(OUT / f"{name}.webp", quality=88, method=6)


if __name__ == "__main__":
    jobs = [("banner", banner()), ("wicket", wicket()), ("stack", stack())] + [(f"h-{s}", heading(name)) for s, name in HEADS]
    jobs += [(c[0], card(*c[1:])) for c in CARDS] + [(a[0], also(*a[1:])) for a in ALSO]
    with ThreadPoolExecutor(6) as pool:
        list(pool.map(lambda j: render(*j), jobs))
