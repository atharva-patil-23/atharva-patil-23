"""Redraws the artwork into assets/. Needs Chrome and Pillow: python3 system/art/render.py"""
import io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from hero import H, W, hero, still
from lib import *
from page import HEADS, ending, heading, tools
from prints import ITEMS, card
import prints

OUT = V.parent.parent / 'assets'

def webp(svg, w, h, scale, q):
    with tempfile.TemporaryDirectory() as t:
        shoot(svg, w, h, f'{t}/a.png', scale)
        b = io.BytesIO(); Image.open(f'{t}/a.png').save(b, 'WEBP', quality=q, method=6)
        return b.getvalue()

def one(job):
    kind, x, m = job
    if kind == 'hero':
        pic = webp(still(m), W, H, 1.5, 88)
        (OUT / f'hero-{m}.svg').write_text(hero(m, base64.b64encode(pic).decode()))
    else:
        (OUT / f'{x[0]}-{m}.webp').write_bytes(webp(card(x, m), prints.W, prints.H, 1.5, 88))

if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    modes = ('light', 'dark')
    for m in modes:
        for slug, *h in HEADS:
            (OUT / f'h-{slug}-{m}.svg').write_text(heading(*h, m))
        (OUT / f'tools-{m}.svg').write_text(tools(m))
        (OUT / f'ending-{m}.svg').write_text(ending(m))
    jobs = [('hero', None, m) for m in modes] + [('print', i, m) for i in ITEMS for m in modes]
    with ThreadPoolExecutor(5) as ex:
        list(ex.map(one, jobs))
    print(len(list(OUT.iterdir())), 'files')
