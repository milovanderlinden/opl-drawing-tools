# An Elephant in the Room: the header, a friendly elephant behind the meeting table of Blameless Postmortem
# (lib.team_table), four people at it, a speech bubble and sticky notes; and the five
# stages. Icons from Material Design Icons (the parts of these names): user, check, shield-check, question-mark and calendar; the elephant is our own part.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

LINE=1.5*150/24     # the elephant's line width in its own 560 wide box: that of the people next to it in the header
def elephant(cx,bottom,w):
    """The elephant part, w wide, centred at cx, the end of its trunk at bottom. Its lines scale with it: at 560
    wide (the header) they are as wide as the lines of the people there."""
    h=w*440/560; return part('elephant',cx-w/2,bottom-h,w,h,B)[:-2]+f' stroke-width="{LINE:.3f}"/>'
def bubble(x,y,w,h,tail_left=True):
    t=(f'L{x+38} {y+h+26} L{x+58} {y+h}' if tail_left else f'L{x+w-38} {y+h+26} L{x+w-58} {y+h}')
    o=f'<g filter="url(#sh)"><path d="M{x+10} {y} H{x+w-10} Q{x+w} {y} {x+w} {y+10} V{y+h-10} Q{x+w} {y+h} {x+w-10} {y+h} '
    o+=(f'H{x+58} {t.split(" L",1)[0].replace("L","L",1)} ' if False else '')
    pts=f'H{x+58} L{x+38} {y+h+26} L{x+38} {y+h}' if tail_left else f'H{x+w-38} L{x+w-38} {y+h+26} L{x+w-58} {y+h}'
    o+=f'{pts} H{x+10} Q{x} {y+h} {x} {y+h-10} V{y+10} Q{x} {y} {x+10} {y}Z" fill="#fff"/></g>'
    return o+f'<path d="M{x+20} {y+h*.38:.0f} H{x+w-24}" {st(h*.13,"#9fb0c3")}/><path d="M{x+20} {y+h*.68:.0f} H{x+w*.6:.0f}" {st(h*.13,"#9fb0c3")}/>'

# Header: the elephant behind the table, above the heads of the team, who carry on with their meeting: a speech
# bubble and their sticky notes. No canvas behind it.
o=bubble(290,500,190,96,tail_left=False)   # above the person on the left, pointing at them
for i,row in enumerate(((Y,BL,PK),(OR,Y,LG))):
    for j,c in enumerate(row): o+=sticky(1090+j*80,282+i*80,c,(-3,2,-2,3,-1,2)[i*3+j],(2,3,2,3,2,2)[i*3+j],NOTE,NOTE)
o+=elephant(800,792,560)             # its ears end just above the heads, its trunk goes down behind the table
o+=team_table([(0,B),(1,"#5b7fa6"),(3,"#5b7fa6"),(4,B)])
header('elephant-in-the-room-illustration',o)

# Prepare: a checklist for a safe session, and the shield of safety.
o=card(70,30,200,206,rx=12)
for y,l in ((70,110),(118,80),(166,120),(214,80)): o+=icon('check',100,y,44,G)+f'<path d="M134 {y} H{134+l}" {st(10,"#a6b5c6")}/>'
o+=part('shield-check',252,82,104,104,B,"#8fd3f4")
stage('elephant-in-the-room-prepare',o)

# Identify: everyone writes the topics nobody talks about, one per note.
NC=[[Y,BL,PK,LG],[OR,Y,BL,PK]]; RT=[[0,3,-2,4],[-3,2,-4,1]]
o=''
for i in range(2):
    for j in range(4):
        x,y=76+j*84,76+i*102
        o+=sticky(x,y,NC[i][j],RT[i][j],0,NOTE,NOTE)+f'<g transform="rotate({RT[i][j]} {x} {y})">'+qmark(x,y-6,.5,"#5b7fa6")+'</g>'
stage('elephant-in-the-room-identify',o)

# Prioritise: dot votes, the topic with the most votes chosen.
V=[[1,4,0,2],[0,1,3,0]]
o=''
for i in range(2):
    for j in range(4):
        x,y=76+j*84,76+i*102; c=NC[i][j]
        o+=sticky(x,y,c,0,0,NOTE,NOTE)+votes(x-24,y+24,V[i][j],6,15)
o+=f'<rect x="{76+84-46}" y="{76-46}" width="92" height="92" rx="8" fill="none" stroke="{R}" stroke-width="5"/>'
stage('elephant-in-the-room-prioritise',o)

# Discuss: the elephant out in the open, between two people talking.
o=elephant(200,200,150)+icon('user',70,196,110,B)+icon('user',330,196,110,"#5b7fa6")
o+=bubble(18,40,104,52)+bubble(278,40,104,52,tail_left=False)
stage('elephant-in-the-room-discuss',o)

# Act: agreed actions, and a date to come back to them.
o='<g transform="rotate(-3 170 150)">'+card(60,50,230,196,rx=12)+f'<path d="M72 50 H278 Q290 50 290 62 V94 H60 V62 Q60 50 72 50Z" fill="#ee6725"/>'
for y,l in ((132,128),(172,96),(212,118)): o+=icon('check',92,y,44,G)+f'<path d="M126 {y} H{126+l}" {st(10,"#a6b5c6")}/>'
o+='</g>'+f'<g filter="url(#sh)"><circle cx="318" cy="196" r="52" fill="#fff"/></g>'+icon('calendar',318,196,70,B)
stage('elephant-in-the-room-act',o)
