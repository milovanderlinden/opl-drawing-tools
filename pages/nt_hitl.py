import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
def chip(x,y,s=1,c=B):
    o=''.join(f'<path d="M{x+(-30+k*20)*s:.0f} {y-58*s:.0f} V{y+58*s:.0f} M{x-58*s:.0f} {y+(-30+k*20)*s:.0f} H{x+58*s:.0f}" {st(7*s,"#8aa0b8")}/>' for k in range(4))
    return o+f'<g filter="url(#sh)"><rect x="{x-44*s:.0f}" y="{y-44*s:.0f}" width="{88*s:.0f}" height="{88*s:.0f}" rx="{10*s:.0f}" fill="{c}"/></g><circle cx="{x}" cy="{y}" r="{18*s:.0f}" fill="none" stroke="#fff" stroke-width="{5*s:.1f}"/><circle cx="{x}" cy="{y}" r="{6*s:.0f}" fill="#fff"/>'
def loop(cx,cy,rx,ry,c=G,w=14,gap=None):
    o=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    o+=f'<path d="M{cx+rx-w*1.6:.0f} {cy-6:.0f} L{cx+rx:.0f} {cy+w*1.8:.0f} L{cx+rx+w*1.6:.0f} {cy-6:.0f}Z" fill="{c}"/>'
    o+=f'<path d="M{cx-rx+w*1.6:.0f} {cy+6:.0f} L{cx-rx:.0f} {cy-w*1.8:.0f} L{cx-rx-w*1.6:.0f} {cy+6:.0f}Z" fill="{c}"/>'
    return o
def eye(x,y,s=1,c=B): return f'<path d="M{x-50*s:.0f} {y} Q{x} {y-40*s:.0f} {x+50*s:.0f} {y} Q{x} {y+40*s:.0f} {x-50*s:.0f} {y}Z" fill="#fff" stroke="{c}" stroke-width="{6*s:.1f}"/><circle cx="{x}" cy="{y}" r="{14*s:.0f}" fill="{c}"/>'
# header: loop with AI chip and a person at the gate
o=loop(800,500,300,210,G,16)
o+=chip(560,500,1.1)
o+=f'<circle cx="1040" cy="500" r="100" fill="#fff" stroke="{OR2}" stroke-width="10"/>'+person(1040,440,1.3,SKIN[1])
o+=ok(800,290,40)+bad(800,710,40)
header('human-in-the-loop-illustration',o)
# spectrum panel
o=''
for k in range(3):
    x=60+k*380
    o+=card(x,120,320,560)
    cx=x+160
    o+=loop(cx,440,110,90,G,9)+chip(cx-110,440,.55)
    if k==0: o+=f'<circle cx="{cx+110}" cy="440" r="48" fill="#fff" stroke="{OR2}" stroke-width="7"/>'+person(cx+110,412,.62,SKIN[1])+ok(cx,330,22)
    if k==1: o+=person(cx+120,210,1.0,SKIN[1])+eye(cx+120,320,.7,OR2)+f'<path d="M{cx+120} 345 V352" />'
    if k==2: o+=f'<rect x="{cx-150}" y="320" width="300" height="240" rx="18" fill="none" stroke="{OR2}" stroke-width="7" stroke-dasharray="16 12"/>'+person(cx,170,1.0,SKIN[1])+flag(cx+70,220,.5,OR2)
panel('human-in-the-loop-models',o)
# risk tiers panel
o=''
for k,(c,lvl) in enumerate(((P,3),(Y,2),(G,1))):
    y=130+k*190
    o+=card(60,y,1080,160)
    o+=''.join(f'<rect x="{110+j*50}" y="{y+120-j*30-30}" width="36" height="{30+j*30}" rx="6" fill="{c if j<lvl else GR}"/>' for j in range(3))
    o+=arrow(300,y+80,400,y+80,GR,8)
    if k==0: o+=loop(640,y+80,130,50,G,7)+chip(510,y+80,.45)+f'<circle cx="770" cy="{y+80}" r="34" fill="#fff" stroke="{OR2}" stroke-width="5"/>'+person(770,y+62,.42,SKIN[1])
    if k==1: o+=loop(640,y+80,130,50,G,7)+chip(510,y+80,.45)+person(900,y+40,.7,SKIN[1])+eye(980,y+70,.5,OR2)
    if k==2: o+=loop(640,y+80,130,50,G,7)+chip(510,y+80,.45)+mag(930,y+70,32,B)
panel('human-in-the-loop-risk',o)
# stages
stage('human-in-the-loop-classify', ''.join(f'<rect x="{120+j*60}" y="{190-j*50-40}" width="44" height="{40+j*50}" rx="6" fill="{[G,Y,P][j]}"/>' for j in range(3)))
stage('human-in-the-loop-gates', f'<path d="M60 130 H340" {st(10,GR)}/>'+f'<rect x="180" y="60" width="40" height="140" rx="8" fill="{OR2}"/>'+chip(110,130,.4)+ok(290,130,26))
stage('human-in-the-loop-roles', person(170,70,1.1,SKIN[1])+shield(270,140,.8,G))
stage('human-in-the-loop-precedent', doc(110,60,.9)+doc(140,75,.9)+doc(170,90,.9)+seal(290,140,30))
stage('human-in-the-loop-feedback', chip(130,130,.6)+f'<path d="M190 80 Q260 30 300 100" {st(7,G)}/><path d="M300 160 Q260 230 190 180" {st(7,G)}/><path d="M178 172 L196 196 L206 168Z" fill="{G}"/>'+person(300,100,.7,SKIN[1]))
stage('human-in-the-loop-monitor', f'<rect x="110" y="50" width="180" height="150" rx="12" fill="{B}"/>'+chart(200,125,1.3,"#fff"))
print('ok')
