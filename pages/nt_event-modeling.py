# Event Modeling: the header, four panels and seven stages, with our stickies (commands blue, events orange, views
# green, external grey; with writing, slightly turned, never stretched), screens as white cards with a shadow and a
# wireframe, automation as the MDI cog, our arrows for the flow, and discs with a shadow. The header, on our board:
# screens and a cog along the top, a timeline, commands and views under it and the events at the bottom, joined by
# lines. The panels: the building blocks, four patterns, swimlanes (Conway's law) and given, when, then. Icons from
# Material Design Icons. Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math,random
CMD="#36a9e1"; EVT="#f59a3c"; VIEW="#a8d672"; EXT="#c7d3df"; GR="#c7d3df"; SOFT="#8aa0b8"
rnd=random.Random(7)
def n(x,y,c,w=90,lines=None):
    """One of our stickies in colour c, w wide (100:84), slightly turned, with writing."""
    return sticky(x,y,c,rnd.uniform(-4,4),rnd.choice((2,3,4)) if lines is None else lines,w,w*.84)
def scr(x,y,w=130,h=100,kind=0):
    """A screen: a white card with a shadow, a dark blue top bar and a wireframe (0: a form, 1: a calendar, 2: a chart)."""
    o=card(x-w/2,y-h/2,w,h,"#fff",8)+f'<rect x="{_n(x-w/2)}" y="{_n(y-h/2)}" width="{_n(w)}" height="{_n(h*.14)}" rx="8" fill="{B}"/><rect x="{_n(x-w/2)}" y="{_n(y-h/2+h*.07)}" width="{_n(w)}" height="{_n(h*.07)}" fill="{B}"/>'
    if kind==0:
        o+=''.join(f'<rect x="{_n(x-w*.32)}" y="{_n(y-h*.18+k*h*.2)}" width="{_n(w*[.6,.45][k])}" height="{_n(h*.1)}" rx="{_n(h*.05)}" fill="{GR}"/>' for k in range(2))
        o+=f'<rect x="{_n(x+w*.08)}" y="{_n(y+h*.22)}" width="{_n(w*.24)}" height="{_n(h*.13)}" rx="{_n(h*.06)}" fill="{CMD}"/>'
    elif kind==1:
        o+=''.join(f'<rect x="{_n(x-w*.3+i*w*.15)}" y="{_n(y-h*.2+j*h*.17)}" width="{_n(w*.11)}" height="{_n(h*.12)}" rx="2" fill="{VIEW if (i+j)%3==0 else "#e3e9ef"}"/>' for i in range(4) for j in range(3))
    else:
        o+=''.join(f'<rect x="{_n(x-w*.28+i*w*.15)}" y="{_n(y+h*.34-hh*h)}" width="{_n(w*.1)}" height="{_n(hh*h)}" rx="2" fill="{CMD}"/>' for i,hh in enumerate((.2,.35,.3,.5)))
    return o
def cog(x,y,w): return icon('cog',x,y,w,B)
def link(x1,y1,x2,y2,w=4):
    """The flow from x1 y1 to x2 y2: our arrow, with the head marker."""
    return arrow(x1,y1,x2,y2,R,w*1.5)
def disc(x,y,r,c="#fff"): return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{c}"/></g>'

# ---------- header, on our board ----------
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=arrow(380,470,1220,470,SOFT,6)
cols=[(460,0,CMD),(620,1,VIEW),(780,0,CMD),(940,None,CMD),(1100,2,VIEW)]
for x,k,c in cols: o+=cog(x,325,90) if k is None else scr(x,325,120,100,k)
for x,k,c in cols: o+=n(x,555,c,96)
for x,k,c in cols: o+=link(x,385,x,505,3) if c==CMD else link(x,505,x,385,3)   # on top of the notes, so the heads show
for x in (540,700,860,1020): o+=n(x,690,EVT,96)
o+=link(460,595,520,650,3)+link(560,650,610,595,3)+link(780,595,840,650,3)+link(880,650,1080,595,3)+link(940,595,1000,650,3)
header('event-modeling-illustration',o)

# ---------- building blocks ----------
o=scr(600,135,220,150,0)
o+=n(600,345,CMD,130)+n(600,520,EVT,130)+n(600,695,VIEW,130)
o+=arrow(600,225,600,272,R,ARROW_PN)+arrow(600,410,600,447,R,ARROW_PN)+arrow(600,585,600,622,R,ARROW_PN)
o+=curve('M525 695 C330 695 330 135 475 135',R,ARROW_PN)
o+=cog(880,135,120)+curve('M880 205 C880 290 760 330 680 340',R,ARROW_PN)
panel('event-modeling-blocks',o)

