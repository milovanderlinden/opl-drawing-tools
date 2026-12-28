# Bytesize Architecture Sessions: the header, three people each drawing their own diagram of a system, brought
# together into one shared diagram, with a stopwatch; and the four stages. Icons from Material Design Icons (the icons of these names): user, database-solid,
# timer and triangle-flag; the stages show their time on the timer parts (timer-5, -10, -30, -2).
# The diagrams' boxes and lines are drawn here.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

P2="#5b7fa6"
# Three ways to draw the same system: a person, two boxes and a database, at places in a 1 by 1 card, and the links.
LAYOUT={'square':{'p':(.16,.2),'a':(.8,.2),'b':(.16,.8),'d':(.8,.8)},
        'triangle':{'p':(.5,.18),'a':(.2,.6),'b':(.8,.6),'d':(.5,.74)},
        'zigzag':{'a':(.2,.2),'p':(.82,.2),'b':(.45,.52),'d':(.82,.82)}}
LINKS={'square':('pa','pb','ad','bd'),'triangle':('pa','pb','ad','bd'),'zigzag':('ap','ab','bd')}
def diagram(x,y,w,h,kind,a=0,card_=True,s=None):
    """A diagram of the system on a white card x y w h, turned a degrees."""
    s=s or w/240; L=LAYOUT[kind]; pt=lambda k:(x+L[k][0]*w,y+L[k][1]*h)
    o=card(x,y,w,h,rx=8*s) if card_ else ''
    for e in LINKS[kind]:
        (x1,y1),(x2,y2)=pt(e[0]),pt(e[1])
        o+=f'<path d="M{_n(x1)} {_n(y1)} L{_n(x2)} {_n(y2)}" stroke="{P2}" stroke-width="{4*s:.1f}"/>'
    px,py=pt('p')      # the person: the user icon on a white disc with a shadow, like an icon disc
    o+=f'<g filter="url(#sh)"><circle cx="{_n(px)}" cy="{_n(py)}" r="{_n(30*s)}" fill="#fff"/></g>'+icon('user',px,py,44*s,B)
    for k in 'ab':
        bx,by=pt(k); o+=f'<rect x="{_n(bx-34*s)}" y="{_n(by-20*s)}" width="{_n(68*s)}" height="{_n(40*s)}" rx="{5*s:.1f}" fill="#8fd3f4" stroke="{B}" stroke-width="{3.5*s:.1f}"/>'
    dx,dy=pt('d')      # the database: on a white disc with a shadow, like the person
    o+=f'<g filter="url(#sh)"><circle cx="{_n(dx)}" cy="{_n(dy)}" r="{_n(30*s)}" fill="#fff"/></g>'+icon('database-solid',dx,dy,44*s,G)
    return f'<g transform="rotate({a} {_n(x+w/2)} {_n(y+h/2)})">{o}</g>'
def stopwatch(x,y,w,c=B): return f'<g filter="url(#sh)">'+icon('timer',x,y,w,c).replace('/>',' fill="#fff"/>',1)+'</g>'

# Header: alone, then together.
o=''
for i,(kind,a,c) in enumerate((('square',-3,P2),('triangle',2,B),('zigzag',-2,P2))):
    y=200+i*230
    o+=icon('user',372,y+96,112,c)
    o+=diagram(440,y,240,190,kind,a)
    o+=f'<path d="M{700} {y+95} L{858} {(y+95)*.45+520*.55:.0f}" fill="none" stroke="{R}" stroke-width="7" stroke-linecap="round" {HEAD}/>'
o+=diagram(880,352,360,330,'square',s=1.45)
o+=stopwatch(1212,328,104,B)
header('bytesize-architecture-sessions-illustration',o)

# Goal: agree on the part of the system to look at.
o=diagram(70,35,260,190,'triangle',s=1.1)
o+=f'<circle cx="124" cy="152" r="60" fill="none" stroke="{R}" stroke-width="5" stroke-dasharray="14 10"/>'
o+=f'<g filter="url(#sh)"><circle cx="330" cy="50" r="36" fill="#fff"/></g>'+icon('triangle-flag',332,50,48,R).replace('/>',' fill="#fff"/>',1)
o+=timer(360,218,5,32)                   # about 5 minutes, bottom right as in every stage
stage('bytesize-architecture-sessions-goal',o)

# Alone Together: everyone draws their own diagram.
o=''
for i,(kind,a,c) in enumerate((('square',-3,P2),('triangle',2,B),('zigzag',-2,P2))):
    o+=diagram(9+i*120,70,112,100,kind,a,s=.5)+icon('user',65+i*120,222,58,c)
o+=timer(362,220,10,30)                   # 10 minutes
stage('bytesize-architecture-sessions-alone-together',o)

# Consensus: one diagram for the whole team.
o=diagram(80,20,240,170,'square',s=1.0)
for i,c in enumerate((P2,B,P2,B)): o+=icon('user',110+i*60,232,52,c)
o+=timer(360,218,30,32)                   # 20 to 30 minutes
stage('bytesize-architecture-sessions-consensus',o)

# Summary: what was learned, on sticky notes.
o=''
# the notes in the standard size (lib.NOTE), as on the stages of An Elephant in the Room
for x,y,c,r,l in ((76,76,Y,-3,3),(160,72,PK,2,2),(244,78,LG,-2,4),(328,74,BL,3,3),(118,174,OR,-2,2),(202,178,Y,3,3),(286,172,PK,-3,4)):
    o+=sticky(x,y,c,r,l,NOTE,NOTE)
o+=timer(360,218,2,32)                   # a few minutes
stage('bytesize-architecture-sessions-summary',o)

# The example, with its words (allowed_text): a 60-minute session as coloured blocks in proportion to their minutes,
# the minutes under each block and a scale from 0 to 60 (2026-12-28).
W,H=1200,330; X0,X1=60,1134; M=(X1-X0)/60
o=allowed_text(60,68,'A 60-minute session',40,B,True,anchor="start")
t0=0
for name,mins,c,big in (('Intro',5,'#d5dde6',False),('Goal',5,Y,False),('Alone Together',10,OR,False),('Consensus',30,BL,True),
                        ('Summary',5,LG,False),('Spare',5,'#d5dde6',False)):
    x=X0+t0*M+3; w=mins*M-6; cx=x+w/2
    o+=f'<rect x="{x:.1f}" y="110" width="{w:.1f}" height="90" rx="10" fill="{c}"/>'
    o+=allowed_text(cx,165 if big else 162,name,30 if big else (16 if name=='Summary' else 20),B,True)+allowed_text(cx,243,f'{mins} min',26,B)
    t0+=mins
for m in (0,15,30,45,60):
    x=X0+m*M; o+=f'<path d="M{x:.1f} 268 V284" {st(3,"#8aa0b8")}/>'+allowed_text(x,316,str(m),22,"#5b7290")
panel('bytesize-architecture-sessions-timeline',o,W,H,white=False)
