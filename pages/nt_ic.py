import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math, random
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
def nt(x,y,s,c,r=0): return f'<g transform="rotate({r} {x:.0f} {y:.0f})"><g filter="url(#sh)"><rect x="{x-s/2:.0f}" y="{y-s/2:.0f}" width="{s:.0f}" height="{s*.92:.0f}" rx="{s*.06:.0f}" fill="{c}"/></g></g>'
def dot(x,y,r=10,c=P): return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}"/>'
# header: spiral cyclone of notes
o=''; rnd=random.Random(4)
o+=f'<path d="'+' '.join(('M' if k==0 else 'L')+f'{800+(20+k*1.15)*math.cos(k*.11):.0f} {500+(20+k*1.0)*math.sin(k*.11):.0f}' for k in range(250))+f'" {st(10,"#aebdcc")}/>'
for k in range(30,250,11):
    a=k*.11; x=800+(20+k*1.15)*math.cos(a); y=500+(20+k*1.0)*math.sin(a)
    c=[Y,PK,LG][min(2,(250-k)//80)] if True else Y
    c=Y if k>170 else (PK if k>95 else LG)
    o+=nt(x,y,34+k*.2,c,rnd.randint(-15,15))
o+=bolt2(800,500,.5,Y,"#d9a400")
header('idea-cyclone-illustration',safe(o,1.18,800,500))
# rounds panel
o=''
cols=[(Y,12,None),(PK,6,None),(LG,3,'bolt')]
for k,(c,n,ic) in enumerate(cols):
    x=60+k*380
    o+=card(x,100,340,600)
    for j in range(n):
        o+=nt(x+70+(j%3)*100,y:=190+(j//3)*110,80,c,rnd.randint(-6,6))
    if ic: o+=bolt2(x+170,560,.7,Y,"#d9a400")
    o+=''.join(f'<circle cx="{x+130+i*40}" cy="660" r="12" fill="{B if i<=k else GR}"/>' for i in range(3))
panel('idea-cyclone-rounds',o)
# converge panel: clusters with dots and a winner
o=''
clusters=[(260,300,[Y,PK,Y,LG]),(640,260,[Y,Y,PK]),(960,320,[LG,PK,Y,Y]),(420,600,[PK,Y,LG]),(860,600,[Y,LG])]
for ci,(cx,cy,cs) in enumerate(clusters):
    o+=f'<ellipse cx="{cx}" cy="{cy}" rx="170" ry="120" fill="none" stroke="{GR}" stroke-width="6" stroke-dasharray="14 10"/>'
    for j,c in enumerate(cs):
        x=cx-80+(j%2)*100; y=cy-45+(j//2)*90
        o+=nt(x,y,76,c,rnd.randint(-6,6))
        nd=[[2,0,1,0],[5,1,0],[0,3,1,0],[1,0,0],[0,2]][ci][j]
        o+=''.join(dot(x-24+d*16,y+18,8) for d in range(nd))
o+=f'<circle cx="760" cy="150" r="0"/>'+ok(700,180,30)
panel('idea-cyclone-converge',o)
# stages
stage('idea-cyclone-setup', group(140,80,B,1.0)+shield(290,130,.9,G))
stage('idea-cyclone-burst', ''.join(nt(110+(j%5)*45,80+(j//5)*55,40,Y,rnd.randint(-10,10)) for j in range(10)))
stage('idea-cyclone-deepen', ''.join(nt(150+(j%3)*55,100+(j//3)*60,46,PK,rnd.randint(-8,8)) for j in range(5)))
stage('idea-cyclone-twist', nt(160,130,60,LG,-6)+nt(240,130,60,LG,5)+bolt2(310,120,.55,Y,"#d9a400"))
stage('idea-cyclone-converge-stage', nt(150,130,60,Y,-4)+''.join(dot(130+d*20,150,9) for d in range(3))+nt(250,130,60,PK,3)+dot(250,150,9))
print('ok')
