"""the banner: two kids, a pirate ship and a spiral sun"""
from lib import *
W,H,HZ=1600,720,468
ALT='Atharva Patil. i build things. some of them actually work. A straw-hat kid and a headband kid watch a pirate ship cross the sunset.'
SX,SY,SR=1010,352,186
PAL={'light':dict(halo='#ffe2b4',sky=[(0,'#f3e8d6'),(.38,'#f6dcbc'),(.72,'#f3b48c'),(1,'#ea8f6c')],sun=[(0,'#dd4630'),(1,'#f0804f')],ring='#ffd9ae',cloud='#fff6e6',cloud2='#f9d2ac',isle=['#d98f7e','#b56f72'],
  sea=[(0,'#e29a7c'),(.16,'#b87a7c'),(.48,'#52648a'),(1,'#1f2c4d')],glint='#f5a06b',glint2='#ffe3bd',line='#f7dcc0',ink='#1c2135',text='#22263a',sub='#4a4150',hull='#3a2b33',sail='#fff3df',sailsh='#e8c9a5',skin='#f0b58c',cliff='#1c2135',cliff2='#33405f',gold='#eab54f',goldsh='#c98a34',red='#d8432c',orange='#ee7b36',navy='#25335a',hair='#f2c04e',pine='#22314a',pine2='#3c5468'),
 'dark':dict(halo='#c8745a',sky=[(0,'#0c1124'),(.42,'#1c2147'),(.76,'#553a63'),(1,'#a45a63')],sun=[(0,'#f8e6bd'),(1,'#f0a56c')],ring='#d98a5a',cloud='#3b3c6c',cloud2='#6a4a72',isle=['#70455f','#452f52'],
  sea=[(0,'#8d5364'),(.16,'#574066'),(.48,'#20294f'),(1,'#0a0f21')],glint='#f0b57c',glint2='#fbe6bd',line='#8f88b8',ink='#080b18',text='#f6ead6',sub='#cfc3c4',hull='#140f1e',sail='#f3dfc0',sailsh='#b98d78',skin='#d99a78',cliff='#080b18',cliff2='#1c2444',gold='#e2ab4b',goldsh='#a86e2f',red='#c93d2c',orange='#db6a30',navy='#1b2750',hair='#e8b548',pine='#0d1428',pine2='#232e54')}

def branch(p):
    """leafy branch reaching in from the top right corner"""
    r=random.Random(8); stems=[[(1640,-10),(1560,34),(1470,62),(1380,70),(1296,96)],[(1560,34),(1520,84),(1470,118),(1424,128)],[(1470,62),(1420,36),(1366,22),(1330,24)],[(1640,40),(1600,104),(1556,150),(1530,186)]]
    g=''
    for i,S in enumerate(stems):
        g+=f'<path d="{smooth(S)}" fill="none" stroke="{p["pine"]}" stroke-width="{[7,4.5,4,5][i]}" stroke-linecap="round"/>'
    for S in stems:
        for j in range(len(S)-1):
            (x0,y0),(x1,y1)=S[j],S[j+1]; ang=math.degrees(math.atan2(y1-y0,x1-x0))
            for k in range(3 if j else 2):
                u=(k+.5)/3; side=1 if (k+j)%2 else -1; sc=r.uniform(.85,1.3)*(1 if j<len(S)-2 else .9)
                col=p['pine'] if r.random()<.6 else (p['pine2'] if r.random()<.62 else p['orange'])
                g+=f'<g transform="translate({x0+(x1-x0)*u:.0f} {y0+(y1-y0)*u:.0f}) rotate({ang+side*r.uniform(28,62):.0f}) scale({sc:.2f})">{leaf(p,col)}</g>'
        (x0,y0),(x1,y1)=S[-2],S[-1]; g+=f'<g transform="translate({x1} {y1}) rotate({math.degrees(math.atan2(y1-y0,x1-x0)):.0f})">{leaf(p,p["pine"])}</g>'
    return g

