import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; MG="#a3245e"; GB="#2a5bd7"; GG="#7cc243"
def gem(x,y,s,c):
    top=f'{x-60*s:.0f},{y-30*s:.0f} {x-30*s:.0f},{y-60*s:.0f} {x+30*s:.0f},{y-60*s:.0f} {x+60*s:.0f},{y-30*s:.0f}'
    o=f'<polygon points="{top} {x},{y+70*s:.0f}" fill="{c}"/>'
    o+=f'<polygon points="{x-60*s:.0f},{y-30*s:.0f} {x-30*s:.0f},{y-60*s:.0f} {x+30*s:.0f},{y-60*s:.0f} {x+60*s:.0f},{y-30*s:.0f}" fill="#ffffff55"/>'
    o+=f'<path d="M{x-60*s:.0f} {y-30*s:.0f} H{x+60*s:.0f} M{x-30*s:.0f} {y-30*s:.0f} L{x} {y+70*s:.0f} L{x+30*s:.0f} {y-30*s:.0f} M{x-30*s:.0f} {y-60*s:.0f} L{x-30*s:.0f} {y-30*s:.0f} M{x+30*s:.0f} {y-60*s:.0f} L{x+30*s:.0f} {y-30*s:.0f}" stroke="#ffffff99" stroke-width="{3*s:.1f}" fill="none"/>'
    return o
def gaugeic(x,y,s=1,c="#fff"):
    return f'<path d="M{x-30*s:.0f} {y+10*s:.0f} A30 30 0 0 1 {x+30*s:.0f} {y+10*s:.0f}" transform="scale(1)" {st(8*s,c)}/><path d="M{x} {y+10*s:.0f} L{x+16*s:.0f} {y-12*s:.0f}" {st(6*s,c)}/>'
# header
o=f'<ellipse cx="800" cy="720" rx="330" ry="40" fill="{GR}" opacity=".5"/>'+gem(560,480,1.8,GB)+gem(800,430,2.3,GG)+gem(1040,480,1.8,MG)
header('gems-illustration',o)
# scorecard
o=f'<g filter="url(#sh)"><rect x="60" y="60" width="1080" height="680" rx="14" fill="{D}"/></g>'
o+=f'<rect x="80" y="80" width="480" height="300" rx="8" fill="{GB}"/>'+flag(320,240,1.3,Y)
o+=f'<rect x="580" y="80" width="540" height="300" rx="8" fill="{MG}"/>'
marks=['ok','q','q']
for k,m in enumerate(marks):
    y=130+k*95; o+=gaugeic(660,y,1.0)+f'<rect x="720" y="{y-6}" width="260" height="18" rx="9" fill="#ffffff55"/>'
    o+=ok(1060,y,26) if m=='ok' else qmark(1060,y,.7,"#fff")
for k,m in enumerate(('ok','bad','ok','q')):
    y=400+k*84
    o+=f'<rect x="80" y="{y}" width="1040" height="72" rx="8" fill="{GG}"/>'+flask(150,y+12,.3,"#fff")+f'<rect x="210" y="{y+28}" width="{[480,380,440,300][k]}" height="18" rx="9" fill="#ffffff66"/>'
    o+=(ok(1060,y+36,26) if m=='ok' else (bad(1060,y+36,26) if m=='bad' else qmark(1060,y+36,.7,"#fff")))
panel('gems-scorecard',o)
# translate to OKR
o=card(60,100,460,600)+card(680,100,460,600)
for k,(c,ic) in enumerate(((GB,'flag'),(GG,'flask'),(MG,'gauge'))):
    y=200+k*180; o+=f'<rect x="110" y="{y-60}" width="360" height="120" rx="12" fill="{c}"/>'
    o+=flag(190,y,.6,Y) if ic=='flag' else (flask(190,y-40,.4,"#fff") if ic=='flask' else gaugeic(190,y,1.4))
for k,(c,ic,yk) in enumerate(((GB,'flag',0),(MG,'gauge',2))):
    y=200+yk*180; o+=f'<circle cx="910" cy="{y}" r="80" fill="{c}"/>'+(flag(910,y+10,.6,Y) if ic=='flag' else gaugeic(910,y,1.4))
    o+=arrow(480,y,820,y,R,8)
o+=f'<path d="M480 380 H700" stroke="{GR}" stroke-width="8" stroke-dasharray="16 12"/>'+bad(760,380,30)
panel('gems-okr',o)
# stages
stage('gems-goal', flag(200,130,.9,GB))
stage('gems-experiments', ''.join(flask(110+k*90,70,.4,[GG,BL,Y][k]) for k in range(3)))
stage('gems-sort', f'<path d="M100 40 V210 H330" {st(5,D)}/><path d="M215 40 V210 M100 125 H330" stroke="{GR}" stroke-width="4" stroke-dasharray="8 8"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>' for x,y,c in ((150,80,G),(280,90,Y),(170,170,BL),(290,180,P))))
stage('gems-measures', f'<circle cx="200" cy="140" r="70" fill="{MG}"/>'+gaugeic(200,140,1.8))
stage('gems-score', ''.join(f'<rect x="100" y="{50+k*45}" width="200" height="36" rx="6" fill="{GG}"/>' for k in range(4))+ok(320,68,18)+bad(320,113,18)+ok(320,158,18))
print('ok')
