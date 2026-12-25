# 10 for 10: the header and the four step drawings, all with sticky-note parts.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,random
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

NC=[Y,BL,PK,LG,OR]
R2=random.Random(1010)                       # the small turns and line counts of the notes in rows
def tilt(m=4): return round(R2.uniform(-m,m),1)
def lines(*k): return R2.choice(k or (2,3,4))
def vnote(cx,cy,c,w,h,v,dx,dy,r=6,gap=15,op=None):
    """A note with v voting dots, turned a little; the dots turn with it."""
    a=tilt(); l=lines(2,3)
    o=sticky(cx,cy,c,a,l,w,h)+f'<g transform="rotate({a} {cx} {cy})">'+votes(cx+dx,cy+dy,v,r,gap)+'</g>'
    return f'<g opacity="{op}">{o}</g>' if op else o


# Header: a pile of ideas in a circle, an arrow, and the ideas laid out with their votes, the last row faded.
rnd=random.Random(10)
o='<circle cx="490" cy="500" r="315" fill="#f4f8fb"/>'
# The notes in the standard size (lib.NOTE), a little apart so the pile stays tidy.
spots=[(x,y) for y in range(350,690,66) for x in range(320,680,70) if math.hypot(x-490,(y-515)*1.1)<195]
rnd.shuffle(spots)
for k,(x,y) in enumerate(spots):
    o+=sticky(x+rnd.uniform(-12,12),y+rnd.uniform(-10,10),NC[k%5],rnd.uniform(-12,12),rnd.choice((2,3,4)),NOTE,NOTE)
o+=pencil(600,640,125)   # the standard pencil (lib.PENCIL)
o+=big_arrow(820,500,914,500)
VOTES=[[7,6,5,4],[4,3,2,2],[1,1,0,0]]
COL=[[Y,LG,BL,OR],[PK,Y,LG,BL],[OR,PK,Y,LG]]
for i,(vr,cr) in enumerate(zip(VOTES,COL)):
    for j,(v,c) in enumerate(zip(vr,cr)):
        cx,cy=990+j*86,390+i*110
        o+=vnote(cx,cy,c,NOTE,NOTE,v,-26,26,6,14,.45 if i==2 else None)
header('10-for-10-illustration',o)

# Generate: everyone writes ideas, a pile of notes.
pile=[(115,177,-2,PK),(145,88,7,PK),(88,105,-20,Y),(135,148,15,PK),
      (225,70,10,BL),(262,72,15,OR),(305,85,8,LG),(253,62,-5,Y),(307,110,8,BL),(243,128,-15,LG)]
stage('10-for-10-generate',''.join(sticky(x,y,c,r,lines(),82,82) for x,y,r,c in pile))

# Share: all ideas on one board.
o=card(30,20,340,220,rx=10)
SH6=[[R2.choice(NC) for j in range(6)] for i in range(3)]
for i,row in enumerate(SH6):
    for j,c in enumerate(row): o+=sticky(70+j*53+tilt(2),58+i*62+tilt(2),c,tilt(6),lines(),44,44)
stage('10-for-10-share',o)

# Vote: dots on the ideas.
o=''
V=[[3,0,5,1],[2,4,0,1]]; C=[[Y,LG,BL,OR],[PK,Y,LG,BL]]
for i,(vr,cr) in enumerate(zip(V,C)):
    for j,(v,c) in enumerate(zip(vr,cr)):
        cx,cy=77+j*85,67+i*112
        o+=vnote(cx,cy,c,74,74,v,-22,25)
stage('10-for-10-vote',o)

# Choose: keep the ideas with the most votes, cross out the rest.
o=''
for i in range(2):
    for j in range(5): o+=sticky(60+j*54+tilt(2),84+i*80+tilt(2),R2.choice(NC),tilt(6),lines(),48,48)
for k,(x,y,r) in enumerate([(350,82,8),(354,122,-6),(358,162,10)]): o+=sticky(x,y,"#d5dde6",r,lines(),46,46,op=.55)
o+=f'<path d="M318 38 L390 230 M390 38 L318 230" {st(7,"#5b7fa6")} opacity=".8"/>'
stage('10-for-10-choose',o)
