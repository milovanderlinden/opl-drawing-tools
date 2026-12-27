# How might we: the header, a question on a large sticky note, with dotted lines to smaller questions and to ideas (light
# bulbs); the flow panel, insight to questions to ideas; the stages Challenge (bullseye), Point of view (eye-solid),
# Questions and Ideas. Our sticky notes with question marks; icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math, random
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
bulb=lightbulb
_qr=random.Random(7)
def qnote(x,y,s=1,c=Y,qc=B,rot=0,lines=None):
    """A How might we question: our sticky note (lib.sticky) 120*s square with writing (2, 3 or 4 lines, random)
    and a help-circle in its top right corner, on a small white disc."""
    w=round(120*s,1); cx,cy=x+w*.38,y-w*.38
    return (sticky(x,y,c,rot,lines or _qr.choice((2,3,4)),w,w)+f'<g transform="rotate({rot} {x} {y})"><circle cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(w*.15)}" fill="#fff"/>'
            +icon('help-circle-solid',cx,cy,round(w*.36,1),qc)+'</g>')
def target(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r*.9:.0f}" fill="#fff"/>'+icon('bullseye',x,y,round(r*2.4,1),P)   # the challenge
# header: central question note radiating to ideas
# The header on our board: the question in the middle, with dotted lines to ideas (bulbs) and to more questions,
# our sticky notes with writing, randomized.
rnd=random.Random(6)
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
pts=[(800+380*math.cos(math.radians(a)),500+205*math.sin(math.radians(a))) for a in (-150,-90,-30,30,150,90)]
# The lines to the bulbs stop 42 short, at the bulb's edge: the bulb is open, so its glass doesn't hide them.
for k,(x,y) in enumerate(pts):
    t=1-(42/math.hypot(x-800,y-500) if k%2==0 else 0)
    o+=f'<path d="M800 500 L{800+(x-800)*t:.0f} {500+(y-500)*t:.0f}" {st(8,GR)} stroke-dasharray="4 16"/>'
# The question: qnote, our sticky note with writing and a help-circle in its top right corner.
o+=qnote(800,500,1.5,Y,B,-4,4)
cols=[LG,PK,BL]; rnd.shuffle(cols)
for k,(x,y) in enumerate(pts):
    if k%2==0: o+=bulb(x,y-12,.95)
    else: o+=sticky(x+rnd.uniform(-12,12),y+rnd.uniform(-8,8),cols[k//2],rnd.uniform(-7,7),rnd.choice((2,3,4)),110,96)
header('hmw-illustration',o)
# flow panel: insight -> HMW questions -> ideas
o=card(40,180,300,440)+mag(190,360,70,B)+''.join(f'<rect x="{90+0}" y="{480+k*30}" width="{[200,160,180][k]}" height="14" rx="7" fill="{GR}"/>' for k in range(3))
o+=arrow(360,400,432,400,R,ARROW_PN)
for k,(y,c,r) in enumerate(((230,Y,-3),(400,LG,2),(570,PK,-2))): o+=qnote(560,y,1.1,c,B,r)
o+=arrow(690,400,762,400,R,ARROW_PN)
for k,(x,y) in enumerate(((870,220),(1050,260),(900,420),(1080,450),(880,600),(1060,620))): o+=bulb(x,y,1.0)
panel('hmw-flow',o)
# stages
stage('hmw-challenge', target(200,130,80))
stage('hmw-point-of-view', person(160,70,1.1,SKIN[1])+icon('eye-solid',265,110,90,B))
stage('hmw-questions', qnote(100,135,.65,Y,B,-4)+qnote(200,135,.65,LG,B,3)+qnote(300,135,.65,PK,B,-2))
stage('hmw-ideas', bulb(100,125,.85)+bulb(200,125,.85)+bulb(300,125,.85))
