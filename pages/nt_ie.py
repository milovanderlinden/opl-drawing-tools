import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math, random
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
def face(x,y,r,mood,c):
    o=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{c}"/><circle cx="{x-r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.11:.0f}" fill="#fff"/><circle cx="{x+r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.11:.0f}" fill="#fff"/>'
    if mood>0: o+=f'<path d="M{x-r*.42:.0f} {y+r*.18:.0f} Q{x} {y+r*.6:.0f} {x+r*.42:.0f} {y+r*.18:.0f}" {st(r*.13,"#fff")}/>'
    elif mood<0: o+=f'<path d="M{x-r*.4:.0f} {y+r*.5:.0f} Q{x} {y+r*.15:.0f} {x+r*.4:.0f} {y+r*.5:.0f}" {st(r*.13,"#fff")}/>'
    else: o+=f'<path d="M{x-r*.38:.0f} {y+r*.35:.0f} H{x+r*.38:.0f}" {st(r*.13,"#fff")}/>'
    return o
def matrix(x,y,w,h,s=1,faces=True,hi=True):
    hw,hh=w/2,h/2
    o=f'<rect x="{x}" y="{y}" width="{hw:.0f}" height="{hh:.0f}" fill="#dcefc6"/>'      # high impact low effort
    o+=f'<rect x="{x+hw:.0f}" y="{y}" width="{hw:.0f}" height="{hh:.0f}" fill="#fff1c9"/>' # research
    o+=f'<rect x="{x}" y="{y+hh:.0f}" width="{hw:.0f}" height="{hh:.0f}" fill="#d6e8f7"/>' # follow up
    o+=f'<rect x="{x+hw:.0f}" y="{y+hh:.0f}" width="{hw:.0f}" height="{hh:.0f}" fill="#f6d5c8"/>' # no way
    if hi: o+=f'<rect x="{x+6}" y="{y+6}" width="{hw-12:.0f}" height="{hh-12:.0f}" fill="none" stroke="{G}" stroke-width="{8*s:.0f}" rx="8"/>'
    o+=f'<path d="M{x} {y+h+4:.0f} V{y-30*s:.0f}" {st(12*s,D)}/><path d="M{x-18*s:.0f} {y-20*s:.0f} L{x} {y-52*s:.0f} L{x+18*s:.0f} {y-20*s:.0f}Z" fill="{D}"/>'
    o+=f'<path d="M{x-4} {y+h:.0f} H{x+w+30*s:.0f}" {st(12*s,D)}/><path d="M{x+w+20*s:.0f} {y+h-18*s:.0f} L{x+w+52*s:.0f} {y+h:.0f} L{x+w+20*s:.0f} {y+h+18*s:.0f}Z" fill="{D}"/>'
    if faces:
        o+=face(x+hw*.5,y+hh*.5,48*s,1,G)+face(x+hw*1.5,y+hh*.5,40*s,0,"#d9a400")+face(x+hw*.5,y+hh*1.5,40*s,0,"#5b7fa6")+face(x+hw*1.5,y+hh*1.5,40*s,-1,P)
    return o
header('impact-effort-prioritization-matrix-illustration',matrix(500,230,620,500,1.0))
# idea flow panel: sources -> matrix -> backlog
rnd=random.Random(7)
o=''
for k,(c) in enumerate((Y,PK,LG,BL,Y,PK)): o+=f'<g filter="url(#sh)"><rect x="{60+(k%2)*90}" y="{200+(k//2)*90}" width="64" height="56" rx="5" fill="{c}"/></g>'
o+=arrow(260,350,330,350,OR2,10)
o+=matrix(370,160,400,380,.65,faces=False,hi=True)
for x,y,c in ((420,200,Y),(480,260,PK),(430,300,LG),(640,210,BL),(700,280,Y),(420,420,PK),(660,440,LG),(720,480,Y)): o+=f'<rect x="{x}" y="{y}" width="44" height="40" rx="4" fill="{c}"/>'
o+=arrow(830,350,900,350,OR2,10)
o+=card(930,130,220,480)+''.join(f'<rect x="{955}" y="{160+k*70}" width="170" height="50" rx="8" fill="{[LG,LG,Y,BL,GR,GR][k]}"/>' for k in range(6))
panel('impact-effort-prioritization-matrix-flow',o)
print('ok')
