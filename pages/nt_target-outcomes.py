import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def target(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{R}" stroke-width="{r*.14:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.58:.0f}" fill="none" stroke="{R}" stroke-width="{r*.14:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.2:.0f}" fill="{R}"/>'
def dart(x,y,s): return f'<path d="M{x} {y} L{x+110*s:.0f} {y-86*s:.0f}" {st(8*s,B)}/>'+''.join(f'<path d="M{x+(84+k*14)*s:.0f} {y-(66+k*11)*s:.0f} l{-4*s:.0f} {-22*s:.0f} M{x+(84+k*14)*s:.0f} {y-(66+k*11)*s:.0f} l{22*s:.0f} {4*s:.0f}" {st(5*s,OR)}/>' for k in range(2))
def ocard(x,y,w,h,c,s=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{10*s:.0f}" fill="#fff" stroke="{c}" stroke-width="{10*s:.0f}" filter="url(#sh)"/>'+''.join(f'<rect x="{x+w*.16:.0f}" y="{y+h*(.3+k*.2):.0f}" width="{w*[.66,.5,.58][k]:.0f}" height="{h*.08:.0f}" rx="4" fill="#9aa7b5"/>' for k in range(3))
o=target(800,330,130)+dart(800,330,1.4)
for k,c in enumerate((BL,LG,PK)): o+=ocard(500+k*220,520,180,140,c,1.1)
header('target-outcomes-illustration',safe(o,1.0,800,480))
stage('target-outcomes-start',flag(170,150,1.3,R)+f'<path d="M230 200 C280 200 300 150 330 120" stroke="{B}" stroke-width="7" stroke-dasharray="4 16" stroke-linecap="round" fill="none"/>'+person(330,90,.7,SKIN[1]))
stage('target-outcomes-group',''.join(note(70+(k%2)*60+(k//4)*170,40+((k//2)%2)*70,54,46,[Y,Y,Y,Y,PK,PK,PK,PK][k],[-3,4,2,-4,3,-2,-3,2][k],2) for k in range(8))+'<rect x="60" y="30" width="134" height="160" rx="14" fill="none" stroke="#1d3f6e" stroke-width="4" stroke-dasharray="10 8"/><rect x="230" y="30" width="134" height="160" rx="14" fill="none" stroke="#1d3f6e" stroke-width="4" stroke-dasharray="10 8"/>')
stage('target-outcomes-draft',''.join(ocard(50+k*105,70,90,110,c,.6) for k,c in enumerate((BL,LG,PK))))
stage('target-outcomes-measure',f'<path d="M80 210 H330 M80 210 V40" {st(6,B)}/><polyline points="90,190 150,170 200,140 250,110 310,60" {st(7,G)}/>'+target(310,60,26))
stage('target-outcomes-display',f'<rect x="40" y="200" width="320" height="16" fill="#c7d3df"/><rect x="120" y="30" width="160" height="165" rx="10" fill="#fff" filter="url(#sh)"/>'+target(200,70,26)+''.join(f'<rect x="{138+k*44}" y="120" width="36" height="56" rx="5" fill="#fff" stroke="{c}" stroke-width="5"/>' for k,c in enumerate((BL,LG,PK)))+person(60,140,.7,SKIN[0])+person(340,140,.7,SKIN[3]))
# panel: outputs vs outcomes
o=''
for k in range(6): o+=pbox(110+(k%3)*130,250+(k//3)*120,100,80,20,front=[OR,BL,LG,Y,PK,OR][k],star=False,feat=False)
o+=f'<path d="M560 400 H640" {st(10,B)}/><path d="M620 380 L644 400 L620 420" {st(10,B)}/>'
o+=f'<path d="M700 600 H1100 M700 600 V220" {st(7,B)}/><polyline points="720,570 800,540 880,480 960,420 1060,300" {st(9,G)}/>'+target(1060,300,60)+person(780,660,.9,SKIN[2])+thumb(860,690,True,1.0,G)
panel('target-outcomes-outputs-outcomes',o)
print('ok')
