import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; LINE="#c7d3df"
def note(x,y,c,w=80,h=60): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{c}"/></g>'
def dots(x,y,n,c=D,r=9,g=26): return ''.join(f'<circle cx="{x+i*g}" cy="{y}" r="{r}" fill="{c}"/>' for i in range(n))
def barrier(x,y,s=1):
    o=f'<rect x="{x-6*s}" y="{y}" width="{12*s}" height="{70*s}" fill="{D}"/><rect x="{x+94*s}" y="{y}" width="{12*s}" height="{70*s}" fill="{D}"/>'
    o+=f'<rect x="{x-14*s}" y="{y+8*s}" width="{128*s}" height="{26*s}" rx="{4*s}" fill="{Y}"/>'
    for i in range(4): o+=f'<path d="M{x+(i*32)*s-4*s} {y+34*s} l{20*s} {-26*s} h{14*s} l{-20*s} {26*s}z" fill="{D}"/>'
    return o
def eye(x,y,s=1,c=B): return f'<path d="M{x-60*s} {y} Q{x} {y-50*s} {x+60*s} {y} Q{x} {y+50*s} {x-60*s} {y}Z" fill="#fff" stroke="{c}" stroke-width="{8*s}"/><circle cx="{x}" cy="{y}" r="{20*s}" fill="{c}"/>'
# header
o=f'<g filter="url(#sh)"><rect x="440" y="220" width="720" height="560" rx="18" fill="#fff"/></g>'
for x in (680,920): o+=f'<path d="M{x} 250 V750" {st(6,LINE)}/>'
o+=f'<path d="M470 320 H1130" {st(6,LINE)}/>'
o+=dots(774,280,3,B)
cols=[(Y,PK,BL,OR),(G,Y),(BL,LG,Y,PK)]
for i,cs in enumerate(cols):
    for j,c in enumerate(cs): o+=note(500+i*240,350+j*95,c,120,75)
o+=f'<g opacity=".95">'+note(760,560,OR,120,75)+'</g>'+arrow(700,600,745,600,R,9)
o+=ok(1100,740,22)
header('kanban-illustration',o)
# five stages
stage('kanban-visualize', f'<rect x="210" y="40" width="160" height="180" rx="10" fill="#fff" stroke="{LINE}" stroke-width="5"/><path d="M263 40 V220 M316 40 V220" {st(4,LINE)}/>'+note(222,60,Y,32,26)+note(275,60,G,32,26)+note(222,100,PK,32,26)+note(328,60,BL,32,26)+eye(110,130,1.0))
stage('kanban-limit-wip', barrier(150,60,1.0)+dots(170,40,3,B,8,24)+note(150,160,Y,46,36)+note(205,160,PK,46,36))
stage('kanban-manage-flow', ''.join(note(60+i*90,105,c,60,48) for i,c in enumerate((Y,G,BL,PK)))+arrow(60,200,340,200,G,10))
stage('kanban-policies', doc(200,130,1.0)+check(300,90,1.3,G,9)+check(300,150,1.3,G,9))
stage('kanban-feedback', f'<path d="M260 130 A60 60 0 1 1 230 78" fill="none" stroke="{B}" stroke-width="16"/><path d="M215 50 L250 80 L205 100z" fill="{B}"/>'+speech(200,120,.45,"#fff",G))
# card panel
o=f'<g filter="url(#sh)"><rect x="300" y="130" width="600" height="520" rx="22" fill="{Y}"/></g>'
o+=f'<rect x="350" y="190" width="340" height="34" rx="10" fill="{D}" opacity=".85"/>'
for k,w in enumerate((480,420,450)): o+=f'<rect x="350" y="{270+k*55}" width="{w}" height="22" rx="8" fill="{D}" opacity=".35"/>'
o+=person(420,520,.9,SKIN[1])+ptimer(780,540,60,.3,"#ec6624")
panel('kanban-card',o)
# metrics panel: board with lead time (long bar) and cycle time (shorter bar), throughput box
o=f'<rect x="120" y="140" width="960" height="320" rx="16" fill="#fff" stroke="{LINE}" stroke-width="6"/>'
for x in (360,600,840): o+=f'<path d="M{x} 160 V440" {st(5,LINE)}/>'
o+=note(180,250,Y,120,85)+note(420,250,BL,120,85)+note(660,250,G,120,85)+pkg(890,240,110,"#c98a4b")
o+=f'<path d="M240 540 H1020" {st(22,P)}/><circle cx="240" cy="540" r="20" fill="{P}"/><circle cx="1020" cy="540" r="20" fill="{P}"/>'
o+=f'<path d="M460 640 H1020" {st(22,B)}/><circle cx="460" cy="640" r="20" fill="{B}"/><circle cx="1020" cy="640" r="20" fill="{B}"/>'
o+=ptimer(110,590,46,.3,"#ec6624")
panel('kanban-metrics',o)
# remote panel: shared screen with board, people around
o=f'<rect x="300" y="150" width="600" height="380" rx="20" fill="{D}"/><rect x="325" y="175" width="550" height="330" rx="10" fill="#fff"/>'
for x in (508,692): o+=f'<path d="M{x} 190 V490" {st(4,LINE)}/>'
o+=note(360,210,Y,100,70)+note(360,300,PK,100,70)+note(545,210,G,100,70)+note(730,210,BL,100,70)
o+=f'<path d="M560 300 l0 60 l16 -14 l14 26 l12 -6 l-14 -26 l22 -2z" fill="{R}" stroke="#fff" stroke-width="4"/>'
o+=f'<rect x="560" y="530" width="80" height="60" fill="{D}"/><rect x="480" y="590" width="240" height="20" rx="8" fill="{D}"/>'
for i,(x,c) in enumerate(((150,SKIN[0]),(150,SKIN[2]),(1050,SKIN[1]),(1050,SKIN[3]))):
    y=230+(i%2)*260; o+=f'<rect x="{x-90}" y="{y-80}" width="180" height="200" rx="16" fill="#e7edf4"/>'+person(x,y,.9,c)
panel('kanban-remote',o)
print('ok')
