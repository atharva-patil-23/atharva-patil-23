#!/usr/bin/env python3
"""Draws the contributions chart from public GitHub activity into assets/year.svg.

    GH_TOKEN=... python3 system/build.py

Runs every morning from .github/workflows/system.yml. Standard library only.
The banner, headings and project cards are drawn separately by system/type.py.
"""
import base64
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
USER = "atharva-patil-23"
W, H, X0, X1, TOP, BASE = 1692, 640, 96, 1630, 270, 552
RED, BLACK, WHITE, GREY, GRID = "#d10a1e", "#08080a", "#f4f1ec", "#a39e98", "#232327"


def faces(*names):
    """Fonts embedded as data, because an SVG shown as an image cannot load files."""
    data = lambda n: base64.b64encode((ROOT / "fonts" / f"{n}.woff2").read_bytes()).decode()
    return "".join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{data(n)}) format('woff2')}}" for n in names)


def fetch():
    token = os.environ.get("GH_TOKEN") or sys.exit("GH_TOKEN is not set")
    query = """query($u:String!,$s:String!){user(login:$u){contributionsCollection{contributionCalendar{
      totalContributions weeks{contributionDays{date contributionCount}}}}} search(type:ISSUE,query:$s){issueCount}}"""
    body = {"query": query, "variables": {"u": USER, "s": f"author:{USER} is:pr is:merged is:public"}}
    req = urllib.request.Request("https://api.github.com/graphql", data=json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {token}", "User-Agent": "profile-readme"})
    with urllib.request.urlopen(req, timeout=30) as r:
        res = json.load(r)
    if res.get("errors"):
        sys.exit(f"GitHub API error: {res['errors']}")
    cal = res["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [(d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"]]
    best = run = 0
    for _, n in days:
        run = run + 1 if n else 0
        best = max(best, run)
    return dict(total=cal["totalContributions"], active=sum(n > 0 for _, n in days), best=best, merged=res["data"]["search"]["issueCount"],
                weeks=[(w["contributionDays"][0]["date"], sum(d["contributionCount"] for d in w["contributionDays"])) for w in cal["weeks"]])


def curve(pts):
    """Monotone cubic through the points: smooth, but never above or below the real values."""
    n = len(pts)
    slope = [(pts[i + 1][1] - pts[i][1]) / (pts[i + 1][0] - pts[i][0]) for i in range(n - 1)]
    m = [slope[0]] + [0 if a * b <= 0 else 2 * a * b / (a + b) for a, b in zip(slope, slope[1:])] + [slope[-1]]
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(n - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        h = (x1 - x0) / 3
        d += f"C{x0+h:.1f} {y0+m[i]*h:.1f} {x1-h:.1f} {y1-m[i+1]*h:.1f} {x1:.1f} {y1:.1f}"
    return d


def text(x, y, s, size, fill=WHITE, font="barlow", anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font:400 {size}px {font}" fill="{fill}">{s}</text>'


def year(s):
    weeks = s["weeks"]
    peak = max(n for _, n in weeks) or 1
    step = next(k for k in (5, 10, 20, 25, 50, 100, 200, 500, 1000) if peak / k <= 4)
    top = max(peak, step)
    x = lambda i: X0 + (X1 - X0) * i / (len(weeks) - 1)
    y = lambda n: BASE - (BASE - TOP) * n / top
    pts = [(x(i), y(n)) for i, (_, n) in enumerate(weeks)]
    line = curve(pts)
    o = ""
    for i, (n, label) in enumerate([(s["total"], "contributions, past year"), (s["active"], "active days"), (s["best"], "days, best streak"), (s["merged"], "public PRs merged")]):
        o += text(70 + i * 412, 128, f"{n:,}", 104, WHITE, "anton") + text(72 + i * 412, 174, label, 34, GREY)
    o += text(70, 240, "Contributions per week", 30)
    for v in range(0, int(top) + 1, step):
        o += f'<path d="M{X0} {y(v):.1f}H{X1}" stroke="{GRID}" stroke-width="2"/>' + text(X0 - 16, y(v) + 9, v, 27, GREY, anchor="end")
    last = None
    for i, (d, _) in enumerate(weeks):
        month = dt.date.fromisoformat(d).strftime("%b")
        if month != last and 1 <= i < len(weeks) - 1:
            o += text(x(i), BASE + 44, month, 28, GREY)
        last = month
    o += f'<path d="{line}L{X1} {BASE}H{X0}Z" fill="url(#fade)"/><path d="{line}" fill="none" stroke="{RED}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
    k = max(range(len(weeks)), key=lambda i: weeks[i][1])
    d = dt.date.fromisoformat(weeks[k][0])
    right = k < len(weeks) * .7
    o += f'<circle cx="{pts[k][0]:.1f}" cy="{pts[k][1]:.1f}" r="9" fill="{WHITE}" stroke="{BLACK}" stroke-width="4"/>'
    o += text(pts[k][0] + (22 if right else -22), pts[k][1] + 10, f"{weeks[k][1]} in the week of {d:%B} {d.day}", 30, anchor="start" if right else "end")
    label = f"{s['total']} contributions in the past year on {s['active']} active days, best streak {s['best']} days, {s['merged']} public pull requests merged. Busiest week: {weeks[k][1]} contributions, starting {d:%B} {d.day}."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{label}"><title>{label}</title>
<style>{faces("anton", "barlow")}</style>
<defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{RED}" stop-opacity=".55"/><stop offset="1" stop-color="{RED}" stop-opacity=".08"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="{BLACK}"/>{o}</svg>
"""


if __name__ == "__main__":
    stats = fetch()
    (ROOT.parent / "assets" / "year.svg").write_text(year(stats), encoding="utf-8")
    print({k: v for k, v in stats.items() if k != "weeks"})
