"""one small print per project"""
from lib import *
from hero import leaf, hat, PAL
W,A,H=720,380,588
INK,CREAM,RED,GOLD,NAVY,TEAL,ORG='#1c2135','#fbf0dc','#d8432c','#eab54f','#2b3a63','#5d8a8b','#ee7b36'
def scales(y,R,fill,line,rows,clip,w=W):
    """seigaiha: overlapping concentric wave scales"""
    g=f'<g clip-path="url(#{clip})"><rect width="{W}" height="{A}" fill="{fill}"/>'
    for j in range(rows):
        cy=y+j*R*.5; off=(j%2)*R
        for i in range(-1,int(w/(2*R))+2):
            cx=i*2*R+off; g+=f'<circle cx="{cx:.1f}" cy="{cy+R:.1f}" r="{R}" fill="{fill}" stroke="{line}" stroke-width="2"/>'+''.join(f'<circle cx="{cx:.1f}" cy="{cy+R:.1f}" r="{R*k:.1f}" fill="none" stroke="{line}" stroke-width="2"/>' for k in (.7,.4))
    return g+'</g>'
def bg(c1,c2,i='bg'): return grad(i,[(0,c1),(1,c2)]),f'<rect width="{W}" height="{A}" fill="url(#{i})"/>'
def spray(c,y0=0,h=A,op=.6,up=True,i='sp',f=.85):
    return stipple(i,c,f)+grad(i+'g',[(0,'#000',0),(1,'#000',.8)] if up else [(0,'#000',.8),(1,'#000',0)]),f'<rect y="{y0}" width="{W}" height="{h}" fill="url(#{i}g)" filter="url(#{i})" opacity="{op}"/>'

def cha():
    d,b=bg('#f3b27f','#e4593c'); d2,b2=spray('#c93a25'); 
    d+=d2+f'<clipPath id="w1"><path d="M0 262C90 236 190 240 280 264S480 300 580 270 690 250 720 254V380H0Z"/></clipPath><clipPath id="w2"><path d="M0 318C110 296 200 318 320 326S560 306 720 324V380H0Z"/></clipPath>'
    boat=f'''<g transform="translate(372 276) rotate(-5)"><path d="M-150 -58L0 -42L150 -58L92 22H-92Z" fill="{CREAM}"/><path d="M0 -42L150 -58L92 22H26Z" fill="#e9d3b2"/><path d="M0 -184L74 -50L0 -42L-74 -50Z" fill="#fff8ea"/><path d="M0 -184L74 -50L0 -42Z" fill="#ecd8b8"/>
<g stroke="{NAVY}" stroke-width="4" stroke-linecap="round" opacity=".55"><path d="M-20 -118H-4M-32 -98H-6M-44 -78H-10"/></g><rect x="14" y="-94" width="30" height="30" rx="5" fill="{RED}"/><path d="{spiral(29,-79,1,9,1.8)}" stroke="{CREAM}" stroke-width="2.6" fill="none" stroke-linecap="round"/>
<path d="M-126 -34L-92 22H-60Z" fill="#f3e2c5"/></g>'''
    return d,b+b2+f'<circle cx="560" cy="118" r="58" fill="{CREAM}" opacity=".95"/>'+kumo(470,120,.8,[(40,150),(0,230)],'#f7cda2',.95)+kumo(40,86,.8,[(60,150),(0,260),(90,140)],'#f9d8b4',.8)+scales(236,46,'#3c5080','#8fa3c9',5,'w1')+boat+scales(296,46,NAVY,'#7f93bd',5,'w2')