def hat(p): return f'''<ellipse cx="0" cy="-83" rx="38" ry="8.5" fill="{p["gold"]}"/><path d="M-38 -83C-30 -73 30 -73 38 -83C30 -77 -30 -77 -38 -83Z" fill="{p["goldsh"]}"/>
<path d="M-21 -85C-22 -116 22 -116 21 -85C12 -79 -12 -79 -21 -85Z" fill="{p["gold"]}"/><path d="M-21.3 -86C-12 -79.5 12 -79.5 21.3 -86L20.6 -95C11 -89 -11 -89 -20.6 -95Z" fill="{p["red"]}"/>
<path d="M-9 -106C-3 -109 4 -109 10 -105M-14 -99C-6 -103 6 -103 15 -98" stroke="{p["goldsh"]}" stroke-width="1.4" fill="none" opacity=".7"/>'''
def kid_hat(x,y,s,p):
    return f'''<g transform="translate({x} {y}) scale({s})"><path d="M-21 -50C-35 -36 -41 -18 -43 2" stroke="{p["skin"]}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M21 -50C33 -36 38 -18 41 2" stroke="{p["skin"]}" stroke-width="9" fill="none" stroke-linecap="round"/>
<path d="M-31 4C-34 -8 -30 -18 -24 -22H24C30 -18 34 -8 31 4Z" fill="{p["navy"]}"/><path d="M-24 -12C-27 -34 -27 -52 -15 -59C-6 -62 6 -62 15 -59C27 -52 27 -34 24 -12C10 -8 -10 -8 -24 -12Z" fill="{p["red"]}"/>
<path d="M-24 -14C-10 -9 10 -9 24 -14L24.6 -21C10 -16 -10 -16 -24.6 -21Z" fill="{p["gold"]}"/><path d="M0 -60V-20" stroke="{p["ink"]}" stroke-width="1.2" opacity=".25"/>
<path d="M-6 -66H6V-57C2 -55 -2 -55 -6 -57Z" fill="{p["skin"]}"/><path d="M-19 -84C-21 -70 -14 -63 -9 -64L-6 -60L-2 -65L3 -60L6 -65L11 -62C16 -66 20 -74 19 -84Z" fill="{p["ink"]}"/><g transform="rotate(-7 0 -84)">{hat(p)}</g></g>'''
def tails_svg(p): return f'''<g class="tails"><path d="M12 -84C28 -92 40 -80 54 -88C62 -92 68 -90 74 -94C72 -84 62 -80 54 -79C40 -76 30 -82 13 -78Z" fill="{p["navy"]}"/><path d="M12 -81C24 -80 34 -68 47 -72C54 -74 60 -71 66 -73C62 -64 54 -62 46 -63C34 -62 24 -72 11 -76Z" fill="{p["navy"]}"/></g>'''
def kid_band(x,y,s,p,tails=True):
    return f'''<g transform="translate({x} {y}) scale({s})">{tails_svg(p) if tails else ''}<path d="M-32 4C-36 -8 -31 -18 -25 -22H25C31 -18 36 -8 32 4Z" fill="{p["orange"]}"/>
<path d="M-26 -10C-32 -34 -31 -52 -16 -60C-6 -63 6 -63 16 -60C31 -52 32 -34 26 -10C10 -5 -10 -5 -26 -10Z" fill="{p["orange"]}"/><path d="M-29 -38C-30 -50 -25 -57 -16 -60C-6 -63 6 -63 16 -60C25 -57 30 -50 29 -38C20 -47 10 -50 0 -50S-20 -47 -29 -38Z" fill="{p["ink"]}"/>
<path d="M-26 -48C-36 -36 -39 -20 -35 0M26 -48C36 -36 39 -20 35 0" stroke="{p["orange"]}" stroke-width="9.500" fill="none" stroke-linecap="round"/><path d="M-25 -36C-27 -26 -27 -16 -26 -6M25 -36C27 -26 27 -16 26 -6" stroke="{p["ink"]}" stroke-width="1.3" opacity=".3" fill="none"/>
<path d="{spiral(0,-31,1,9,2.1,1)}" fill="none" stroke="{p["red"]}" stroke-width="3" stroke-linecap="round"/><path d="M-7 -68H7V-59H-7Z" fill="{p["skin"]}"/>
<path d="M-20 -74C-25 -80 -30 -82 -35 -81C-31 -87 -27 -90 -23 -92C-28 -96 -31 -100 -33 -106C-27 -104 -22 -104 -18 -104C-20 -110 -20 -116 -18 -122C-13 -117 -9 -114 -6 -111C-4 -118 0 -123 5 -127C6 -121 8 -116 10 -112C14 -116 19 -118 25 -119C22 -113 21 -109 21 -104C26 -105 31 -104 36 -101C30 -98 26 -95 24 -91C28 -89 32 -86 34 -81C29 -82 24 -80 20 -74C17 -66 10 -63 6 -64L2 -60L-3 -65L-8 -61C-14 -64 -18 -68 -20 -74Z" fill="{p["hair"]}"/>
<path d="M-22.5 -86C-10 -79 10 -79 22.5 -86L22 -77C10 -71 -10 -71 -21.5 -77Z" fill="{p["navy"]}"/><path d="M8 -84l8 -2l1 9l-8 2z" fill="{p["navy"]}"/></g>'''

