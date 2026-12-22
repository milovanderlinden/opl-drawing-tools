import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
def bulb(x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{36*s:.0f}" fill="{Y}" stroke="#d9a400" stroke-width="{5*s:.1f}"/><rect x="{x-16*s:.0f}" y="{y+34*s:.0f}" width="{32*s:.0f}" height="{24*s:.0f}" rx="{5*s:.0f}" fill="#9aa7b5"/><path d="M{x-10*s:.0f} {y+8*s:.0f} L{x} {y-10*s:.0f} L{x+10*s:.0f} {y+8*s:.0f}" {st(4*s,"#d9a400")}/>'
def qnote(x,y,s=1,c=Y,qc=B,rot=0): return f'<g transform="rotate({rot} {x} {y})"><g filter="url(#sh)"><rect x="{x-60*s:.0f}" y="{y-60*s:.0f}" width="{120*s:.0f}" height="{120*s:.0f}" rx="{6*s:.0f}" fill="{c}"/></g>'+qmark(x,y-4*s,1.0*s,qc)+'</g>'
def target(x,y,r): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r*f:.0f}" fill="{c}"/>' for f,c in ((1,P),(.7,"#fff"),(.42,P),(.16,"#fff")))
# header: central question note radiating to ideas
o=''
pts=[(800+300*math.cos(math.radians(a)),500+230*math.sin(math.radians(a))) for a in (-150,-90,-30,30,150,90)]
for x,y in pts: o+=f'<path d="M800 500 L{x:.0f} {y:.0f}" {st(8,GR)} stroke-dasharray="4 16"/>'
o+=qnote(800,500,1.5,Y,B,-4)
for k,(x,y) in enumerate(pts):
    o+=bulb(x,y-12,.95) if k%2==0 else qnote(x,y,.65,[LG,PK,BL][k%3],B,[3,-3][k%2])
header('hmw-illustration',safe(o,1.22,800,500))
# flow panel: insight -> HMW questions -> ideas
o=card(40,180,300,440)+mag(190,360,70,B)+''.join(f'<rect x="{90+0}" y="{480+k*30}" width="{[200,160,180][k]}" height="14" rx="7" fill="{GR}"/>' for k in range(3))
o+=arrow(360,400,430,400,OR2,10)
for k,(y,c,r) in enumerate(((230,Y,-3),(400,LG,2),(570,PK,-2))): o+=qnote(560,y,1.1,c,B,r)
o+=arrow(690,400,760,400,OR2,10)
for k,(x,y) in enumerate(((870,220),(1050,260),(900,420),(1080,450),(880,600),(1060,620))): o+=bulb(x,y,1.0)
panel('hmw-flow',o)
# stages
stage('hmw-challenge', target(200,130,80))
stage('hmw-point-of-view', person(160,70,1.1,SKIN[1])+f'<path d="M220 110 Q260 90 300 110 Q260 130 220 110Z" fill="#fff" stroke="{B}" stroke-width="5"/><circle cx="260" cy="110" r="10" fill="{B}"/>')
stage('hmw-questions', qnote(120,130,.7,Y,B,-4)+qnote(205,130,.7,LG,B,3)+qnote(290,130,.7,PK,B,-2))
stage('hmw-ideas', bulb(130,120,1.0)+bulb(210,120,1.0)+bulb(290,120,1.0))
print('ok')
