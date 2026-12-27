# Dot Voting: the header, four options with their dots on the standard board; the board and materials panels (a
# sheet of dots and our pencil, options on our sticky notes with the dots on them, a monitor); the stages Prepare, Explain, Vote, Count,
# Discuss and Decide. Icons from Material Design Icons: monitor, edit-pencil, user, group, chat-bubble-empty,
# check-circle-solid. Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
rnd=random.Random(6)
DC=[R,B,G,"#e0b100"]
def dots(x,y,n,cols=6,r=11,gap=30,seed=1):
    rnd=random.Random(seed)
    return ''.join(f'<circle cx="{x+(k%cols)*gap}" cy="{y+(k//cols)*gap}" r="{r}" fill="{rnd.choice(DC)}"/>' for k in range(n))
def optrow(x,y,w,n,seed,label_w=150,best=False,r=11,gap=30,h=None):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h or max(70,((n-1)//((w-label_w-40)//gap)+1)*gap+30)}" rx="10" fill="{"#eef8e4" if best else "#f3f5f8"}"/>'
    o+=f'<rect x="{x+20}" y="{y+22}" width="{label_w-40}" height="14" rx="7" fill="#9aa7b5"/><rect x="{x+20}" y="{y+44}" width="{label_w-70}" height="12" rx="6" fill="#c7d3df"/>'
    return o+dots(x+label_w+10,y+26,n,(w-label_w-40)//gap,r,gap,seed)
def board(x,y,w,h): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff"/></g>'

# ---------- header ----------
# four options on the standard board (as the AEIOU Observation Framework header), each with its dots; the second has
# the most and a green check
BX,BY,BW,BH=240,200,1120,600
o=card(BX,BY,BW,BH,rx=20)
RH=(BH-2*30-3*20)/4
for k,(n,best) in enumerate(((5,False),(9,True),(2,False),(6,False))):
    y=BY+30+k*(RH+20)
    o+=f'<rect x="{BX+30}" y="{y:.0f}" width="{BW-60}" height="{RH:.0f}" rx="12" fill="{"#eef8e4" if best else "#f3f5f8"}"/>'
    o+=f'<rect x="{BX+56}" y="{y+RH/2-18:.0f}" width="150" height="16" rx="8" fill="#9aa7b5"/><rect x="{BX+56}" y="{y+RH/2+8:.0f}" width="100" height="14" rx="7" fill="#c7d3df"/>'
    o+=dots(BX+270,round(y+RH/2,1),n,14,20,50,k+3)
    if best: o+=ok(BX+BW-80,round(y+RH/2,1),30)
header('dot-voting-illustration',o)

# ---------- board panel ----------
o=board(60,40,1080,720)
counts=(14,5,22,9,2,12)
for k,n in enumerate(counts):
    col,row=k%2,k//2
    o+=optrow(90+col*530,70+row*230,500,n,k+11,170,n==max(counts),13,32,200)
    if n==max(counts): o+=ok(90+col*530+130,70+row*230+100,26)
panel('dot-voting-board',o)

# ---------- materials panel: in person and online ----------
o=''
# sheet of sticky dots
o+=f'<g filter="url(#sh)"><rect x="90" y="150" width="300" height="380" rx="14" fill="#fff"/></g>'
for k in range(20): o+=f'<circle cx="{150+(k%4)*60}" cy="{210+(k//4)*66}" r="22" fill="{DC[k//5]}"/>'
o+=pencil(385,560,115)   # our pencil, pointing down to the left (flipped from 470 560 at 65 degrees)
# options on cards
for k in range(3):   # the options on our sticky notes, two lines of writing at the top and the dots below them, turned with the note
    nx,ny,nr=round(620+rnd.uniform(-6,6),1),round(180+k*165+rnd.uniform(-4,4),1),round(rnd.uniform(-4,4),1)
    o+=sticky(nx,ny,[Y,LG,BL][k],nr,2,150,140)+f'<g transform="rotate({nr} {nx} {ny})">'+dots(nx-44,ny+48,[3,1,2][k],4,12,28,k)+'</g>'   # the writing ends .24 of the height below the middle
# online
MU=400/24   # the monitor icon, its screen (3..21 by 4..16 of 24) from 850 190 to 1150 390
o+=f'<rect x="850" y="190" width="300" height="200" fill="#fff"/>'+icon('monitor',1000,round(290+2*MU,1),400,B)+''.join(f'<rect x="870" y="{200+k*60}" width="130" height="40" rx="6" fill="{[Y,LG,BL][k]}"/>' for k in range(3))+dots(1020,220,3,3,13,34,5)+dots(1020,340,2,3,13,34,8)
panel('dot-voting-materials',o)

# ---------- stages ----------
def mini_board(x,y,w,rows,ns,best=None,sc=1):
    o=board(x,y,w,rows*44*sc+16)
    for k in range(rows):
        yy=y+10+k*44*sc
        o+=f'<rect x="{x+12}" y="{yy+12}" width="{50*sc:.0f}" height="10" rx="5" fill="#9aa7b5"/>'
        o+=dots(x+80*sc,yy+18,ns[k],8,8*sc,22*sc,k+2)
        if best==k: o+=ok(x+w-22,yy+17,15)
    return o
stage('dot-voting-prepare', mini_board(100,50,220,4,[0,0,0,0])+pencil(302,200,115,.45))
stage('dot-voting-explain', person(120,110,1.1,SKIN[0])+''.join(f'<circle cx="{220+k*50}" cy="130" r="20" fill="{DC[k]}"/>' for k in range(3)))
stage('dot-voting-vote', mini_board(70,50,240,4,[2,4,1,2])+person(340,120,.9,SKIN[1])+f'<circle cx="300" cy="150" r="12" fill="{R}" stroke="#fff" stroke-width="3"/>')
stage('dot-voting-count', ''.join(f'<rect x="{90+k*60}" y="{210-h}" width="42" height="{h}" rx="6" fill="{G if h==150 else B}"/>' for k,h in enumerate((70,150,40,95,55))))
stage('dot-voting-discuss', person(140,120,1.0,SKIN[0])+person(270,120,1.0,SKIN[2])+bub_ if False else person(140,130,1.0,SKIN[0])+person(270,130,1.0,SKIN[2])+icon('chat-bubble-empty',170,62,76,B)+icon('chat-bubble-empty',300,62,76,B))
stage('dot-voting-decide', mini_board(75,50,260,4,[2,6,1,3],best=1))
