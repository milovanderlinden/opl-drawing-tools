import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
CMD="#36a9e1"; EVT="#f59a3c"; VIEW="#a8d672"; EXT="#c7d3df"; D="#2b3a4a"; GR="#c7d3df"
def n(x,y,c,w=90,h=64,sh=True): return (f'<g filter="url(#sh)">' if sh else '<g>')+f'<rect x="{x-w/2:.0f}" y="{y-h/2:.0f}" width="{w}" height="{h}" rx="4" fill="{c}"/></g>'
def scr(x,y,w=130,h=100,kind=0,sw=5):
    o=f'<g filter="url(#sh)"><rect x="{x-w/2:.0f}" y="{y-h/2:.0f}" width="{w}" height="{h}" rx="6" fill="#fff" stroke="{D}" stroke-width="{sw}"/></g>'
    if kind==0:
        o+=f'<rect x="{x-w*.32:.0f}" y="{y-h*.28:.0f}" width="{w*.5:.0f}" height="{h*.14:.0f}" fill="none" stroke="{D}" stroke-width="{sw*.6:.1f}"/><rect x="{x-w*.32:.0f}" y="{y-h*.05:.0f}" width="{w*.5:.0f}" height="{h*.14:.0f}" fill="none" stroke="{D}" stroke-width="{sw*.6:.1f}"/><rect x="{x+w*.08:.0f}" y="{y+h*.2:.0f}" width="{w*.26:.0f}" height="{h*.14:.0f}" fill="none" stroke="{D}" stroke-width="{sw*.6:.1f}"/>'
    elif kind==1:  # calendar
        o+=''.join(f'<rect x="{x-w*.3+i*w*.15:.0f}" y="{y-h*.25+j*h*.17:.0f}" width="{w*.11:.0f}" height="{h*.12:.0f}" fill="{VIEW if (i+j)%3==0 else "#e3e9ef"}"/>' for i in range(4) for j in range(3))
    else:  # chart
        o+=''.join(f'<rect x="{x-w*.28+i*w*.15:.0f}" y="{y+h*.3-hh*h:.0f}" width="{w*.1:.0f}" height="{hh*h:.0f}" fill="{CMD}"/>' for i,hh in enumerate((.2,.35,.3,.5)))
    return o
def gearic(x,y,r): return gear(x,y,r,D)
def link(x1,y1,x2,y2,c=D,w=4):
    return f'<path d="M{x1} {y1} L{x2} {y2}" {st(w,c)}/>'+f'<circle cx="{x2}" cy="{y2}" r="{w*1.6}" fill="{c}"/>'

# ---------- header ----------
o=f'<path d="M430 470 H1170" {st(6,D)}/><path d="M1150 455 L1172 470 L1150 485" {st(6,D)}/>'
cols=[(500,0,CMD),(640,1,VIEW),(780,0,CMD),(920,None,CMD),(1060,2,VIEW)]
for i,(x,k,c) in enumerate(cols):
    if k is None: o+=gearic(x,330,42)
    else: o+=scr(x,330,120,100,k)
    o+=link(x,385,x,520,D,3) if c==CMD else link(x,520,x,385,D,3)
    o+=n(x,555,c,100,64)
for x in (570,710,850,990):
    o+=n(x,690,EVT,100,64)
o+=link(500,590,560,655,D,3)+link(580,655,630,590,D,3)+link(780,590,840,655,D,3)+link(860,655,1050,590,D,3)+link(920,590,980,655,D,3)
header('event-modeling-illustration',o)

# ---------- building blocks ----------
o=scr(600,150,220,160,0,7)
o+=n(600,360,CMD,200,110)+n(600,520,EVT,200,110)+n(600,680,VIEW,200,110)
o+=arrow(600,235,600,295,D,7)+arrow(600,420,600,455,D,7)+arrow(600,580,600,615,D,7)
o+=f'<path d="M495 680 C330 680 330 150 470 150" {st(7,D)}/><path d="M445 130 L475 150 L445 170" {st(7,D)}/>'
o+=gearic(870,150,58)+f'<path d="M870 215 C870 300 760 330 705 350" {st(7,D)}/><path d="M720 325 L700 352 L733 360" {st(7,D)}/>'
panel('event-modeling-blocks',o)

