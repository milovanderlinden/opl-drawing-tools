# Action Steps: the header, footprints walking to an action-step card with notes on its edges.
# The footprints are the foot-print part from Material Design Icons, left and right in turn, all in dark blue.
# The card is our card with its shadow, slightly turned, with an orange top bar and four rows: who, what, when and
# with, as the MDI icons account, clipboard-text, calendar and account-group, each with a line to write on.
# Our sticky notes (100:84) lie on its top and bottom edges.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

import math
(SX,SY),(EX,EY),N,FW,SIDE=(300,745),(760,450),6,96,30   # first and last step, steps, foot width, half the stride width
L=math.hypot(EX-SX,EY-SY); ux,uy=(EX-SX)/L,(EY-SY)/L
TILT=20
ANG=math.degrees(math.atan2(ux,-uy))                    # the foot points up: turn it to the walking direction
o=''
for k in range(N):
    t=k/(N-1); side=-1 if k%2==0 else 1                  # left foot first, on the left of the walking direction
    x=SX+(EX-SX)*t+side*uy*SIDE; y=SY+(EY-SY)*t-side*ux*SIDE
    # The icon's foot leans TILT degrees clockwise; the mirrored right foot leans the other way.
    flip,rot=(' scale(-1 1)',ANG+TILT) if side<0 else ('',ANG-TILT)   # every foot mirrored from the first version
    o+=(f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.1f}){flip}">'
        +icon('foot-print',0,0,FW,B)+'</g>')

def action_card(x,y,s):
    """The action card, as one group: its box 600*s by 540*s with the top left corner at x y (the size of the earlier
    picture), the card 520*s by 470*s in it, turned 3 degrees, with our shadow, an orange top bar and four rows."""
    w,h=520*s,470*s; cx,cy=x+300*s,y+270*s; x0,y0=cx-w/2,cy-h/2; bar=82*s; rx=16*s
    o=f'<g transform="rotate(3 {_n(cx)} {_n(cy)})">'+card(_n(x0),_n(y0),_n(w),_n(h),'#fff',_n(rx))
    o+=(f'<path d="M{_n(x0)} {_n(y0+bar)} V{_n(y0+rx)} A{_n(rx)} {_n(rx)} 0 0 1 {_n(x0+rx)} {_n(y0)} H{_n(x0+w-rx)} '
        f'A{_n(rx)} {_n(rx)} 0 0 1 {_n(x0+w)} {_n(y0+rx)} V{_n(y0+bar)} Z" fill="{R}"/>'
        f'<rect x="{_n(x0+44*s)}" y="{_n(y0+29*s)}" width="{_n(260*s)}" height="{_n(24*s)}" rx="{_n(12*s)}" fill="#ffe6d6"/>')
    for k,(name,bw) in enumerate((('account',180),('clipboard-text',165),('calendar',265),('account-group',190))):
        ry=y0+(150+k*86)*s
        o+=icon(name,x0+84*s,ry,54*s,B)
        o+=f'<rect x="{_n(x0+180*s)}" y="{_n(ry-10*s)}" width="{_n(bw*s)}" height="{_n(20*s)}" rx="{_n(10*s)}" fill="#b3c2d3"/>'
        o+=f'<path d="M{_n(x0+180*s)} {_n(ry+26*s)} H{_n(x0+w-40*s)}" {st(max(1,2.5*s),"#e3e9ef")}/>'
    return o+'</g>'
o+=action_card(800,230,1)
# The notes lie on top of the card's top and bottom edges.
import random
rnd=random.Random(7)                                    # the notes are placed and turned at random, the same each run
for cx,cy,c,r in [(1060,250,Y,-9),(1196,268,BL,6),(1318,254,PK,-4),(996,748,LG,11),(1136,766,OR,-7)]:
    o+=sticky(cx+rnd.uniform(-14,14),cy+rnd.uniform(-14,14),c,r+rnd.uniform(-4,4),rnd.choice((2,3,4)),86,86*.84)
header('action-steps-illustration',o)

# The four stages, in the stage size: icons from Material Design Icons (user, chat-bubble, chat-bubble-empty,
# chat-bubble-question), lib.pencil, our sticky notes, and the action card from the header, smaller.
SOFT="#5d7a99"
# 1 Talk: three people, two of them talking.
o=''.join(icon('user',x,y,84) for x,y in ((90,182),(200,170),(310,182)))
o+=f'<g filter="url(#sh)">{icon("chat-bubble",96,70,76)}</g>'+f'<g filter="url(#sh)"><g transform="translate(608 0) scale(-1 1)">{icon("chat-bubble-empty",304,70,76)}</g></g>'
stage('action-steps-talk',o)
# 2 Write: the action card, and the pencil writing on it.
stage('action-steps-write',action_card(78,24,.4)+pencil(292,200,135,.5))
# 3 Read: one person reads the card out, another asks a question.
o=icon('user',90,184,92)+f'<g filter="url(#sh)">{icon("chat-bubble",96,64,72)}</g>'+action_card(150,70,.2)
o+=icon('user',322,190,80,SOFT)+f'<g filter="url(#sh)">{icon("chat-bubble-question",330,82,60,SOFT)}</g>'
stage('action-steps-read',o)
# 4 Review: two groups of sticky notes, each with its dot votes.
o=''
for x0,c,n,votes in ((22,Y,6,2),(214,BL,5,5)):
    o+=f'<rect x="{x0}" y="22" width="164" height="132" rx="10" fill="none" stroke="#9aa7b5" stroke-width="3" stroke-dasharray="9 7"/>'
    for j in range(n):
        o+=sticky(x0+34+(j%3)*48+rnd.uniform(-5,5),58+(j//3)*58+rnd.uniform(-5,5),c,rnd.uniform(-10,10),rnd.choice((2,3,4)),44,44)
    o+=''.join(f'<circle cx="{x0+82+(v-(votes-1)/2)*26:.0f}" cy="206" r="11" fill="{R}"/>' for v in range(votes))
stage('action-steps-review',o)

# The example card, with its words (allowed_text): our card slightly turned, the orange bar, and the four rows (2026-12-28).
ROWS=[("Who","Priya"),("What","Present the current-state summary to the ops team"),
      ("When","Wednesday 4 March, 9:00, in the ops huddle"),("With","Ian, who reviews the slides with me on Monday")]
o='<g transform="rotate(-2 600 420)">'+card(170,90,860,640,rx=16)
o+=f'<path d="M170 106 Q170 90 186 90 H1014 Q1030 90 1030 106 V200 H170Z" fill="{R}"/>'+allowed_text(220,163,'My action step',44,'#fff',True,anchor="start")
for k,(a,b) in enumerate(ROWS):
    y=200+k*130
    if k: o+=f'<path d="M220 {y} H980" stroke="#dae0e4" stroke-width="2"/>'
    o+=allowed_text(220,y+76,a,34,R,True,anchor="start")+allowed_lines(370,y+66,wrap(b,600,32),32,B,anchor="start")
panel('action-steps-example-card',o+'</g>',1200,800,white=False)
