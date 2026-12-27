# Kanban: the header, a board with three columns of our sticky notes (writing, randomized), a WIP limit and a card
# moving on, on our board; the stages Visualise (eye and a small board), Limit WIP (boom gate), Manage flow,
# Explicit policies (clipboard) and Feedback loops (refresh and a comment); the panels card (a deadline as a calendar
# with a clock), metrics (lead time and cycle time bars, throughput as a package) and remote (a shared board on a
# monitor, with people in video tiles). Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
rnd=random.Random(9)
D="#2b3a4a"; LINE="#c7d3df"; OR2="#ec6624"
def note(x,y,c,w=80,h=60,lines=None):
    """Our sticky note w by h with its top left at x y, with writing (random 2, 3 or 4 lines), a little turned."""
    return sticky(x+w/2,y+h/2,c,rnd.uniform(-3,3),lines or rnd.choice((2,3,4)),w,h)
def dots(x,y,n,c=D,r=9,g=26): return ''.join(f'<circle cx="{x+i*g}" cy="{y}" r="{r}" fill="{c}"/>' for i in range(n))   # the WIP limit
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
for x in (613,987): o+=f'<path d="M{x} 225 V775" {st(6,LINE)}/>'
o+=f'<path d="M265 290 H1335" {st(6,LINE)}/>'+dots(774,247,3,B)
cols=[(Y,PK,BL,OR),(G,Y),(BL,LG,Y)]
for i,cs in enumerate(cols):
    for j,c in enumerate(cs): o+=note(352+i*373,310+j*120,c,150,110)
o+=note(725,550,OR,150,110)+arrow(522,605,710,605,R,ARROW_HD)
o+=ok(1310,750,26)
header('kanban-illustration',o)
# five stages
stage('kanban-visualize', card(210,40,160,180,"#fff",10)+f'<path d="M263 50 V210 M316 50 V210" {st(4,LINE)}/>'+note(219,58,Y,38,32,2)+note(272,58,G,38,32,2)+note(219,100,PK,38,32,2)+note(325,58,BL,38,32,2)+icon('eye-solid',110,130,150,B))
stage('kanban-limit-wip', dots(174,42,3,B,8,26)+icon('boom-gate',200,102,110,D)+note(138,168,Y,58,50,2)+note(205,168,PK,58,50,2))
stage('kanban-manage-flow', ''.join(note(55+i*80,85,c,66,58,2) for i,c in enumerate((Y,G,BL,PK)))+arrow(60,195,330,195,R,ARROW_ST))
stage('kanban-policies', icon('clipboard-check',200,130,150,B))
stage('kanban-feedback', icon('refresh',200,130,170,B)+icon('chat-bubble-empty',200,130,58,G))
# card panel: a card template with a title, text, the person responsible and the deadline
o=f'<g filter="url(#sh)"><rect x="300" y="130" width="600" height="520" rx="22" fill="{Y}"/></g>'
o+=f'<rect x="350" y="190" width="340" height="34" rx="10" fill="{D}" opacity=".85"/>'
for k,w in enumerate((480,420,450)): o+=f'<rect x="350" y="{270+k*55}" width="{w}" height="22" rx="8" fill="{D}" opacity=".35"/>'
o+=person(420,520,.9,SKIN[1])+icon('calendar-clock',790,550,130,OR2)
panel('kanban-card',o)
# metrics panel: board with lead time (long bar) and cycle time (shorter bar), throughput as a package
o=card(120,140,960,320,"#fff",16)
for x in (360,600,840): o+=f'<path d="M{x} 165 V435" {st(5,LINE)}/>'
o+=note(180,250,Y,120,95)+note(420,250,BL,120,95)+note(660,250,LG,120,95)+icon('package-variant-closed',960,300,130,OR2)
o+=f'<path d="M240 540 H1020" {st(22,P)}/><circle cx="240" cy="540" r="20" fill="{P}"/><circle cx="1020" cy="540" r="20" fill="{P}"/>'
o+=f'<path d="M480 640 H1020" {st(22,B)}/><circle cx="480" cy="640" r="20" fill="{B}"/><circle cx="1020" cy="640" r="20" fill="{B}"/>'
panel('kanban-metrics',o)
# remote panel: a shared board on a monitor (MDI monitor; its screen is 3..21 by 4..16 of 24 units), people around
o=icon('monitor',600,400,640,D)+'<rect x="360" y="187" width="480" height="320" fill="#fff"/>'
for x in (520,680): o+=f'<path d="M{x} 200 V495" {st(4,LINE)}/>'
o+=note(385,215,Y,110,85)+note(385,320,PK,110,85)+note(545,215,G,110,85)+note(705,215,BL,110,85)
o+=icon('cursor-default',590,360,90,R)
for i,(x,c) in enumerate(((150,SKIN[0]),(150,SKIN[2]),(1050,SKIN[1]),(1050,SKIN[3]))):
    y=230+(i%2)*260; o+=f'<rect x="{x-90}" y="{y-80}" width="180" height="200" rx="16" fill="#e7edf4"/>'+person(x,y,.9,c)
panel('kanban-remote',o)
