import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"
LK=("#d6334a","#f08a5d","#c7d3df","#9bd37a","#2f9e44")
def gauge(x,y,r,frac):
    o=''
    for k in range(5):
        a1=math.pi*(1-k/5); a2=math.pi*(1-(k+1)/5)
        o+=f'<path d="M{x+r*math.cos(a1):.0f} {y-r*math.sin(a1):.0f} A{r} {r} 0 0 1 {x+r*math.cos(a2):.0f} {y-r*math.sin(a2):.0f}" fill="none" stroke="{LK[k]}" stroke-width="{r*.18:.0f}"/>'
    a=math.pi*(1-frac)
    return o+f'<path d="M{x} {y} L{x+(r-30)*math.cos(a):.0f} {y-(r-30)*math.sin(a):.0f}" {st(r*.07,D)}/><circle cx="{x}" cy="{y}" r="{r*.08:.0f}" fill="{D}"/>'
# header: a gauge over a team
o=gauge(800,520,170,.72)
for x,c in ((640,"#ec6624"),(720,"#7c4dff"),(800,"#1f6fd1"),(880,"#2f9e44"),(960,"#d6334a")): o+=person(x,650,.9,c)
header('measuring-psychological-safety-illustration',safe(o,1.2,800,490))
# panel: survey, ten statements on a five-point scale
import random; random.seed(7)
o=f'<g filter="url(#sh)"><rect x="200" y="50" width="800" height="700" rx="22" fill="#fff"/></g>'
for i in range(10):
    y=105+i*58
    o+=f'<circle cx="250" cy="{y}" r="16" fill="#eef2f6"/><rect x="285" y="{y-8}" width="{260-random.randint(0,80)}" height="16" rx="8" fill="#c7d3df"/>'
    pick=random.choice((2,3,3,4,4,1))
    for k in range(5):
        cx=640+k*70
        o+=f'<circle cx="{cx}" cy="{y}" r="18" fill="{LK[k] if k==pick else "#fff"}" stroke="{LK[k]}" stroke-width="5"/>'
panel('measuring-psychological-safety-survey',o)
# panel: results, average per statement with spread
vals=[4.1,3.6,2.4,3.9,2.8,4.3,3.2,4.0,4.4,3.0]; spr=[.4,.5,.6,.4,1.4,.3,.6,.4,.3,.5]
o=f'<path d="M120 680 H1100" {st(6,D)}/><path d="M120 680 V100" {st(6,D)}/>'
for i,(v,s) in enumerate(zip(vals,spr)):
    x=180+i*92; h=v*110
    low=v<3.0; c="#ec6624" if low else "#9ec5ff"
    o+=f'<rect x="{x}" y="{680-h:.0f}" width="56" height="{h:.0f}" rx="6" fill="{c}"/>'
    col=P if s>1 else D
    o+=f'<path d="M{x+28} {680-(v+s)*110:.0f} V{680-(v-s)*110:.0f} M{x+14} {680-(v+s)*110:.0f} H{x+42} M{x+14} {680-(v-s)*110:.0f} H{x+42}" {st(5 if s>1 else 4,col)}/>'
o+=excl(180+4*92+28,100,26,P)
panel('measuring-psychological-safety-results',o)
# stages
def form(x,y,s=1):
    o=f'<rect x="{x-60*s:.0f}" y="{y-80*s:.0f}" width="{120*s:.0f}" height="{160*s:.0f}" rx="{10*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}"/>'
    for j in range(4): o+=f'<circle cx="{x-36*s:.0f}" cy="{y-50*s+j*34*s:.0f}" r="{8*s:.0f}" fill="{LK[(j*2)%5]}"/><rect x="{x-20*s:.0f}" y="{y-55*s+j*34*s:.0f}" width="{66*s:.0f}" height="{10*s:.0f}" rx="{5*s:.0f}" fill="#c7d3df"/>'
    return o
stage('measuring-psychological-safety-ask', form(130,130)+group(290,150,B,.8))
stage('measuring-psychological-safety-anonymous', form(130,130)+f'<circle cx="290" cy="110" r="44" fill="#c7d3df"/><path d="M220 210 Q290 140 360 210Z" fill="#c7d3df"/>'+qmark(290,112,.8,"#fff"))
stage('measuring-psychological-safety-analyse', ''.join(f'<rect x="{70+i*50}" y="{200-h}" width="34" height="{h}" rx="4" fill="{"#ec6624" if h<70 else "#9ec5ff"}"/>' for i,h in enumerate((120,60,140,100,50)))+mag(310,110,40,B))
stage('measuring-psychological-safety-repeat', f'<path d="M150 70 A70 70 0 1 1 90 160" {st(10,B)}/><path d="M78 140 L90 172 L118 152" {st(10,B)}/>'+gauge(300,170,70,.75))
print('ok')
