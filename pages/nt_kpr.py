import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; RED="#e5484d"; ORG="#f59e0b"; GRN="#22a845"; BLU="#5aa9f0"
def note(x,y,c,w=80,h=60): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/></g>'
def moon(x,y,r,c="#f6d365"): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x+r*.45:.0f}" cy="{y-r*.3:.0f}" r="{r*.85:.0f}" fill="#2b3a6a"/>'
def sun(x,y,r,c="#f6b93b"):
    import math
    o=''.join(f'<path d="M{x+math.cos(a)*(r+10):.0f} {y+math.sin(a)*(r+10):.0f} L{x+math.cos(a)*(r+28):.0f} {y+math.sin(a)*(r+28):.0f}" {st(8,c)}/>' for a in [i*math.pi/4 for i in range(8)])
    return o+f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
# header: left evening panel (dark) PO reordering, right morning panel team reading ordered column
o=f'<rect x="430" y="230" width="360" height="540" rx="18" fill="#2b3a6a"/>'+moon(520,310,40)
o+=f'<rect x="540" y="360" width="180" height="380" rx="10" fill="#f4f6f9"/>'
for j,c in enumerate((ORG,BLU,RED,GRN)): o+=note(585,385+j*85,c,90,62)
o+=f'<path d="M742 640 C782 560 782 470 742 420" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M728 430 L744 406 L760 430z" fill="#fff"/>'
o+=person(480,560,.9,SKIN[1])
o+=f'<rect x="810" y="230" width="360" height="540" rx="18" fill="#cfe4fb"/>'+sun(1100,310,34)
o+=f'<rect x="850" y="360" width="190" height="380" rx="10" fill="#ffffff" stroke="#c7d3df" stroke-width="4"/>'
for j,c in enumerate((RED,ORG,GRN,BLU)): o+=note(900,385+j*85,c,90,62)
o+=group(1100,600,B,.9)
header('kanban-priorities-illustration',o)
# stages
stage('kanban-priorities-evening', f'<rect x="0" y="0" width="400" height="260" fill="#2b3a6a"/>'+moon(110,80,36)+f'<rect x="190" y="50" width="150" height="170" rx="8" fill="#f4f6f9"/>'+''.join(note(230,64+j*50,c,70,38) for j,c in enumerate((ORG,BLU,RED)))+person(110,170,.7,SKIN[1]))
stage('kanban-priorities-reorder', ''.join(note(150,40+j*62,c,90,48) for j,c in enumerate((RED,ORG,GRN)))+f'<path d="M280 200 C320 160 320 90 280 55" fill="none" stroke="{D}" stroke-width="8" stroke-linecap="round"/><path d="M266 64 L282 40 L298 64z" fill="{D}"/>')
stage('kanban-priorities-morning', sun(90,80,30)+f'<rect x="190" y="40" width="150" height="180" rx="8" fill="#fff" stroke="#c7d3df" stroke-width="4"/>'+''.join(note(230,56+j*52,c,70,38) for j,c in enumerate((RED,ORG,GRN)))+group(100,190,B,.6))
stage('kanban-priorities-pick', note(90,60,RED,110,80)+arrow(220,100,280,100,G,10)+person(320,90,.9,SKIN[2])+ok(150,190,24))
# colour-code panel: legend column of four squares with priority bars, board with columns
o=''
for j,(c,w) in enumerate(((RED,4),(ORG,3),(GRN,2),(BLU,1))):
    y=170+j*140; o+=note(80,y,c,90,90)
    for k in range(w): o+=f'<rect x="{200+k*38}" y="{y+30}" width="26" height="30" rx="4" fill="{D}"/>'
o+=f'<rect x="400" y="120" width="740" height="580" rx="14" fill="#f4f6f9" stroke="#c7d3df" stroke-width="5"/>'
for x in (647,894): o+=f'<path d="M{x} 140 V680" {st(5,"#c7d3df")}/>'
cols=[(ORG,BLU,GRN),(RED,ORG),(GRN,ORG)]
for i,cs in enumerate(cols):
    for j,c in enumerate(cs): o+=note(470+i*247,170+j*150,c,110,100)
panel('kanban-priorities-colour-code',o)
print('ok')
