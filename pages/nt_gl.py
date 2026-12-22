import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"
def cal(x,y,s=1,c=B):
    o=f'<g filter="url(#sh)"><rect x="{x-60*s:.0f}" y="{y-50*s:.0f}" width="{120*s:.0f}" height="{110*s:.0f}" rx="{10*s:.0f}" fill="#fff"/></g><rect x="{x-60*s:.0f}" y="{y-50*s:.0f}" width="{120*s:.0f}" height="{28*s:.0f}" rx="{10*s:.0f}" fill="{c}"/>'
    for r in range(3):
        for k in range(4): o+=f'<rect x="{x-48*s+k*25*s:.0f}" y="{y-12*s+r*22*s:.0f}" width="{17*s:.0f}" height="{14*s:.0f}" rx="3" fill="{G if (r,k)==(1,2) else GR}"/>'
    return o
# header: team of teams around a shared flag
o=''
pos=[(800+250*math.cos(math.radians(a)),520+235*math.sin(math.radians(a))) for a in (-90,30,150)]
for (x,y),c in zip(pos,(SKIN[0],SKIN[1],SKIN[2])):
    o+=f'<path d="M800 500 L{x:.0f} {y:.0f}" {st(8,GR)}/>'
for (x,y),c in zip(pos,(B,R,G)):
    o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="105" fill="#fff" stroke="{c}" stroke-width="10"/>'+group(x,y-50,c,1.3)
o=o.replace('','')
o+=f'<circle cx="800" cy="520" r="80" fill="{Y}"/>'+flag(785,520,.8,P)
header('group-launch-facilitation-illustration',o)
# workflow panel: planned, unplanned, expedite lanes
o=''
for k,(c,ic) in enumerate(((B,'cal'),(R,'bolt'),(P,'rocket'))):
    y=150+k*200
    o+=f'<rect x="60" y="{y}" width="1080" height="160" rx="18" fill="{c}" opacity=".12"/>'
    o+=f'<circle cx="150" cy="{y+80}" r="58" fill="{c}"/>'
    if ic=='cal': o+=cal(150,y+76,.62,"#fff").replace('fill="#fff"/></g>','fill="none"/></g>')
    if ic=='bolt': o+=bolt2(150,y+80,.6,"#fff","#fff")
    if ic=='rocket': o+=rocket(150,y+84,.75,"#fff")
    stg=[300,520,740,960]
    for j,x in enumerate(stg):
        o+=f'<path d="M{x+150} {y+30} V{y+130}" {st(4,GR)} stroke-dasharray="8 8"/>' if j<3 else ''
    n={0:[0,1,2,3],1:[1,2],2:[3]}[k]
    for j,sidx in enumerate(n):
        cnt=n[:j].count(sidx)
        o+=f'<g filter="url(#sh)"><rect x="{stg[sidx]+20+cnt*60}" y="{y+45}" width="80" height="70" rx="8" fill="{[Y,PK,LG,BL][k%4] if k<2 else OR}"/></g>'
    o+=arrow(1070,y+80,1120,y+80,c,7)
panel('group-launch-facilitation-workflow',o)
# stages
stage('group-launch-facilitation-prepare', doc(110,70,.95)+doc(160,90,.95)+group(300,90,B,.9))
stage('group-launch-facilitation-context', f'<path d="M200 130 L110 80 M200 130 L300 80 M200 130 L110 190 M200 130 L300 190" {st(5,GR)}/>'+building(200,130,.9,B)+person(110,45,.55,SKIN[0])+person(300,45,.55,SKIN[1])+person(110,150,.55,SKIN[2])+person(300,150,.55,SKIN[0]))
stage('group-launch-facilitation-work', ''.join(f'<rect x="{90+k*80}" y="{80+(k%2)*40}" width="60" height="60" rx="8" fill="{c}"/>' for k,c in enumerate((Y,PK,LG,BL)))+arrow(80,200,330,200,B,7))
stage('group-launch-facilitation-agreements', doc(120,60,1.1)+seal(220,170,30)+group(310,90,G,.8))
stage('group-launch-facilitation-meetings', cal(200,130,1.2))
stage('group-launch-facilitation-follow-up', acc(200,130,1.0) if True else '')
print('ok')
