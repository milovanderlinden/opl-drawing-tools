import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"
def star(x,y,r,c=Y,rot=0):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5+rot):.0f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5+rot):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}" stroke="#e0a800" stroke-width="{max(2,r*.06):.0f}" stroke-linejoin="round"/>'
def walker(x,y,ang,s=1,c=SKIN[0]):
    a=math.radians(ang); return person(x,y,s,c)+arrow(x+math.cos(a)*45*s,y+30*s+math.sin(a)*45*s,x+math.cos(a)*95*s,y+30*s+math.sin(a)*95*s,"#9aa7b5",5*s)
# header
o=star(1080,250,80)+''.join(f'<circle cx="{1080+math.cos(k*math.pi/4)*125:.0f}" cy="{250+math.sin(k*math.pi/4)*125:.0f}" r="6" fill="{Y}"/>' for k in range(8))
o+=''.join(walker(x,y,a,.9,SKIN[k%len(SKIN)]) for k,(x,y,a) in enumerate(((440,470,200),(600,450,320),(520,590,15),(420,720,250),(620,720,100))))
o+=f'<path d="M700 600 H760" {st(8,"#c7d3df")}/><path d="M748 586 L764 600 L748 614" {st(8,"#c7d3df")}/>'
for k,(x,y) in enumerate(((860,580),(960,560),(1060,580),(910,700),(1010,700))):
    o+=person(x,y,.9,SKIN[k%len(SKIN)])
o+=f'<path d="M960 520 L1040 360" {st(8,"#9aa7b5")} stroke-dasharray="18 14"/><path d="M1018 372 L1042 352 L1050 384" {st(8,"#9aa7b5")}/>'
header('north-star-framework-illustration',safe(o,.98,760,495))
# panel: canvas without text
o=''
# 4 work: bracket with notes
o+=f'<path d="M80 120 H130 V640 H80" {st(6,D)}/>'+''.join(note(150,150+k*120,80,80,(Y,PK,LG,Y)[k],(-4,3,-2,4)[k]) for k in range(4))
# 3 inputs
o+=f'<g filter="url(#sh)"><rect x="330" y="140" width="230" height="480" rx="14" fill="#fff"/></g>'
for k in range(4):
    y=180+k*110
    o+=f'<path d="M240 {190+k*120} C280 {190+k*120} 290 {y+30} 330 {y+30}" {st(4,"#9aa7b5")} stroke-dasharray="8 8"/>'
    o+=f'<rect x="360" y="{y}" width="170" height="70" rx="10" fill="#e6eef6"/>'+''.join(f'<rect x="{376+j*30}" y="{y+50-h}" width="20" height="{h}" rx="4" fill="{B}"/>' for j,h in enumerate((16,24,30,40,46)))
    o+=f'<path d="M560 {y+35} C620 {y+35} 620 380 680 380" {st(4,"#9aa7b5")} stroke-dasharray="8 8"/>'
# 1 north star
o+=f'<g filter="url(#sh)"><rect x="680" y="270" width="220" height="220" rx="18" fill="#fff"/></g>'+star(790,380,80)
# 2 results
o+=f'<path d="M900 380 H950" {st(6,D)}/><path d="M940 368 L954 380 L940 392" {st(6,D)}/>'
o+=f'<g filter="url(#sh)"><rect x="965" y="240" width="190" height="290" rx="14" fill="#fff"/></g>'+f'<path d="M995 360 L1040 330 L1075 345 L1125 285" {st(8,G)}/><path d="M1105 285 H1127 V307" {st(8,G)}/>'
o+=f'<path d="M1060 490 C1030 466 1030 430 1060 440 C1090 430 1090 466 1060 490Z" fill="{PK}"/>'
# leading -> lagging
o+=f'<defs><linearGradient id="ll" x1="0" x2="1"><stop offset="0" stop-color="{G}"/><stop offset="1" stop-color="{B}"/></linearGradient></defs><rect x="160" y="700" width="980" height="16" rx="8" fill="url(#ll)"/><path d="M1130 690 L1160 708 L1130 726Z" fill="{B}"/>'
panel('north-star-framework-canvas',o)
stage('north-star-framework-strategy', flag(200,130,1.0,R))
stage('north-star-framework-journey', f'<path d="M60 180 C140 60 220 220 340 90" {st(6,"#9aa7b5")} stroke-dasharray="12 10"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="18" fill="{c}"/>' for x,y,c in ((60,180,B),(150,120,G),(250,160,OR)))+star(340,90,34))
stage('north-star-framework-metrics', ''.join(f'<rect x="{90+j*44}" y="{200-h}" width="32" height="{h}" rx="5" fill="{B if j!=3 else Y}"/>' for j,h in enumerate((50,70,60,110,80)))+f'<path d="M80 205 H320" {st(4,D)}/>')
stage('north-star-framework-link', star(300,130,46)+''.join(note(70,30+k*70,56,56,(Y,PK,LG)[k],(-4,3,-2)[k])+f'<path d="M135 {58+k*70} C200 {58+k*70} 200 130 250 130" {st(4,"#9aa7b5")} stroke-dasharray="8 8"/>' for k in range(3)))
print('ok')
