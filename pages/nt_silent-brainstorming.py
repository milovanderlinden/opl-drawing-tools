# Silent Brainstorming: the header, the team at the meeting table of Blameless Postmortem (lib.team_table), each
# with their own pile of sticky notes, a crossed-out speech bubble (nobody talks) and a timer; the stages Set the
# question, Hand out notes, Write in silence, Go for quantity and Put them up; and the panel of next steps.
# Icons from Material Design Icons (the parts of these names): user, group, chat-bubble-xmark, chat-bubble, question-mark, edit-pencil (lib.pencil) and timer-5.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,random
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

NC=[Y,PK,LG,BL,OR]
def hush(x,y,w,fill="#fff"):
    """Nobody talks: the chat-bubble-xmark, w wide, centred at x y, the bubble filled white."""
    return icon('chat-bubble-xmark',x,y,w,B).replace('/>',f' fill="{fill}"/>',1)
def pile(x,y,seed,n=3,size=NOTE):
    """A person's own pile of sticky notes, centred at x y."""
    rnd=random.Random(seed); o=''
    for k in range(n):
        o+=sticky(x+(k-(n-1)/2)*size*.28+rnd.uniform(-4,4),y-(k-(n-1)/2)*size*.12,NC[(seed+k)%5],rnd.choice((-8,-4,4,8)),rnd.choice((2,3)),size,size)
    return o

# Header: five people write in silence, each with their own pile of notes above them; a speech bubble with a cross
# and a five-minute timer above.
o=hush(800,330,150)+timer(1118,232,5,62)   # the timer in the top right corner of the safe zone (x 420–1180, y 170–830)
for k,x in enumerate(SEATS): o+=pile(x,560,k+1)
o+=team_table(list(enumerate((B,"#5b7fa6","#dea200","#5b7fa6",B))))
header('silent-brainstorming-illustration',o)

# Set the question: a card with the question.
o=card(70,60,260,140,rx=14)+icon('question-mark',140,130,96,B)
for k,l in enumerate((110,80,100)): o+=f'<path d="M196 {100+k*30} H{196+l}" {st(12,"#c7d3df")}/>'
stage('silent-brainstorming-question',o)

# Hand out notes: a pad of notes and a pencil.
o=''.join(sticky(140+k*22,140-k*10,NC[k],0,0,130,130) for k in range(3))
o+=pencil(276,214,115,.6)
stage('silent-brainstorming-materials',o)

# Write in silence: a person writes notes, nobody talks, the timer runs.
o=icon('user',120,110,110,B)+pile(150,208,5,3,56)
o+=hush(290,80,84)+timer(330,200,5,40)
stage('silent-brainstorming-write',o)

# Go for quantity: many notes.
rnd=random.Random(4)
o=''.join(sticky(68+(k%6)*53,58+(k//6)*72,NC[k%5],rnd.choice((-5,-3,3,5)),rnd.choice((2,3)),48,48) for k in range(18))
stage('silent-brainstorming-quantity',o)

# Put them up: the notes on a wall, and a person who stands next to it.
o=card(50,24,270,206,rx=12)
o+=''.join(sticky(84+(k%5)*50,62+(k//5)*64,NC[k%5],(-3,2,-2,3)[k%4],2,42,42) for k in range(15))
o+=icon('user',356,180,80,B)
stage('silent-brainstorming-share',o)

# Panel: next steps. The notes grouped in three dashed circles, voting dots above each, and the group talking again.
o=''
rnd=random.Random(9)
for g,gx in enumerate((250,600,950)):
    o+=f'<ellipse cx="{gx}" cy="300" rx="150" ry="140" fill="none" stroke="{B}" stroke-width="5" stroke-dasharray="14 10"/>'
    for k in range(4): o+=sticky(gx-52+(k%2)*104,248+(k//2)*104,NC[g],rnd.choice((-4,-2,2,4)),3,90,90)
    n=[5,2,3][g]; o+=votes(gx-(min(n,5)-1)*15,140,n,r=12,gap=30,per=5)
o+=icon('group',600,640,200,B)+icon('chat-bubble',800,560,110,B).replace('/>',' fill="#fff"/>',1)+icon('chat-bubble',400,580,90,B).replace('/>',' fill="#fff"/>',1)
panel('silent-brainstorming-next',o)