# ---------- four patterns ----------
o=''
for i in range(4): o+=card(40+(i%2)*580,30+(i//2)*380,540,350)
o+=scr(170,140,140,100)+n(310,215,CMD,100)+n(450,300,EVT,100)+link(170,190,265,205)+link(330,255,410,290)
o+=n(700,300,EVT,90)+n(830,300,EVT,90)+n(970,210,VIEW,100)+scr(1100,140,130,100,1)+link(740,262,925,225)+link(860,262,935,240)+link(1015,180,1050,170)
o+=''.join(n(120+k*100,660,EXT,80) for k in range(4))+n(320,540,VIEW,100)+n(470,470,EVT,100)
o+=''.join(link(120+k*100,628,300,580,3) for k in range(4))+link(370,515,425,485)
o+=n(700,660,EVT,90)+n(820,545,VIEW,100)+cog(950,470,80)+n(1050,555,CMD,90)+n(1100,675,EVT,70)
o+=link(730,622,790,585)+link(865,515,915,485)+link(985,495,1010,520)+link(1070,595,1090,645)
panel('event-modeling-patterns',o)

# ---------- Conway's law: swimlanes ----------
o=arrow(60,120,1140,120,SOFT,6)
lanes=[(260,B),(440,G),(620,R)]
for y,c in lanes:
    o+=f'<rect x="60" y="{y-80}" width="1080" height="160" rx="16" fill="{c}" opacity=".08"/>'+f'<path d="M60 {y+80} H1140" stroke="{GR}" stroke-width="4" stroke-dasharray="14 10"/>'
    o+=icon('account-group',130,y,110,c)
for x,l in ((300,0),(420,1),(540,0),(660,2),(780,1),(900,1),(1030,2)): o+=n(x,lanes[l][0],EVT,100)
panel('event-modeling-lanes',o)

# ---------- Given / When / Then ----------
o=''
rows=[(170,[EVT,EVT]),(400,[CMD]),(630,[EVT])]
for k,(y,cs) in enumerate(rows):
    if k<2: o+=f'<path d="M380 {y+75} V{y+155}" stroke="{GR}" stroke-width="6" stroke-dasharray="12 10" stroke-linecap="round"/>'
    o+=disc(380,y,60,[B,R,G][k])+[f'<circle cx="380" cy="{y}" r="22" fill="#fff"/>',icon('arrow-right-bold',380,y,80,'#fff'),icon('check',380,y,74,'#fff')][k]
    for j,c in enumerate(cs): o+=n(600+j*220,y,c,160)
panel('event-modeling-gwt',o)

# ---------- stages ----------
stage('event-modeling-brainstorm',''.join(n(x,y,EVT,62) for x,y in ((110,70),(190,95),(275,65),(140,160),(225,185),(305,150),(95,215))))
stage('event-modeling-plot',arrow(50,195,350,195,SOFT,5)+''.join(n(85+k*76,120,EVT,64) for k in range(4)))
stage('event-modeling-storyboard',f'<path d="M50 150 H350" {st(4,SOFT)}/>'+''.join(scr(95+k*105,85,84,64,k%3)+n(95+k*105,200,EVT,62) for k in range(3)))
stage('event-modeling-inputs',scr(110,85,110,84,0)+n(205,165,CMD,80)+n(305,190,EVT,80)+link(130,128,162,146,3)+link(247,172,262,178,3))
stage('event-modeling-outputs',n(85,195,EVT,70)+n(165,195,EVT,70)+n(250,130,VIEW,80)+scr(325,65,90,70,1)+link(95,156,205,136,3)+link(185,165,207,160,3)+link(285,105,295,95,3))
stage('event-modeling-conway',''.join(f'<rect x="40" y="{40+j*62}" width="320" height="56" rx="8" fill="{c}" opacity=".12"/>' for j,c in enumerate((B,G,R)))+''.join(n(90+k*55,68+[0,1,0,2,1][k]*62,EVT,46,2) for k in range(5)))
stage('event-modeling-scenarios',''.join(disc(110,65+k*65,22,[B,R,G][k]) for k in range(3))+n(190,65,EVT,62,2)+n(265,65,EVT,62,2)+n(190,130,CMD,62,2)+n(190,195,EVT,62,2))