def mayfly():
    d,b=bg('#0f1530','#3a3264'); d+=f'<radialGradient id="gl"><stop offset="0" stop-color="#fff3cf"/><stop offset=".16" stop-color="#ffe09a" stop-opacity=".95"/><stop offset=".45" stop-color="#f3a765" stop-opacity=".32"/><stop offset="1" stop-color="#f3a765" stop-opacity="0"/></radialGradient>'
    d2,b2=spray('#0b1024',0,200,.9,False); d+=d2
    r=random.Random(4); stars=''.join(f'<circle cx="{r.randint(10,710)}" cy="{r.randint(10,230)}" r="{r.uniform(.8,2):.1f}" fill="#f3e3c3" opacity="{r.uniform(.3,.9):.1f}"/>' for _ in range(34))
    wing='M0 0C-30 -66 -104 -128 -150 -120C-168 -84 -98 -18 0 0Z'
    fly=f'''<g transform="translate(366 176) rotate(14)"><circle r="176" fill="url(#gl)"/><g fill="#fdf0cf" opacity=".8"><path d="{wing}"/><path d="{wing}" transform="scale(-1 1)"/></g><g fill="#fff8e2" opacity=".55"><path d="M0 4C-40 -14 -92 -18 -108 2C-96 26 -40 24 0 8Z"/><path d="M0 4C40 -14 92 -18 108 2C96 26 40 24 0 8Z"/></g>
<g stroke="#c98a4a" stroke-width="1.6" fill="none" opacity=".65"><path d="M0 0C-44 -46 -92 -92 -146 -116M0 0C-54 -32 -104 -62 -150 -96M0 0C44 -46 92 -92 146 -116M0 0C54 -32 104 -62 150 -96"/></g>
<path d="M-6 -14C-8 10 -4 46 0 74C4 46 8 10 6 -14C4 -24 -4 -24 -6 -14Z" fill="#3a2b3f"/><circle cy="-22" r="8" fill="#3a2b3f"/><path d="M-1 72C-6 104 -22 130 -44 148M1 72C6 104 22 130 44 148M0 74V146M-4 -28C-8 -40 -16 -48 -26 -52M4 -28C8 -40 16 -48 26 -52" stroke="#3a2b3f" stroke-width="2" fill="none" stroke-linecap="round"/></g>'''
    water=f'<rect y="306" width="{W}" height="74" fill="#171d40"/>'+''.join(f'<rect x="{366-w/2+o}" y="{y}" width="{w}" height="4" rx="2" fill="#ffd88f" opacity="{op}"/>' for y,w,o,op in [(312,170,0,.8),(322,120,14,.7),(332,140,-12,.5),(343,80,10,.45),(355,96,-6,.3),(367,46,4,.25)])
    reeds=''.join(f'<path d="M{x} 380C{x+b*.2:.0f} 320 {x+b*.5:.0f} 260 {x+b} {y}" stroke="#090d1f" stroke-width="{w}" fill="none" stroke-linecap="round"/>' for x,b,y,w in [(40,26,196,5),(66,-20,232,4),(92,40,246,4),(20,-8,262,4),(648,-30,214,5),(676,18,186,5),(704,-16,240,4),(622,-38,272,3.5)])+'<path d="M66 196q8 -28 2 -52q-12 22 -2 52zM694 186q10 -28 4 -54q-13 24 -4 54z" fill="#090d1f"/>'
    return d,b+b2+stars+water+fly+reeds

def forms():
    d,b=bg('#a9c4b2','#4f7f83'); d2,b2=spray('#2f5d68'); d+=d2
    scroll=f'''<g transform="translate(360 190) rotate(-3)"><path d="M-226 92C-120 104 120 104 226 92L232 112C120 126 -120 126 -232 112Z" fill="#1f3f4a" opacity=".35"/><rect x="-224" y="-104" width="448" height="200" fill="{CREAM}"/><rect x="-224" y="-104" width="448" height="12" fill="{RED}"/><rect x="-224" y="84" width="448" height="12" fill="{RED}"/><path d="M-224 -92H-196V84H-224ZM196 -92H224V84H196Z" fill="#ecd8b6"/>
<g fill="{NAVY}"><rect x="-252" y="-122" width="32" height="236" rx="10"/><rect x="220" y="-122" width="32" height="236" rx="10"/></g><g fill="{GOLD}"><rect x="-246" y="-142" width="20" height="24" rx="6"/><rect x="-246" y="110" width="20" height="24" rx="6"/><rect x="226" y="-142" width="20" height="24" rx="6"/><rect x="226" y="110" width="20" height="24" rx="6"/></g>
<path d="M-132 -44H74" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M-132 -20H8" stroke="{INK}" stroke-width="5" stroke-linecap="round" opacity=".35"/>
<g fill="none" stroke-linecap="round"><circle cx="-112" cy="38" r="21" stroke="{INK}" stroke-width="4" opacity=".45"/><path d="M-22 21A24 24 0 1 0 -6 46" stroke="{RED}" stroke-width="9"/><circle cx="58" cy="38" r="21" stroke="{INK}" stroke-width="4" opacity=".45"/><circle cx="132" cy="38" r="21" stroke="{INK}" stroke-width="4" opacity=".45"/></g><circle cx="-26" cy="40" r="8" fill="{RED}"/></g>'''
    return d,b+b2+kumo(-50,60,.95,[(30,210),(0,330),(120,160)],'#d6e0c9',.75)+kumo(520,300,.95,[(70,170),(0,300)],'#7fa6a0',.7)+scroll

