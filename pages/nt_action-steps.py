# Action Steps: the header, footprints walking to an action-step card with notes on its edges.
# The footprints are the foot-print part from Material Design Icons, left and right in turn, all in dark blue.
# The card comes from the earlier image (svg/raster/action-steps-illustration-card.webp, the card alone,
# and -shadow.webp, its shadow); the notes are drawn again in the standard size, on top of the card.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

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
o+='<image href="raster/action-steps-illustration-shadow.webp" x="780" y="180" width="640" height="660"/>'
o+='<image href="raster/action-steps-illustration-card.webp" x="800" y="230" width="600" height="540"/>'
# The notes lie on top of the card's top and bottom edges.
import random
rnd=random.Random(7)                                    # the notes are placed and turned at random, the same each run
for cx,cy,c,r in [(1060,250,Y,-9),(1196,268,BL,6),(1318,254,PK,-4),(996,748,LG,11),(1136,766,OR,-7)]:
    o+=sticky(cx+rnd.uniform(-14,14),cy+rnd.uniform(-14,14),c,r+rnd.uniform(-4,4),rnd.choice((2,3,4)),NOTE,NOTE)
header('action-steps-illustration',o)

# The four stages, in the stage size: icons from Material Design Icons (user, chat-bubble, chat-bubble-empty,
# chat-bubble-question), lib.pencil, our sticky notes, and the action card from the header, smaller.
def action_card(x,y,s):
    """The header's action card (with its shadow), its top left corner at x y, s times its size in the header."""
    return (f'<image href="raster/action-steps-illustration-shadow.webp" x="{x-20*s:.1f}" y="{y-50*s:.1f}" width="{640*s:.1f}" height="{660*s:.1f}"/>'
            f'<image href="raster/action-steps-illustration-card.webp" x="{x:.1f}" y="{y:.1f}" width="{600*s:.1f}" height="{540*s:.1f}"/>')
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
