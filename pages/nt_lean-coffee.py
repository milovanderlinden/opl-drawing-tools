# Lean Coffee: the header, a cup of coffee (the MDI coffee icon) next to a board in three columns (to discuss, discussing, discussed) of our
# sticky notes, and an 8-minute timer; the stages Write, Group, Vote, Discuss and Thumbs, and the board panel. The timers are timer-30, the 30 minutes the page gives, and timer-8 for a topic on the Discuss stage; the thumbs are the MDI
# thumbs-up and thumbs-down.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; LINE="#c7d3df"; BR="#7a4a2a"; DOT="#d6177a"
import random
rnd=random.Random(4)
def note(x,y,c,w=70,h=52):
    """Our sticky note (lib.sticky) w by h with its top left at x y, shifted, turned and written on at random."""
    j=w*.04
    return sticky(round(x+w/2+rnd.uniform(-j,j),1),round(y+h/2+rnd.uniform(-j,j),1),c,round(rnd.uniform(-5,5),1),rnd.choice((2,3)),w,h)
def cup(x,y,w=220,c=B): return icon('coffee',x,y,w,c)   # a cup on a saucer (svg/icons/coffee.svg)
def board(x,y,w,h,cards):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff"/></g>'
    cw=w/3
    for i in (1,2): o+=f'<path d="M{x+i*cw:.0f} {y+20} V{y+h-20}" {st(5,LINE)}/>'
    for (i,j,c) in cards: o+=note(x+i*cw+(cw-80)/2,y+30+j*72,c,80,56)
    return o
# header
o=board(640,230,520,420,((0,0,Y),(0,1,PK),(0,2,BL),(0,3,LG),(1,0,OR),(2,0,G),(2,1,Y)))
o+=cup(500,560)
o+=timer(900,730,30,60)   # a 30-minute timebox, the time the page gives (svg/icons/timer-30.svg)
header('lean-coffee-illustration',safe(o,1.2,830,480))
# stages
stage('lean-coffee-write', person(110,100,1.0,SKIN[1])+note(200,60,Y,70,52)+note(280,100,PK,70,52)+note(220,140,BL,70,52))
stage('lean-coffee-group', note(60,70,Y,60,44)+note(70,150,Y,60,44)+arrow(160,130,222,130,R,ARROW_ST)+note(250,90,Y,70,52)+note(262,104,Y,70,52))
stage('lean-coffee-vote', note(130,60,Y,90,66)+note(240,60,PK,90,66)+''.join(f'<circle cx="{150+k*24}" cy="160" r="10" fill="{DOT}"/>' for k in range(3))+f'<circle cx="285" cy="160" r="10" fill="{DOT}"/>')
stage('lean-coffee-discuss', group(130,140,B,1.0)+note(230,60,OR,80,60)+timer(325,190,8,38))
stage('lean-coffee-thumbs', icon('thumbs-up',90,130,100,G)+f'<g transform="rotate(-90 200 130)">'+icon('thumbs-up',200,130,100,"#9aa7b5")+'</g>'+icon('thumbs-down',310,130,100,P))   # MDI thumbs: up, sideways, down
# board panel
o=board(150,120,900,560,((0,0,Y),(0,1,PK),(0,2,BL),(0,3,LG),(1,0,OR),(2,0,G),(2,1,Y),(2,2,PK)))
o+=''.join(f'<circle cx="{270+k*24}" cy="{462}" r="11" fill="{DOT}"/>' for k in range(3))
o+=timer(600,600,30,56)+arrow(410,250,500,250,R,ARROW_PN)+arrow(710,250,800,250,R,ARROW_PN)
panel('lean-coffee-board',o)
