"""drawing helpers shared by every graphic"""
import base64, math, os, pathlib, random, subprocess, tempfile
V=pathlib.Path(__file__).resolve().parent
FONTS=V.parent/'fonts'
CHROME=os.environ.get('CHROME','/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
def faces(*names):
    """fonts embedded as data, so every graphic renders the same everywhere"""
    return ''.join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{base64.b64encode((FONTS/f'{n}.woff2').read_bytes()).decode()}) format('woff2')}}" for n in names)
def grad(i,stops,x1=0,y1=0,x2=0,y2=1):
    return f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a[0]}"' if a else '')+'/>' for o,c,*a in stops)+'</linearGradient>'
def stipple(i,color,freq=.9,seed=3):
    """grainy print shading: turns a soft alpha gradient into a spray of dots"""
    return f'''<filter id="{i}" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{seed}"/>
<feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1.6 0 0 0 -.3" result="n"/><feComposite in="SourceAlpha" in2="n" operator="arithmetic" k2="1" k3="1" k4="-1"/>
<feComponentTransfer><feFuncA type="linear" slope="5"/></feComponentTransfer><feComposite in2="SourceAlpha" operator="in" result="d"/><feFlood flood-color="{color}"/><feComposite in2="d" operator="in"/></filter>'''
def spiral(cx,cy,r0,r1,turns,a0=0,n=46):
    """smooth Archimedean spiral as cubic beziers"""
    N=int(turns*12); P=[]
    for k in range(N+1):
        a=a0+k/12*math.tau; r=r0+(r1-r0)*k/N; P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return smooth(P)
def smooth(P,t=1/6):
    d=f'M{P[0][0]:.1f} {P[0][1]:.1f}'
    for i in range(len(P)-1):
        p0=P[max(i-1,0)];p1=P[i];p2=P[i+1];p3=P[min(i+2,len(P)-1)]
        d+=f'C{p1[0]+(p2[0]-p0[0])*t:.1f} {p1[1]+(p2[1]-p0[1])*t:.1f} {p2[0]-(p3[0]-p1[0])*t:.1f} {p2[1]-(p3[1]-p1[1])*t:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d
def kumo(x,y,s,rows,fill,op=1):
    """woodblock cloud: stacked rounded bands. rows = [(dx, width)]"""
    h=22*s; return f'<g fill="{fill}" opacity="{op}">'+''.join(f'<rect x="{x+dx*s:.1f}" y="{y+i*h*.92:.1f}" width="{w*s:.1f}" height="{h:.1f}" rx="{h/2:.1f}"/>' for i,(dx,w) in enumerate(rows))+'</g>'
def shoot(svg,w,h,out,scale=1.5):
    """render an SVG to PNG with headless Chrome"""
    with tempfile.TemporaryDirectory() as t:
        f=pathlib.Path(t)/'a.html'; f.write_text(f'<!doctype html><meta charset=utf-8><style>{faces("mincho","gothic","gothicm")}html,body{{margin:0;background:transparent}}svg{{display:block}}</style>{svg}')
        subprocess.run([CHROME,'--headless','--disable-gpu','--hide-scrollbars',f'--user-data-dir={t}/p','--default-background-color=00000000',f'--force-device-scale-factor={scale}',f'--window-size={w},{h}','--virtual-time-budget=3000',f'--screenshot={out}',f'file://{f}'],capture_output=True,timeout=55,check=True)
