# Measuring psychological safety: the header, the gauge template (lib.gauge) over the team, on our board; the survey
# panel (ten statements on a five-point scale); the results panel (average and spread per statement); the stages Ask,
# Anonymous (incognito), Analyse and Act and repeat (refresh and a gauge). Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
LK=("#d6334a","#f08a5d","#c7d3df","#9bd37a","#2f9e44")
# header: a gauge over a team
# header, on our board: the gauge template (lib.gauge) over the team
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)+gauge(800,500,230,.72,G)
for i,x in enumerate((560,680,800,920,1040)): o+=person(x,610,1.15,SKIN[i%4])
header('measuring-psychological-safety-illustration',o)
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
o=arrow(120,680,120,90,"#8aa0b8",8)+arrow(120,680,1110,680,"#8aa0b8",8)
for i,(v,s) in enumerate(zip(vals,spr)):
    x=180+i*92; h=v*110
    low=v<3.0; c="#ec6624" if low else "#9ec5ff"
    o+=f'<rect x="{x}" y="{680-h:.0f}" width="56" height="{h:.0f}" rx="6" fill="{c}"/>'
    col=P if s>1 else B
    o+=f'<path d="M{x+28} {680-(v+s)*110:.0f} V{680-(v-s)*110:.0f} M{x+14} {680-(v+s)*110:.0f} H{x+42} M{x+14} {680-(v-s)*110:.0f} H{x+42}" {st(5 if s>1 else 4,col)}/>'
o+=excl(180+4*92+28,100,26,P)
panel('measuring-psychological-safety-results',o)
# stages
def form(x,y,s=1):
    o=f'<rect x="{x-60*s:.0f}" y="{y-80*s:.0f}" width="{120*s:.0f}" height="{160*s:.0f}" rx="{10*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}"/>'
    for j in range(4): o+=f'<circle cx="{x-36*s:.0f}" cy="{y-50*s+j*34*s:.0f}" r="{8*s:.0f}" fill="{LK[(j*2)%5]}"/><rect x="{x-20*s:.0f}" y="{y-55*s+j*34*s:.0f}" width="{66*s:.0f}" height="{10*s:.0f}" rx="{5*s:.0f}" fill="#c7d3df"/>'
    return o
stage('measuring-psychological-safety-ask', form(130,130)+group(290,150,B,.8))
stage('measuring-psychological-safety-anonymous', form(130,130)+icon('incognito',290,130,150,"#8aa0b8"))
stage('measuring-psychological-safety-analyse', ''.join(f'<rect x="{70+i*50}" y="{200-h}" width="34" height="{h}" rx="4" fill="{"#ec6624" if h<70 else "#9ec5ff"}"/>' for i,h in enumerate((120,60,140,100,50)))+mag(310,110,40,B))
stage('measuring-psychological-safety-repeat', icon('refresh',105,130,125,B)+gauge(285,165,72,.75,G))
