import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"; PU="#6d5fc7"
def repo(x,y,s=1,c=OR2):
    r=60*s
    o=f'<g filter="url(#sh)"><rect x="{x-r:.0f}" y="{y-r:.0f}" width="{2*r:.0f}" height="{2*r:.0f}" rx="{16*s:.0f}" fill="{c}" transform="rotate(45 {x} {y})"/></g>'
    o+=f'<path d="M{x-14*s:.0f} {y-34*s:.0f} V{y+34*s:.0f} M{x-14*s:.0f} {y-14*s:.0f} Q{x+18*s:.0f} {y-14*s:.0f} {x+18*s:.0f} {y+12*s:.0f}" {st(9*s,"#fff")}/>'
    return o+''.join(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="{10*s:.0f}" fill="#fff"/>' for a,b in ((x-14*s,y-34*s),(x-14*s,y+34*s),(x+18*s,y+16*s)))
# header: teams around a shared repo, contributions flowing in and reuse flowing out
o=''
pos=[(800+300*math.cos(math.radians(a)),520+250*math.sin(math.radians(a))) for a in (-90,30,150)]
cols=[B,G,"#5b7fa6"]
for (x,y),c in zip(pos,cols):
    dx,dy=800-x,520-y; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; px,py=-uy*22,ux*22
    o+=arrow(x+ux*120+px,y+uy*115+py,800-ux*100+px,520-uy*100+py,OR2,8)
    o+=arrow(800-ux*100-px,520-uy*100-py,x+ux*120-px,y+uy*120-py,G,8)
for (x,y),c in zip(pos,cols):
    o+=f'<g filter="url(#sh)"><rect x="{x-100:.0f}" y="{y-80:.0f}" width="200" height="160" rx="18" fill="#fff"/></g><rect x="{x-100:.0f}" y="{y-80:.0f}" width="200" height="160" rx="18" fill="none" stroke="{c}" stroke-width="8"/>'+group(x,y-34,c,1.25)
o+=repo(800,520,1.2)
header('innersource-illustration',o)
# community circles panel
o=f'<circle cx="600" cy="400" r="340" fill="{PU}" opacity=".18"/><circle cx="600" cy="400" r="340" fill="none" stroke="{PU}" stroke-width="6" stroke-dasharray="18 12"/>'
o+=f'<circle cx="600" cy="400" r="230" fill="{B}" opacity=".18"/><circle cx="600" cy="400" r="230" fill="none" stroke="{B}" stroke-width="6" stroke-dasharray="18 12"/>'
o+=f'<circle cx="600" cy="400" r="115" fill="{BL}"/><circle cx="600" cy="400" r="115" fill="none" stroke="{B}" stroke-width="8"/>'
o+=person(560,370,.9,B)+person(640,370,.9,B)
for k in range(5):
    a=math.radians(-90+k*72+20); o+=person(600+172*math.cos(a),400+172*math.sin(a)-30,.75,"#5b7fa6")
for k in range(8):
    a=math.radians(-90+k*45+10); o+=person(600+288*math.cos(a),400+288*math.sin(a)-28,.7,"#8aa0b8")
panel('innersource-community',o)
# stages
stage('innersource-experiment', flask(200,130,1.1,G))
stage('innersource-standards', doc(120,60,1.1)+seal(250,170,30))
stage('innersource-async', speech(150,110,1.0,"#fff",B)+speech(260,150,1.0,"#fff",G))
stage('innersource-access', repo(150,130,.8)+f'<path d="M260 120 V95 Q260 70 285 70 Q310 70 310 95" {st(9,B)}/><rect x="240" y="120" width="90" height="70" rx="10" fill="{B}"/><circle cx="285" cy="152" r="9" fill="#fff"/>')
stage('innersource-documentation', f'<g filter="url(#sh)"><rect x="110" y="50" width="180" height="160" rx="10" fill="#fff"/></g><path d="M200 60 V200" {st(4,GR)}/>'+''.join(f'<rect x="{125+j*90}" y="{80+k*28}" width="{[60,46,56,40][k]}" height="10" rx="5" fill="{GR}"/>' for j in range(2) for k in range(4)))
stage('innersource-tests', gear(160,130,50,B)+ok(280,130,40))
print('ok')