def ship(x,y,s,p):
    return f'''<g transform="translate({x} {y}) scale({s})"><g class="ship"><path d="M-34 -28V-148M34 -28V-172" stroke="{p["hull"]}" stroke-width="4" stroke-linecap="round"/>
<path d="M34 -172L62 -165C54 -160 58 -157 50 -152L34 -156Z" fill="{p["ink"]}"/><path d="M-34 -148L-12 -142C-18 -138 -16 -136 -22 -132L-34 -135Z" fill="{p["red"]}"/>
<path d="M-4 -148C18 -142 50 -142 74 -148C86 -118 84 -84 74 -56C50 -46 18 -46 -4 -56C10 -84 10 -118 -4 -148Z" fill="{p["sail"]}"/><path d="M52 -144.500C62 -116 62 -82 52 -50C60 -51.500 68 -53.500 74 -56C84 -84 86 -118 74 -148C68 -146 60 -145 52 -144.500Z" fill="{p["sailsh"]}" opacity=".6"/>
<path d="M-66 -126C-50 -121 -28 -121 -14 -126C-5 -104 -6 -78 -14 -56C-28 -49 -50 -49 -66 -56C-56 -78 -56 -104 -66 -126Z" fill="{p["sail"]}"/><path d="M-28 -123C-21 -102 -21 -76 -28 -51.500C-22 -52.500 -18 -54 -14 -56C-6 -78 -5 -104 -14 -126C-18 -124.500 -23 -123.500 -28 -123Z" fill="{p["sailsh"]}" opacity=".6"/>
<g transform="translate(34 -46) scale(.62)">{hat(p)}</g>
<path d="M-98 -44C-90 -36 -76 -32 -60 -31H56C72 -32 84 -38 92 -50L106 -46C102 -22 88 -4 66 2H-66C-86 -4 -96 -20 -98 -44Z" fill="{p["hull"]}"/><path d="M-94 -30C-60 -19 56 -19 101 -32" fill="none" stroke="{p["gold"]}" stroke-width="2.6" opacity=".85"/>
<circle cx="103" cy="-50" r="12" fill="{p["orange"]}"/><circle cx="104" cy="-50" r="7" fill="{p["gold"]}"/></g></g>'''

def leaf(p,c): return f'<path d="M0 0C8 -13 26 -15 44 -4C30 10 10 11 0 0Z" fill="{c}"/><path d="M-9 1C6 -1 22 -3 36 -3.500" stroke="{p["ink"]}" stroke-width="1.3" opacity=".45" fill="none"/>'

