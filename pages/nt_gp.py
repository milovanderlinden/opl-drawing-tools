import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"
def roadmap(x0,y0,s=1,cards=True):
    o=''; x=x0
    cols=[(B,46,4),( "#5b7fa6",70,3),("#8aa0b8",104,2)]
    import random; rnd=random.Random(3)
    for ci,(c,w,n) in enumerate(cols):
        for k in range(n):
            o+=f'<rect x="{x:.0f}" y="{y0:.0f}" width="{w*s:.0f}" height="{380*s:.0f}" rx="{8*s:.0f}" fill="{c}" opacity="{[.3,.22,.14][ci]}"/>'
            o+=f'<rect x="{x:.0f}" y="{y0:.0f}" width="{w*s:.0f}" height="{20*s:.0f}" rx="{6*s:.0f}" fill="{c}"/>'
            if cards:
                m=[4,3,2][ci]
                for j in range(m):
                    if rnd.random()<[.9,.75,.6][ci]:
                        o+=f'<rect x="{x+5*s:.0f}" y="{y0+(34+j*76)*s:.0f}" width="{(w-10)*s:.0f}" height="{62*s:.0f}" rx="{5*s:.0f}" fill="{[Y,PK,LG,BL][(k+j+ci)%4]}"/>'
            x+=(w+8)*s
        x+=18*s
    return o,x
# header
o,xe=roadmap(445,400,1.0)
w=xe-445
cx=445+w/2
o+=f'<path d="M{445+40} 350 Q{cx} 190 {xe-60} 350" {st(14,G)}/><path d="M{xe-84} 334 L{xe-50} 370 L{xe-42} 322Z" fill="{G}"/>'
o+=f'<path d="M{xe-60} 720 Q{cx} 820 {445+40} 720" {st(12,G)} opacity=".0"/>'
header('group-planning-illustration',o)
print(xe)
# sync panel
o=card(380,250,440,300,"#fff")
for k in range(4):
    o+=f'<rect x="{410+k*100}" y="300" width="80" height="220" rx="8" fill="{B}" opacity=".10"/>'
    o+=''.join(f'<rect x="{416+k*100}" y="{316+j*66}" width="68" height="52" rx="6" fill="{[Y,PK,LG,BL][k]}"/>' for j in range([3,2,3,1][k]))
o+=f'<path d="M500 368 Q560 330 616 434" {st(6,P)} stroke-dasharray="10 8"/>'+excl(560,300,22,P)
teams=[(150,180,B),(150,620,R),(1050,180,G),(1050,620,"#5b7fa6")]
for x,y,c in teams:
    o+=f'<path d="M{x} {y} L{600+(x-600)*.45:.0f} {400+(y-400)*.45:.0f}" {st(8,GR)}/>'
for x,y,c in teams:
    o+=f'<circle cx="{x}" cy="{y}" r="90" fill="#fff" stroke="{c}" stroke-width="8"/>'+group(x,y-42,c,1.05)
panel('group-planning-sync',o)
# stages
stage('group-planning-pre-planning', doc(100,70,1.0)+flag(290,130,.8,G))
stage('group-planning-planning', group(110,90,B,.9)+card(190,60,160,140)+''.join(f'<rect x="{204+k*48}" y="{76+j*40}" width="36" height="30" rx="4" fill="{[Y,PK,LG][k]}"/>' for k in range(3) for j in range(3-k)))
stage('group-planning-synchronisation', ''.join(f'<path d="M200 130 L{x} {y}" {st(6,GR)}/>' for x,y in ((100,70),(300,70),(100,190),(300,190)))+''.join(f'<circle cx="{x}" cy="{y}" r="42" fill="#fff" stroke="{c}" stroke-width="5"/>'+group(x,y-20,c,.5) for (x,y),c in zip(((100,70),(300,70),(100,190),(300,190)),(B,R,G,"#5b7fa6")))+f'<circle cx="200" cy="130" r="30" fill="{Y}"/>')
stage('group-planning-post-planning', acc(160,130,.9)+sync_ if False else acc(160,130,.9)+f'<path d="M260 90 A50 50 0 1 1 250 170" {st(8,G)}/><path d="M236 178 L262 182 L252 158Z" fill="{G}"/>')
print('ok')