def flow():
    d,b=bg('#f6d998','#e9a63f'); d2,b2=spray('#c97f2a'); d+=d2
    cx,cy=372,196; arms=''
    for k in range(6):
        arms+=f'<path d="{spiral(cx,cy,40,480,1.9,k*math.tau/6)}" fill="none" stroke="{[NAVY,"#3f5a8c",RED,NAVY,"#3f5a8c",CREAM][k]}" stroke-width="{[15,9,11,15,9,9][k]}" stroke-linecap="round" opacity="{[1,.9,1,1,.9,1][k]}"/>'
    return d,b+b2+f'<g transform="translate({cx} {cy}) scale(1 .78) translate({-cx} {-cy})">{arms}</g><ellipse cx="{cx}" cy="{cy}" rx="47" ry="39" fill="#efb455"/><circle cx="{cx}" cy="{cy}" r="30" fill="{RED}"/><path d="{spiral(cx,cy,2,20,2.1)}" fill="none" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/><g transform="translate(560 92) rotate(24) scale(1.7)">{leaf(PAL["light"],"#2f7f6c")}</g><g transform="translate(140 262) rotate(-30) scale(1.3)">{leaf(PAL["light"],"#2f7f6c")}</g>'

def convo():
    d,b=bg('#f9e3cb','#eea588'); d2,b2=spray('#dd7c62'); d+=d2
    def snail(x,f,shell,sh2,body):
        return f'''<g transform="translate({x} 306) scale({f} 1)"><path d="M-112 0C-100 -16 -70 -22 -30 -24L52 -26C66 -30 70 -60 70 -88C70 -112 86 -126 106 -124C128 -122 138 -104 134 -84C128 -50 122 -14 100 -4C90 0 80 0 70 0Z" fill="{body}"/><path d="M92 -120C88 -142 84 -152 78 -164M112 -122C114 -142 118 -152 126 -162" stroke="{body}" stroke-width="7" stroke-linecap="round"/><circle cx="77" cy="-168" r="12" fill="{CREAM}"/><circle cx="127" cy="-166" r="12" fill="{CREAM}"/><circle cx="81" cy="-168" r="5.500" fill="{INK}"/><circle cx="131" cy="-166" r="5.500" fill="{INK}"/>
<path d="M112 -84q10 6 20 0" stroke="{INK}" stroke-width="3.500" fill="none" stroke-linecap="round"/><circle cx="-20" cy="-92" r="76" fill="{shell}"/><path d="{spiral(-20,-92,4,66,2.6,.6)}" fill="none" stroke="{sh2}" stroke-width="9" stroke-linecap="round"/>
<g transform="translate(-20 -172) rotate(-4)"><rect x="-54" y="-20" width="108" height="15" rx="7.500" fill="{INK}"/><rect x="-60" y="-20" width="28" height="27" rx="8" fill="{INK}"/><rect x="32" y="-20" width="28" height="27" rx="8" fill="{INK}"/></g></g>'''
    dots=''.join(f'<circle cx="{x}" cy="128" r="8" fill="{NAVY}"/>' for x in (334,360,386))
    return d,b+b2+f'<circle cx="360" cy="128" r="62" fill="{CREAM}"/>{dots}<path d="M0 302C160 292 560 292 720 302V380H0Z" fill="{NAVY}"/>'+''.join(f'<path d="M{x} {y}h{w}" stroke="#7f93bd" stroke-width="2.500" stroke-linecap="round" opacity=".5"/>' for x,y,w in [(60,330,90),(210,346,140),(430,334,70),(540,352,120),(90,364,60),(400,366,90)])+snail(150,1,RED,'#f8b48c','#f4d7a6')+snail(570,-1,GOLD,'#a8692a','#dfe3d2')

