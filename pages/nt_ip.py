import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math, random
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
def stack(x,y,n,w=160,h=40,cols=(BL,LG,Y,PK)):
    return ''.join(f'<g filter="url(#sh)"><rect x="{x}" y="{y+k*(h+12)}" width="{w}" height="{h}" rx="8" fill="{cols[k%len(cols)]}"/></g>' for k in range(n))
def cal(x,y,s=1,c=B,holes=()):
    o=f'<g filter="url(#sh)"><rect x="{x-60*s:.0f}" y="{y-50*s:.0f}" width="{120*s:.0f}" height="{110*s:.0f}" rx="{10*s:.0f}" fill="#fff"/></g><rect x="{x-60*s:.0f}" y="{y-50*s:.0f}" width="{120*s:.0f}" height="{28*s:.0f}" rx="{10*s:.0f}" fill="{c}"/>'
    for r in range(3):
        for k in range(4): o+=f'<rect x="{x-48*s+k*25*s:.0f}" y="{y-12*s+r*22*s:.0f}" width="{17*s:.0f}" height="{14*s:.0f}" rx="3" fill="{P if (r,k) in holes else GR}"/>'
    return o
# header: planning board: goal flag | stories with tasks | sprint loop
o=f'<g filter="url(#sh)"><rect x="430" y="250" width="740" height="500" rx="18" fill="#fff"/></g>'
o+=f'<rect x="450" y="270" width="170" height="460" rx="12" fill="{LG}" opacity=".35"/>'+flag(520,440,1.0,G)
for r in range(4):
    y=290+r*112
    o+=f'<rect x="650" y="{y}" width="110" height="88" rx="8" fill="{B}"/>'
    for t in range([4,2,3,1][r]): o+=f'<rect x="{785+t*90}" y="{y+8}" width="70" height="70" rx="6" fill="{[Y,PK,LG,BL][(r+t)%4]}"/>'
header('iteration-planning-illustration',o)
# flow panel: product backlog -> sprint backlog (stories + tasks) -> sprint loop -> increment
o=stack(60,180,7,170,44)
o+=arrow(250,330,320,330,OR2,10)
o+=card(340,150,340,400)+flag(380,230,.5,G)
for r in range(3):
    y=280+r*84; o+=f'<rect x="370" y="{y}" width="90" height="64" rx="6" fill="{[BL,LG,Y][r]}"/>'+''.join(f'<rect x="{480+t*60}" y="{y+8}" width="48" height="48" rx="4" fill="{GR}"/>' for t in range(3-r%2))
o+=arrow(700,330,770,330,OR2,10)
o+=f'<circle cx="890" cy="330" r="90" fill="none" stroke="{G}" stroke-width="26"/><path d="M960 250 L1000 290 L950 300Z" fill="{G}"/>'+cal(890,330,.6)
o+=arrow(990,330,1040,330,OR2,10)+pkg(1050,290,100,B)
o+=''.join(person(x,600,1.0,c) for x,c in ((420,B),(520,SKIN[1]),(620,SKIN[2]),(720,SKIN[0])))
panel('iteration-planning-flow',o)
# inputs panel
o=''
for k,(x,y) in enumerate(((60,80),(630,80),(60,430),(630,430))): o+=card(x,y,510,300)
o+=stack(230,120,4,170,40)
o+=cal(885,230,1.5,B,holes=((0,2),(1,2),(2,0)))
o+=''.join(f'<rect x="{220+k*50}" y="{680-h}" width="36" height="{h}" rx="6" fill="{G}"/>' for k,h in enumerate((90,120,110,150,140)))+f'<path d="M200 680 H480" {st(6,GR)}/>'
o+=speech(840,560,1.3,"#fff",B)+f'<path d="M960 540 A44 44 0 1 1 952 620" {st(9,G)}/><path d="M938 628 L962 634 L956 608Z" fill="{G}"/>'
panel('iteration-planning-inputs',o)
# stages (agenda)
stage('iteration-planning-review', stack(110,60,3,150,34)+mag(290,130,40,B))
stage('iteration-planning-questions', qmark(160,130,1.2,B)+ptimer(280,130,50,.33,OR2))
stage('iteration-planning-pick', person(150,70,1.1,SKIN[1])+f'<g filter="url(#sh)"><rect x="220" y="90" width="110" height="80" rx="8" fill="{LG}"/></g>')
stage('iteration-planning-share', group(170,90,B,1.1)+speech(300,80,.7,"#fff",G))
stage('iteration-planning-gaps', excl(200,130,60,P))
print('ok')
