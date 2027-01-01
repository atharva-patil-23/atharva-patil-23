#!/usr/bin/env python3
"""Draws the "past year" chart from public GitHub activity into assets/year-*.svg.

    GH_TOKEN=... python3 system/build.py

Runs every morning from .github/workflows/system.yml. Standard library only.
The illustrations are drawn separately by system/art/render.py.
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "art"))
from lib import faces  # noqa: E402

USER = "atharva-patil-23"
W, H, X0, X1, TOP, BASE = 1240, 470, 50, 1190, 196, 408
THEME = {
    "light": dict(ink="#22263a", sub="#6b6672", grid="#e9e1d2", line="#2f5590", dot="#d8432c", page="#ffffff"),
    "dark": dict(ink="#f2e7d5", sub="#a9a6b4", grid="#232a42", line="#6f93d6", dot="#ee7b4c", page="#0d1117"),
}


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


def text(x, y, s, size, fill, font="gothic", anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" style="font:400 {size}px {font}" fill="{fill}">{s}</text>'


def chart(s, mode):
    c, weeks = THEME[mode], s["weeks"]
    peak = max(n for _, n in weeks) or 1
    step = next(k for k in (5, 10, 20, 25, 50, 100, 200, 500, 1000) if peak / k <= 4)
    top = max(peak, step)
    x = lambda i: X0 + (X1 - X0) * i / (len(weeks) - 1)
    y = lambda n: BASE - (BASE - TOP) * n / top
    pts = [(x(i), y(n)) for i, (_, n) in enumerate(weeks)]
    line = curve(pts)
    o = ""
    for i, (n, label) in enumerate([(s["total"], "contributions"), (s["active"], "active days"), (s["best"], "days, best streak"), (s["merged"], "public PRs merged")]):
        o += text(4 + i * 312, 72, f"{n:,}", 72, c["ink"], "mincho") + text(7 + i * 312, 108, label, 23, c["sub"])
    for v in range(0, int(top) + 1, step):
        o += f'<path d="M{X0} {y(v):.1f}H{X1}" stroke="{c["grid"]}" stroke-width="1.5"/>' + text(X0 - 14, y(v) + 6, v, 18, c["sub"], anchor="end")
    last = None
    for i, (d, _) in enumerate(weeks):
        month = dt.date.fromisoformat(d).strftime("%b")
        if month != last and 1 <= i < len(weeks) - 1 and (last or i):
            o += text(x(i), BASE + 32, month, 19, c["sub"])
        last = month
    o += f'<path d="{line}L{X1} {BASE}H{X0}Z" fill="url(#sea)"/><path d="{line}" fill="none" stroke="{c["line"]}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
    k = max(range(len(weeks)), key=lambda i: weeks[i][1])
    d = dt.date.fromisoformat(weeks[k][0])
    right = k < len(weeks) * .7
    o += f'<circle cx="{pts[k][0]:.1f}" cy="{pts[k][1]:.1f}" r="7" fill="{c["dot"]}" stroke="{c["page"]}" stroke-width="3"/>'
    o += text(pts[k][0] + (18 if right else -18), pts[k][1] + 7, f"{weeks[k][1]} in the week of {d:%B} {d.day}", 21, c["ink"], anchor="start" if right else "end")
    label = f"{s['total']} contributions in the past year on {s['active']} active days, best streak {s['best']} days, {s['merged']} public pull requests merged. Busiest week: {weeks[k][1]} contributions, starting {d:%B} {d.day}."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{label}"><title>{label}</title>
<style>{faces("mincho", "gothic")}</style>
<defs><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c['line']}" stop-opacity=".3"/><stop offset="1" stop-color="{c['line']}" stop-opacity=".06"/></linearGradient></defs>
{text(4, 158, "Contributions per week", 21, c["ink"])}{o}</svg>
"""


if __name__ == "__main__":
    stats = fetch()
    for mode in THEME:
        (ROOT.parent / "assets" / f"year-{mode}.svg").write_text(chart(stats, mode), encoding="utf-8")
    print({k: v for k, v in stats.items() if k != "weeks"})
