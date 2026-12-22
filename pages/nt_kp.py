import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; BOARD="#33414f"; LINE="#6d7f92"
def postit(x,y,c,w=70,h=50): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/></g>'
def barrier(x,y,s=1):
    o=f'<rect x="{x-6*s}" y="{y}" width="{12*s}" height="{70*s}" fill="{D}"/><rect x="{x+94*s}" y="{y}" width="{12*s}" height="{70*s}" fill="{D}"/>'
    o+=f'<rect x="{x-14*s}" y="{y+8*s}" width="{128*s}" height="{26*s}" rx="{4*s}" fill="{Y}"/>'
    for i in range(4): o+=f'<path d="M{x+(i*32)*s-4*s} {y+34*s} l{20*s} {-26*s} h{14*s} l{-20*s} {26*s}z" fill="{D}"/>'
    return o
# header: dark board, columns, cards flowing right, WIP barrier, done tick
o=f'<rect x="430" y="210" width="740" height="580" rx="18" fill="{BOARD}"/>'
xs=[430,578,726,874,1022,1170]
for x in xs[1:-1]: o+=f'<path d="M{x} 230 V770" {st(4,LINE)}/>'
o+=f'<path d="M450 300 H1150" {st(4,LINE)}/>'
o+=barrier(612,225,.75)+barrier(760,225,.75)
cols=[[Y,PK,BL,Y],[OR,BL],[G,Y],[PK],[LG,G,Y]]
for i,cs in enumerate(cols):
    for j,c in enumerate(cs): o+=postit(xs[i]+34,330+j*90,c,80,62)
o+=ok(1096,720,26)
o+=arrow(520,750,1050,750,"#ffffff",8)
header('kanban-picture-illustration',safe(o,1.0,800,500))
# stages
st_=lambda n,b: stage('kanban-picture-'+n,b)
st_('functional-item', postit(50,110,PK,30,22)+bad(65,190,20)+postit(150,85,Y,90,70)+ok(195,190,24)+postit(270,40,BL,100,140)+bad(320,215,20))
st_('replenishment', f'<circle cx="150" cy="130" r="50" fill="none" stroke="#e3a21a" stroke-width="14"/><path d="M135 78 l15 -26 l15 26z" fill="{BL}"/>'+arrow(220,130,270,130,G,10)+postit(290,95,Y,70,60))
st_('kanban-meeting', group(140,110,B,1.0)+postit(250,60,Y,60,45)+postit(250,120,PK,60,45)+postit(320,60,BL,60,45))
st_('wip-limit', barrier(150,70,1.0)+postit(150,160,Y,46,36)+postit(205,160,PK,46,36))
st_('one-way', arrow(70,130,330,130,G,18)+postit(170,60,Y,60,45))
st_('retrospective', f'<path d="M260 130 A60 60 0 1 1 230 78" fill="none" stroke="{B}" stroke-width="16"/><path d="M215 50 L250 80 L205 100z" fill="{B}"/>'+group(200,120,B,.7))
# metrics panel: cumulative flow + lead time clock
o=''
base=640; X0=140; X1=760
bands=[(G,[60,90,130,170,210,250,290]),(B,[100,140,180,220,260,300,340]),(Y,[150,190,240,280,320,370,410])]
n=7
prev=[0]*n
for c,v in bands:
    top=' '.join(f'{X0+i*(X1-X0)/(n-1):.0f},{base-v[i]}' for i in range(n))
    bot=' '.join(f'{X0+i*(X1-X0)/(n-1):.0f},{base-prev[i]}' for i in reversed(range(n)))
    o+=f'<polygon points="{top} {bot}" fill="{c}" opacity=".9"/>'; prev=v
o+=f'<path d="M{X0} 180 V{base} H{X1+20}" {st(8,D)}/>'
o+=f'<path d="M{X0+180} {base-245} H{X0+380}" {st(6,"#fff")}/><circle cx="{X0+180}" cy="{base-245}" r="9" fill="#fff"/><circle cx="{X0+380}" cy="{base-245}" r="9" fill="#fff"/>'
o+=ptimer(960,300,110,.3,"#ec6624")
o+=pkg(880,500,150,"#c98a4b")
panel('kanban-picture-metrics',o)
print('ok')