# ---------- four patterns ----------
o=''
for i in range(4):
    x0=40+(i%2)*580; y0=30+(i//2)*380
    o+=card(x0,y0,540,350)
o+=scr(170,140,140,100)+n(310,210,CMD,110,70)+n(450,300,EVT,110,70)+link(170,190,270,205,D,4)+link(310,245,410,295,D,4)
o+=n(700,300,EVT,100,64)+n(830,300,EVT,100,64)+n(970,210,VIEW,110,70)+scr(1100,140,130,100,1)+link(740,268,925,225,D,4)+link(860,268,935,240,D,4)+link(1010,180,1060,170,D,4)
o+=''.join(n(120+k*100,660,EXT,80,54) for k in range(4))+n(320,540,VIEW,110,70)+n(470,470,EVT,110,70)
o+=''.join(link(120+k*100,632,300,577,D,3) for k in range(4))+link(370,520,425,480,D,4)
o+=n(700,660,EVT,100,64)+n(820,540,VIEW,110,70)+gearic(950,470,44)+n(1060,560,CMD,110,70)+n(1150,670,EVT,70,64)
o+=link(730,628,790,577,D,4)+link(860,510,915,480,D,4)+link(990,495,1040,525,D,4)+link(1090,597,1140,637,D,4)
panel('event-modeling-patterns',o)

# ---------- Conway's law: swimlanes ----------
o=f'<path d="M60 120 H1140" {st(6,D)}/><path d="M1120 105 L1142 120 L1120 135" {st(6,D)}/>'
lanes=[(260,B),(440,G),(620,R)]
for y,c in lanes:
    o+=f'<rect x="60" y="{y-80}" width="1080" height="160" rx="16" fill="{c}" opacity=".08"/>'+f'<path d="M60 {y+80} H1140" stroke="{GR}" stroke-width="4" stroke-dasharray="14 10"/>'
    o+=group(130,y-20,SKIN[(y//100)%len(SKIN)],1.0).replace(SKIN[(y//100)%len(SKIN)],c)
for x,l in ((300,0),(420,1),(540,0),(660,2),(780,1),(900,1),(1030,2)):
    o+=n(x,lanes[l][0],EVT,100,70)
panel('event-modeling-lanes',o)

# ---------- Given / When / Then ----------
o=''
rows=[(170,[EVT,EVT]),(400,[CMD]),(630,[EVT])]
for k,(y,cs) in enumerate(rows):
    o+=f'<circle cx="380" cy="{y}" r="60" fill="{[B,R,G][k]}"/>'
    o+=[f'<circle cx="380" cy="{y}" r="22" fill="#fff"/>', arrow(350,y,412,y,"#fff",10), check(380,y,1.6,"#fff",11)][k]
    for j,c in enumerate(cs): o+=n(600+j*220,y,c,180,110)
    if k<2: o+=f'<path d="M380 {y+75} V{y+155}" stroke="{GR}" stroke-width="6" stroke-dasharray="12 10"/>'
o+=bad(990,400,0) if False else ''
panel('event-modeling-gwt',o)

# ---------- stages ----------
import random
random.seed(4)
stage('event-modeling-brainstorm', ''.join(n(90+random.random()*220,60+random.random()*140,EVT,56,40) for _ in range(9)))
stage('event-modeling-plot', f'<path d="M50 180 H350" {st(5,D)}/><path d="M335 170 L352 180 L335 190" {st(5,D)}/>'+''.join(n(85+k*76,130,EVT,58,42) for k in range(4)))
stage('event-modeling-storyboard', f'<path d="M50 150 H350" {st(4,D)}/>'+''.join(scr(95+k*105,90,80,62,k%3,4)+n(95+k*105,195,EVT,58,40) for k in range(3)))
stage('event-modeling-inputs', scr(110,90,100,76,0,4)+n(200,170,CMD,78,52)+n(300,190,EVT,78,52)+link(110,130,170,160,D,3)+link(240,170,265,180,D,3))
stage('event-modeling-outputs', n(90,190,EVT,70,48)+n(170,190,EVT,70,48)+n(250,130,VIEW,78,52)+scr(320,70,90,70,1,4)+link(110,165,225,140,D,3)+link(185,165,235,150,D,3)+link(285,110,295,95,D,3))
stage('event-modeling-conway', ''.join(f'<rect x="40" y="{40+j*62}" width="320" height="56" rx="8" fill="{c}" opacity=".12"/>' for j,c in enumerate((B,G,R)))+''.join(n(90+k*55,68+[0,1,0,2,1][k]*62,EVT,46,36) for k in range(5)))
stage('event-modeling-scenarios', ''.join(f'<circle cx="110" cy="{65+k*65}" r="20" fill="{[B,R,G][k]}"/>' for k in range(3))+n(190,65,EVT,60,40)+n(260,65,EVT,60,40)+n(190,130,CMD,60,40)+n(190,195,EVT,60,40))
print('ok')