def parts(mode,tails=True):
    p=PAL[mode]; r=random.Random(11)
    defs=grad('sky',p['sky'])+grad('sun',p['sun'])+grad('sea',p['sea'])+grad('up',[(0,'#000',0),(1,'#000',.75)])+grad('dn',[(0,'#000',.6),(1,'#000',0)])+grad('sidesh',[(0,'#000',0),(.55,'#000',.05),(1,'#000',.7)],0,0,1,1)
    defs+=stipple('gSun',p['sun'][1][1] if mode=='light' else '#e08a52')+stipple('gSky',p['sky'][3][1],.8,5)+stipple('gSkyTop',p['cloud'] if mode=='light' else '#05070f',.8,9)+stipple('gSea',p['sea'][3][1],.8,7)+stipple('gCliff',p['cliff2'],.9,2)
    defs+=f'<clipPath id="sunclip"><circle cx="{SX}" cy="{SY}" r="{SR}"/></clipPath><clipPath id="above"><rect width="{W}" height="{HZ}"/></clipPath><radialGradient id="halo"><stop offset=".5" stop-color="{p["halo"]}" stop-opacity=".5"/><stop offset=".7" stop-color="{p["halo"]}" stop-opacity=".18"/><stop offset="1" stop-color="{p["halo"]}" stop-opacity="0"/></radialGradient>'
    s=f'<rect width="{W}" height="{H}" fill="url(#sky)"/><rect y="200" width="{W}" height="{HZ-200}" fill="url(#up)" filter="url(#gSky)" opacity=".55"/><rect width="{W}" height="240" fill="url(#dn)" filter="url(#gSkyTop)" opacity=".5"/>'
    s+=f'<g clip-path="url(#above)"><circle cx="{SX}" cy="{SY}" r="{SR*1.95}" fill="url(#halo)"/><circle cx="{SX}" cy="{SY}" r="{SR}" fill="url(#sun)"/><g clip-path="url(#sunclip)"><path d="{spiral(SX,SY,6,SR*1.02,4.6,2.2)}" fill="none" stroke="{p["ring"]}" stroke-width="9" stroke-linecap="round" opacity=".26"/><rect x="{SX-SR}" y="{SY-SR}" width="{2*SR}" height="{2*SR}" fill="url(#sidesh)" filter="url(#gSun)" opacity=".8"/></g>'
    s+=kumo(700,262,.9,[(70,190),(0,330),(110,200)],p['cloud'],.92)+kumo(1108,300,.95,[(60,170),(0,300),(120,230)],p['cloud'],.9)+kumo(1210,392,1.0,[(80,260),(0,420)],p['cloud2'],.95)+kumo(560,404,.9,[(40,210),(0,330)],p['cloud2'],.9)+kumo(-60,420,1.0,[(40,300),(0,420)],p['cloud2'],.8)
    s+=f'<path d="M0 {HZ}V452C60 448 96 430 150 426S236 446 300 450S420 462 480 {HZ}Z" fill="{p["isle"][0]}" opacity=".75"/><path d="M1260 {HZ}C1310 456 1340 430 1390 424C1420 420 1440 404 1476 402C1520 400 1560 424 1600 430V{HZ}Z" fill="{p["isle"][0]}" opacity=".8"/><path d="M1400 {HZ}C1450 458 1500 446 1600 444V{HZ}Z" fill="{p["isle"][1]}" opacity=".85"/></g>'
    s+=f'<rect y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#sea)"/><rect y="{HZ+60}" width="{W}" height="{H-HZ-60}" fill="url(#up)" filter="url(#gSea)" opacity=".7"/>'
    # engraved wave lines, longer and bolder toward the viewer
    y=HZ+10
    while y<H:
        k=(y-HZ)/(H-HZ); x=r.uniform(-80,0)
        while x<W:
            L=r.uniform(40,120)*(.5+1.6*k); a=3+7*k
            if r.random()<.62 and abs(x+L/2-SX)>SR*(.95-.4*k): s+=f'<path d="M{x:.0f} {y:.1f}q{L/4:.0f} {-a:.1f} {L/2:.0f} 0t{L/2:.0f} 0" fill="none" stroke="{p["line"]}" stroke-width="{1+1.1*k:.1f}" stroke-linecap="round" opacity="{.16+.2*k:.2f}"/>'
            x+=L+r.uniform(20,120)
        y+=9+13*k
    # sun on the water
    gl=''; y=HZ+5
    while y<H-16:
        k=(y-HZ)/(H-HZ)
        for _ in range(2 if k<.5 else 1):
            w=r.uniform(.25,1)*SR*(1.55-1.05*k); x=SX+r.uniform(-1,1)*SR*(.42-.1*k)-w/2; h=4+5*k
            gl+=f'<rect class="g g{r.randint(0,3)}" x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.1f}" rx="{h/2:.1f}" fill="{p["glint2"] if r.random()<.34 else p["glint"]}" opacity="{.95-.45*k:.2f}"/>'
        y+=9+9*k
    cliff=f'<path d="M1600 566C1560 556 1500 560 1446 566C1392 571 1330 572 1290 590C1252 606 1236 640 1222 668C1214 686 1196 700 1190 720H1600Z" fill="{p["cliff"]}"/><path d="M1600 566C1560 556 1500 560 1446 566C1392 571 1330 572 1290 590C1252 606 1236 640 1222 668C1214 686 1196 700 1190 720H1600Z" fill="url(#dn)" filter="url(#gCliff)" opacity=".8"/>'
    gx=random.Random(5)
    for _ in range(58):
        x=gx.uniform(1292,1600); yb=590-(x-1290)*.16 if x<1400 else 569-(x-1400)*.02; cliff+=f'<path d="M{x:.0f} {yb+5:.0f}q{gx.uniform(-1,3):.0f} -8 {gx.uniform(2,9):.0f} -{gx.uniform(9,20):.0f}" stroke="{p["cliff"]}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
    fig=kid_hat(1392,577,1.02,p)+kid_band(1496,572,1.02,p,tails)
    return p,defs,s,gl,cliff,fig
