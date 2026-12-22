import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
RC={'R':G,'A':R,'C':BL,'I':Y}
def ic(role,x,y,s=1):
    if role=='R': return gear(x,y,int(26*s),"#fff",9,RC['R'])
    if role=='A': return seal(x,y,int(26*s)) if False else f'<path d="M{x-6*s:.0f} {y-26*s:.0f} V{y+28*s:.0f}" {st(6*s,"#fff")}/><path d="M{x-6*s:.0f} {y-26*s:.0f} H{x+24*s:.0f} L{x+16*s:.0f} {y-14*s:.0f} L{x+24*s:.0f} {y-2*s:.0f} H{x-6*s:.0f}Z" fill="#fff"/>'
    if role=='C': return f'<path d="M{x-24*s:.0f} {y-20*s:.0f} H{x+24*s:.0f} V{y+10*s:.0f} H{x-4*s:.0f} L{x-16*s:.0f} {y+22*s:.0f} V{y+10*s:.0f} H{x-24*s:.0f}Z" fill="#fff"/>'
    if role=='I': return f'<path d="M{x-20*s:.0f} {y+12*s:.0f} Q{x-18*s:.0f} {y-24*s:.0f} {x} {y-24*s:.0f} Q{x+18*s:.0f} {y-24*s:.0f} {x+20*s:.0f} {y+12*s:.0f} L{x+26*s:.0f} {y+18*s:.0f} H{x-26*s:.0f}Z" fill="#fff"/><circle cx="{x}" cy="{y+24*s:.0f}" r="{6*s:.0f}" fill="#fff"/>'
def role(x,y,r,s=1):
    return f'<circle cx="{x}" cy="{y}" r="{48*s:.0f}" fill="{RC[r]}" filter="url(#sh)"/>'+ic(r,x,y,s)
# header: four people, each with a role badge
o=''
for k,r in enumerate('RACI'):
    x=500+k*200
    o+=person(x,420,2.0,SKIN[k])+role(x,630,r,1.35)
header('stakeholder-raci-map-illustration',safe(o,1.0,800,520))
# stages: one per role
for r,n in zip('RACI',('responsible','accountable','consulted','informed')):
    stage('stakeholder-raci-map-'+n,person(150,80,1.3,SKIN[1])+role(270,130,r,1.3))
# panel 1: matrix
o=''
X0,Y0,CW,CH=330,150,170,96
grid=["RAIC","CRAI","IARC","ACRI","RIAC"]
for j in range(4): o+=person(X0+CW*j+CW/2,Y0-80,.8,SKIN[j])
for i,row in enumerate(grid):
    y=Y0+i*CH
    o+=f'<rect x="90" y="{y+14}" width="200" height="{CH-28}" rx="10" fill="#fff" filter="url(#sh)"/><rect x="110" y="{y+CH/2-6:.0f}" width="{[140,110,150,120,130][i]}" height="12" rx="6" fill="#c7d3df"/>'
    for j,r in enumerate(row):
        cx=X0+CW*j+CW/2; cy=y+CH/2
        o+=f'<rect x="{X0+CW*j+8}" y="{y+8}" width="{CW-16}" height="{CH-16}" rx="10" fill="#eef2f6"/>'+role(cx,cy,r,.72)
panel('stakeholder-raci-map-matrix',o)
# panel 2: circle map
cx,cy=600,400
o=''
for k,r in enumerate('ICAR'):
    rad=360-k*80
    o+=f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{["#fdf0c8","#dcecf7","#f6d6d0","#dff0cc"][k]}" stroke="#fff" stroke-width="6"/>'
o+=role(cx,cy,'R',.9)
pos={'A':[(cx+150,cy-90)],'C':[(cx-230,cy+60),(cx+120,cy+220)],'I':[(cx-180,cy-260),(cx+300,cy+120),(cx-120,cy+290)]}
pos['R']=[(cx-70,cy+60),(cx+60,cy+50)]
for r,ps in pos.items():
    for (x,y) in ps: o+=person(x,y-24,.75,RC[r]) if r!='R' else person(x,y-10,.6,RC[r])
panel('stakeholder-raci-map-circles',o)
print('ok')