def devbay():
    d,b=bg('#3d3a6b','#f0a07c'); d2,b2=spray('#e9805f',120,160,.6); d+=d2+grad('beam',[(0,'#ffe9b5',.85),(1,'#ffe9b5',0)],1,0,0,0)+grad('bay',[(0,'#a5607a'),(1,'#1f2850')])
    light=f'''<path d="M522 92L0 20V150Z" fill="url(#beam)"/><path d="M500 288L510 118H560L570 288Z" fill="{CREAM}"/><path d="M535 118H560L570 288H540Z" fill="#dcc3a6"/><path d="M506 190L508 158H562L564 190ZM502 256L504 224H566L568 256Z" fill="{RED}"/><rect x="502" y="108" width="66" height="12" rx="4" fill="{INK}"/><rect x="516" y="76" width="38" height="32" fill="#ffe7a8"/><path d="M516 76V108M528 76V108M542 76V108M554 76V108" stroke="{INK}" stroke-width="3"/><path d="M508 78C514 56 556 56 562 78Z" fill="{RED}"/><path d="M535 60V46" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'''
    from hero import ship
    return d,b+b2+''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{CREAM}" opacity=".8"/>' for x,y in [(60,170),(150,200),(262,170),(330,30),(420,160),(610,40),(660,90),(690,30),(230,16)])+f'<path d="M0 262C80 232 150 226 220 244S330 262 380 270H0Z" fill="#8a5478" opacity=".8"/><rect y="268" width="{W}" height="112" fill="url(#bay)"/>'+''.join(f'<rect x="{x}" y="{y}" width="{w}" height="4" rx="2" fill="#ffdca6" opacity="{o}"/>' for x,y,w,o in [(120,284,150,.6),(160,296,90,.5),(90,310,130,.35),(200,326,80,.3),(120,344,60,.25),(330,300,70,.2),(300,352,110,.18)])+ship(196,284,.46,PAL['dark'])+f'<path d="M400 380C420 330 450 300 500 288C560 276 640 284 720 268V380Z" fill="#161b38"/>'+light+f'<path d="M470 300C520 282 590 290 640 282" stroke="#161b38" stroke-width="12" fill="none" stroke-linecap="round"/>'

ITEMS=[('cha-agent',cha,'CHA Export Agent',['A WhatsApp agent that collects and checks','customs documents for Indian exporters.'],'Claude  ·  FastAPI  ·  Twilio  ·  SQLite'),
('mayfly',mayfly,'mayfly',['A desktop pet that lives for 6 to 10 days,','writes you a letter, then dies for real.'],'Electron  ·  FastAPI  ·  Next.js'),
('simpleforms',forms,'SimpleForms',['Forms that ask one question at a time.','No account needed, embeds in two lines.'],'Next.js  ·  Supabase  ·  TypeScript'),
('flowai',flow,'FlowAI',['A task manager that ranks your work for','you, with live team collaboration.'],'React  ·  Node.js  ·  MongoDB  ·  OpenAI'),
('convo',convo,'Convo',['Real-time chat that shows who is online','and keeps your message history.'],'React  ·  Express  ·  MongoDB  ·  Socket.IO'),
('devbay',devbay,'DevBay',['A quiet blogging platform for developers','to share insights and tutorials.'],'React  ·  Express  ·  MongoDB')]
MODE={'light':('#fbf3e4','#22263a','#5b5663','#b4412d','#e6d8bf'),'dark':('#171c33','#f6ead6','#b9b6c4','#f0a273','#2a3152')}
def card(item,mode):
    slug,fn,name,desc,stack=item; paper,ink,sub,acc,edge=MODE[mode]; d,art=fn()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{d}<clipPath id="round"><rect width="{W}" height="{H}" rx="16"/></clipPath><clipPath id="art"><rect width="{W}" height="{A}"/></clipPath></defs>
<g clip-path="url(#round)"><rect width="{W}" height="{H}" fill="{paper}"/><g clip-path="url(#art)">{art}</g></g><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="15" fill="none" stroke="{edge}" stroke-width="2"/>
<text x="36" y="446" style="font:400 45px mincho;letter-spacing:-.5px" fill="{ink}">{name}</text><g style="font:400 25px gothic" fill="{sub}"><text x="37" y="488">{desc[0]}</text><text x="37" y="520">{desc[1]}</text></g><text x="37" y="560" style="font:500 18.500px gothicm;letter-spacing:.5px;white-space:pre" fill="{acc}">{stack}</text></svg>'''
