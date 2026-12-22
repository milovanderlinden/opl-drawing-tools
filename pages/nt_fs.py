import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random,math
D="#2b3a4a"; GR="#c7d3df"
def confetti(x,y,r,n=14,seed=1):
    random.seed(seed); o=''
    for k in range(n):
        a=random.random()*2*math.pi; d=random.random()*r
        o+=f'<rect x="{x+d*math.cos(a):.0f}" y="{y+d*math.sin(a):.0f}" width="12" height="20" rx="3" fill="{random.choice([Y,R,G,BL,PK])}" transform="rotate({random.randint(0,90)} {x+d*math.cos(a):.0f} {y+d*math.sin(a):.0f})"/>'
    return o
# header
o=f'<path d="M440 720 H1160" {st(12,GR)}/>'
o+=group(570,600,SKIN[0],2.2)+flag(1080,600,1.4,G)+group(990,610,SKIN[1],2.0)+confetti(1020,380,140,26)
o+=f'<path d="M640 520 Q800 300 950 470" fill="none" stroke="{R}" stroke-width="10" stroke-dasharray="22 16"/><path d="M928 446 L954 476 L916 482" {st(10,R)}/>'
o+=f'<path d="M960 560 Q800 760 650 650" fill="none" stroke="{B}" stroke-width="8" stroke-dasharray="12 14"/><path d="M676 646 L646 650 L662 676" {st(8,B)}/>'
header('futurespective-illustration',o)
# board panel
o=f'<path d="M80 600 H1120" {st(10,GR)}/>'+f'<circle cx="180" cy="600" r="26" fill="{B}"/>'+flag(1040,560,1.3,G)+confetti(1040,320,120,16,3)
o+=''.join(f'<rect x="{330+k*150}" y="{430-(k%2)*90}" width="110" height="80" rx="6" fill="{[Y,LG,BL,PK][k]}"/>' for k in range(4))
o+=f'<path d="M960 700 Q600 790 230 700" fill="none" stroke="{B}" stroke-width="8" stroke-dasharray="20 14"/><path d="M256 680 L226 700 L258 720" {st(8,B)}/>'
o+=person(180,470,1.4,SKIN[0])
panel('futurespective-board',o)
# horizon panel
o=''
for k in range(4):
    x=170+k*290; o+=f'<g filter="url(#sh)"><circle cx="{x}" cy="400" r="120" fill="#fff"/></g>'
x=170; o+=f'<path d="M{x+60} 360 A70 70 0 1 0 {x+70} 420" {st(14,B)}/><path d="M{x+40} 350 L{x+64} 356 L{x+70} 330" {st(12,B)}/>'
x=460; o+=f'<rect x="{x-60}" y="350" width="120" height="90" rx="10" fill="{Y}"/><rect x="{x-60}" y="335" width="56" height="26" rx="6" fill="{Y}"/>'
x=750; o+=f'<path d="M{x-80} 450 H{x+80}" {st(10,GR)}/>'+flag(x,400,.8,G)
x=1040; o+=bolt2(x,410,1.1)
panel('futurespective-horizon',o)
# stages
stage('futurespective-setup', f'<rect x="80" y="50" width="240" height="160" rx="10" fill="#fff" stroke="{B}" stroke-width="5"/><path d="M100 180 H300" {st(6,GR)}/><circle cx="120" cy="180" r="10" fill="{B}"/>'+flag(280,170,.45,G))
stage('futurespective-forward', person(110,90,1.0,SKIN[0])+arrow(160,140,270,140,R,8)+flag(310,150,.6,G))
stage('futurespective-lookback', flag(300,150,.6,G)+person(250,90,1.0,SKIN[1])+arrow(200,170,90,170,B,8))
stage('futurespective-gap', f'<circle cx="90" cy="170" r="16" fill="{B}"/>'+flag(320,170,.6,G)+f'<path d="M110 120 V100 H300 V120" {st(6,P)}/><path d="M110 170 H300" stroke="{GR}" stroke-width="6" stroke-dasharray="10 10"/>')
stage('futurespective-again', person(130,90,1.0,SKIN[2])+confetti(270,100,60,10,5)+flag(270,150,.6,G))
stage('futurespective-improve', ''.join(f'<rect x="{90+k*80}" y="{80+(k%2)*40}" width="62" height="56" rx="5" fill="{[Y,LG,BL,PK][k]}"/>' for k in range(4)))
stage('futurespective-vote', ''.join(f'<rect x="{90+k*80}" y="80" width="62" height="80" rx="5" fill="{[Y,LG,BL,PK][k]}"/>' for k in range(4))+''.join(f'<circle cx="{110+k*80+j*16}" cy="140" r="7" fill="{B}"/>' for k,n in enumerate((3,1,2,0)) for j in range(n)))
print('ok')
