# Kanban priorities: the header, an evening panel (moon) where a person reorders a column of our sticky notes, and a
# morning panel (sun) where the team reads the column with the red note on top, on our board; the stages Review,
# Reorder, Stand-up and Pick; the colour-code panel, a legend of priorities and a board. Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
rnd=random.Random(11)
NIGHT="#2b3a6a"; DAY="#dcebfb"; LINE="#c7d3df"
RED="#e5484d"; ORG="#f59e0b"; GRN="#22a845"; BLU="#5aa9f0"   # the priorities, highest first
def note(x,y,c,w=80,h=60,lines=None):
    """Our sticky note w by h with its top left at x y, with writing (random 2, 3 or 4 lines), a little turned."""
    return sticky(x+w/2,y+h/2,c,rnd.uniform(-3,3),lines or rnd.choice((2,3,4)),w,h)
def moon(x,y,w): return icon('half-moon',x,y,w,"#f6d365")
def sun(x,y,w): return icon('weather-sunny',x,y,w,"#f6b93b")
def column(x,y,w,h,cs,nw,nh,gap,lines=None):
    """A white column at x y, w by h, with the notes cs from the top."""
    o=card(x,y,w,h,"#fff",10)
    return o+''.join(note(x+(w-nw)/2,y+gap+j*(nh+gap),c,nw,nh,lines) for j,c in enumerate(cs))
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=f'<rect x="270" y="230" width="520" height="540" rx="16" fill="{NIGHT}"/>'+moon(345,305,100)
o+=column(490,300,160,441,(ORG,BLU,RED,GRN),100,84,21)
o+=curve("M685 690 C740 610 740 420 685 340",R,ARROW_HD)
o+=person(360,560,1.1,SKIN[1])
o+=f'<rect x="810" y="230" width="520" height="540" rx="16" fill="{DAY}"/>'+sun(1250,305,110)
o+=column(880,300,160,441,(RED,ORG,GRN,BLU),100,84,21)
o+=group(1200,590,B,1.1)
header('kanban-priorities-illustration',o)
# stages
stage('kanban-priorities-evening', f'<rect x="0" y="0" width="400" height="260" fill="{NIGHT}"/>'+moon(110,80,80)+column(215,35,100,190,(ORG,BLU,RED),60,50,10,2)+person(110,160,.7,SKIN[1]))
stage('kanban-priorities-reorder', ''.join(note(160,22+j*74,c,72,60,2) for j,c in enumerate((RED,ORG,GRN)))+curve("M285 205 C325 165 325 95 285 55",R,ARROW_ST))
stage('kanban-priorities-morning', sun(95,80,90)+column(215,35,100,190,(RED,ORG,GRN),60,50,10,2)+group(100,180,B,.65))
stage('kanban-priorities-pick', note(90,58,RED,110,92,3)+arrow(225,105,282,105,R,ARROW_ST)+person(330,90,.9,SKIN[2])+ok(145,205,26))
# colour-code panel: a legend of four priorities, our sticky notes with four to one voting dots, and a board with three columns
o=''
for j,(c,w) in enumerate(((RED,4),(ORG,3),(GRN,2),(BLU,1))):
    y=170+j*140; o+=note(80,y,c,96,90,2)
    o+=''.join(f'<circle cx="{220+k*40}" cy="{y+45}" r="15" fill="{R}"/>' for k in range(w))   # voting dots: more for a higher priority
o+=card(400,120,740,580,"#fff",14)
for x in (647,894): o+=f'<path d="M{x} 145 V675" {st(5,LINE)}/>'
cols=[(ORG,BLU,GRN),(RED,ORG),(GRN,ORG)]
for i,cs in enumerate(cols):
    for j,c in enumerate(cs): o+=note(463+i*247,165+j*150,c,120,105)
panel('kanban-priorities-colour-code',o)
