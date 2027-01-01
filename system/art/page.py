"""section headings, tools and the ending"""
import re
from lib import *
from hero import ship, leaf, PAL
W=1240
T={'light':dict(ink='#22263a',sub='#6b6672',acc='#c2452d',rule='#dccfb8',icon='#2b3048',wave='#a9b4cc'),'dark':dict(ink='#f2e7d5',sub='#a9a6b4',acc='#ee8a5c',rule='#333a55',icon='#e6dcca',wave='#4b5a86')}
def wrap(w,h,b,label='',css='',fonts=('mincho','gothic')): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}"><style>{faces(*fonts)}{css}</style>{b}</svg>'
def heading(en,jp,gloss,m):
    c=T[m]; x=len(en)*26+34
    return wrap(W,96,f'<text x="4" y="62" style="font:400 50px mincho;letter-spacing:-.5px" fill="{c["ink"]}">{en}</text><text x="{W-4}" y="60" text-anchor="end" style="font:400 20px gothic;letter-spacing:.5px" fill="{c["sub"]}">{gloss}<tspan dx="14" style="font:400 30px mincho;letter-spacing:4px" fill="{c["acc"]}">{jp}</tspan></text><path d="M4 89H{W-4}" stroke="{c["rule"]}" stroke-width="2"/>',en)
ICONS=[('python','Python'),('typescript','TypeScript'),('javascript','JavaScript'),('react','React'),('nextdotjs','Next.js'),('tailwindcss','Tailwind'),('nodedotjs','Node.js'),('express','Express'),('fastapi','FastAPI'),('claude','Claude'),('langchain','LangChain'),('langgraph','LangGraph'),('mongodb','MongoDB'),('postgresql','PostgreSQL'),('supabase','Supabase'),('redis','Redis'),('electron','Electron')]
def tools(m):
    c=T[m]; o=''
    for k,(f,n) in enumerate(ICONS):
        row=0 if k<9 else 1; cols=9 if row==0 else 8; i=k if row==0 else k-9; cw=W/9; x=(W-cw*cols)/2+cw*(i+.5); y=26+row*132
        d=re.search(r'<path d="([^"]+)"',(V/f'icons/{f}.svg').read_text())[1]
        o+=f'<path transform="translate({x-23:.1f} {y}) scale(1.917)" d="{d}" fill="{c["icon"]}"/><text x="{x:.1f}" y="{y+82}" text-anchor="middle" style="font:400 20px gothic" fill="{c["sub"]}">{n}</text>'
    return wrap(W,262,o,', '.join(n for _,n in ICONS),fonts=('gothic',))
HEADS=[('projects','Projects','航海','voyages'),('open-source','Open source','仲間','comrades'),('tools','Tools','忍具','ninja tools'),('year','The past year','航海日誌','ship\'s log')]
def ending(m):
    # on the dark page the hull and flag need to be lighter than the background
    boat=PAL[m]|(dict(hull='#8d5a55',ink='#cfc6d8') if m=='dark' else {})
    c=T[m]; wave=smooth([(x,74+5*math.sin(x/46)) for x in range(160,1081,23)])
    return wrap(W,226,f'''<defs>{grad('f',[(0,c['wave'],0),(.3,c['wave'],1),(.7,c['wave'],1),(1,c['wave'],0)],0,0,1,0).replace('x1="0"','gradientUnits="userSpaceOnUse" x1="160"').replace('x2="1"','x2="1080"')}</defs>
<g class="sail"><g>{ship(620,76,.36,boat)}</g></g><path d="{wave}" fill="none" stroke="url(#f)" stroke-width="3" stroke-linecap="round"/>
<text x="623" y="160" text-anchor="middle" style="font:400 46px mincho;letter-spacing:6px" fill="{c['ink']}">つづく</text><text x="620" y="198" text-anchor="middle" style="font:400 21px gothic;letter-spacing:.5px" fill="{c['sub']}">to be continued</text>''','To be continued',
    '.ship{animation:s 6s ease-in-out infinite}@keyframes s{0%,100%{transform:rotate(-2deg)}50%{transform:translateY(-5px) rotate(2deg)}}.sail{animation:d 48s ease-in-out infinite}@keyframes d{0%,100%{transform:translateX(-260px)}50%{transform:translateX(260px)}}@media (prefers-reduced-motion:reduce){*{animation:none!important}}')