def text(p):
    v='アタルヴァ・パティル'
    return f'''<g fill="{p["text"]}"><text x="156" y="214" style="font:400 128px mincho;letter-spacing:-2px">Atharva</text><text x="156" y="338" style="font:400 128px mincho;letter-spacing:-2px">Patil</text></g>
<text x="162" y="394" style="font:400 25px gothic;letter-spacing:.6px" fill="{p["sub"]}">i build things. some of them actually work.</text>
<text x="104" y="124" style="font:400 19px mincho;writing-mode:vertical-rl;letter-spacing:5px" fill="{p["text"]}" opacity=".8">{v}</text>'''
LEAVES=[(1210,128,-20,.8,'orange'),(1130,196,18,.55,'gold'),(742,176,-32,.6,'orange')]
def still(mode):
    """everything that never moves, rendered once to a picture"""
    p,defs,s,gl,cliff,fig=parts(mode,tails=False)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{defs}</defs>{s}{branch(p)}{fig}{cliff}{text(p)}</svg>'
def hero(mode,picture):
    """the picture with the moving parts drawn on top"""
    p,_,_,gl,_,_=parts(mode)
    lv=''.join(f'<g transform="translate({x} {y})"><g class="leaf l{i}"><g transform="rotate({a}) scale({k})">{leaf(p,p[c])}</g></g></g>' for i,(x,y,a,k,c) in enumerate(LEAVES))
    css='''.g{animation:g 6s ease-in-out infinite}.g1{animation-delay:-1.5s}.g2{animation-delay:-3s}.g3{animation-delay:-4.5s}@keyframes g{50%{transform:translateX(16px);opacity:.45}}
.ship{transform-origin:0 0;animation:s 7s ease-in-out infinite}@keyframes s{0%,100%{transform:rotate(-1.3deg)}50%{transform:translateY(-3px) rotate(1.3deg)}}
.tails{transform-origin:12px -82px;animation:t 3.6s ease-in-out infinite}@keyframes t{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(6deg) scaleX(.95)}}
.leaf{animation:l 17s linear infinite}.l1{animation-duration:23s;animation-delay:-9s}.l2{animation-duration:20s;animation-delay:-4s}
@keyframes l{0%{transform:translate(90px,-70px) rotate(-25deg);opacity:0}10%{opacity:1}50%{transform:translate(-60px,90px) rotate(40deg)}88%{opacity:1}100%{transform:translate(-250px,250px) rotate(-30deg);opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{ALT}"><title>{ALT}</title><style>{css}</style><defs><clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs><g clip-path="url(#r)"><image width="{W}" height="{H}" href="data:image/webp;base64,{picture}"/>{gl}{ship(868,HZ+7,.74,p)}<g transform="translate(1496 572) scale(1.02)">{tails_svg(p)}</g>{lv}</g></svg>'''
