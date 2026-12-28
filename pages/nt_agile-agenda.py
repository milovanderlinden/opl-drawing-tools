# Agile Agenda: the header, an agenda for one day on our board: time runs from left to right in hour columns (bars,
# not numbers), with two tracks as rows. Each session is one of our stickies with its owner's face on its top edge
# (the MDI faces emoji, emoji-satisfied, emoji-grin, emoji-grin-wide and emoji-smile-small), lunch (food) between the
# tracks, a clock (clock), and one sticky moved from its slot to a later one, with a dotted arc.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

import random
rnd=random.Random(4)
BX,BY,BW,BH=240,200,1120,600            # our board
C0,CW,NW=430,130,104                    # the first hour column's centre, the column width, a sticky's width
ROWS=(430,640)                          # the centres of the two tracks
FACES=['emoji','emoji-satisfied','emoji-grin','emoji-grin-wide','emoji-smile-small']
def col(k): return C0+k*CW
def session(x,y,c,face,a=None):
    """One of our stickies at x y with its owner's face on its top edge."""
    a=rnd.uniform(-4,4) if a is None else a
    return (f'<g transform="rotate({_n(a)} {_n(x)} {_n(y)})">'+sticky(x,y,c,0,rnd.choice((2,3)),NW)
            +icon(FACES[face],x,y-NW*.42,44,B).replace('/>',' fill="#fff"/>',1)+'</g>')

o=card(BX,BY,BW,BH,rx=20)
o+=f'<path d="M290 252 H600" {st(14,"#3b5f8a")}/>'                                   # the title, as a bar
o+=icon('clock',1300,252,64,B).replace('/>',' fill="#fff"/>',1)
o+=f'<path d="M280 296 H1320" {st(4,"#5b7fa6")}/>'                                   # under the title row
for k in range(7): o+=f'<path d="M{col(k)-20} 326 H{col(k)+20}" {st(9,"#9fb0c3")}/>'  # the hours
o+=f'<path d="M280 535 H1320" stroke="#e3e9f0" stroke-width="3"/>'                    # between the tracks
for y in ROWS: o+=f'<path d="M290 {y} H330" {st(9,"#9fb0c3")}/>'                     # the tracks
o+=icon('food',col(3),535,70,"#8aa0b8")                                               # lunch, for everyone
for k,c,f in ((0,PK,0),(1,Y,1),(2,PK,2),(4,LG,3),(5,PK,4),(6,OR,0)): o+=session(col(k),ROWS[0],c,f)
for k,c,f in ((0,BL,1),(2,BL,4),(4,Y,2)): o+=session(col(k),ROWS[1],c,f)
# the empty slot the green sticky came from, and the sticky in its new place, a little turned
nh=NW*.84
o+=f'<rect x="{_n(col(1)-NW/2)}" y="{_n(ROWS[1]-nh/2)}" width="{NW}" height="{_n(nh)}" rx="6" fill="none" stroke="{R}" stroke-width="3" stroke-dasharray="9 7"/>'
o+=f'<path d="M{col(1)} {_n(ROWS[1]+nh/2+12)} Q{(col(1)+col(5))/2} 790 {col(5)} {_n(ROWS[1]+nh/2+16)}" fill="none" stroke="{R}" stroke-width="6" stroke-dasharray="1 13" stroke-linecap="round"/>'
o+=session(col(5),ROWS[1],LG,3,a=-6)
header('agile-agenda-illustration',o)

# The example, with its words (allowed_text): the agenda of day 1 on our card, hours down the side, the business and
# technical tracks as columns, each session a coloured block with its name and host (2026-12-28).
IT='font-family="DejaVu Sans" font-style="italic"'
W,H=1500,1440; TOP=230; HR=140; XL=190; XM=805; XR=1430
o=card(40,40,1420,1360,rx=22)+allowed_text(750,128,'Agenda · day 1',54,B,True)
o+=allowed_text((XL+XM)/2,200,'Business track',30,R,True)+allowed_text((XM+XR)/2,200,'Technical track',30,R,True)
o+=f'<path d="M70 220 H{XR}" stroke="#5b7290" stroke-width="4"/>'+f'<path d="M{XL} 160 V1370 M{XM} 160 V1370" stroke="#5b7290" stroke-width="4"/>'
for k in range(8):
    y=TOP+k*HR
    if k: o+=f'<path d="M{XL+12} {y} H{XR}" stroke="#e3e9f0" stroke-width="2"/>'
    o+=allowed_text(118,y+52,f'{9+k}:00',38,B)
def block(track,start,hours,c,name,host=None):
    x0=(XL if track==0 else XM)+24; x1=(XM if track==0 else XR)-24; y0=TOP+start*HR+14; h=hours*HR-28
    o=card(x0,y0,x1-x0,h,c,rx=6)+allowed_text(x0+22,y0+46,name,31,B,anchor="start")
    if host: o+=allowed_text(x1-20,y0+h-18,'– '+host,25,B,anchor="end",font=IT)
    return o
for track,start,hours,c,name,host in ((0,0,1,Y,'Breakfast and safety briefing','Everyone'),(0,1,1,PK,'Way of working','Anna'),
        (0,2,1,PK,'Business process outline','Justin'),(0,3,1,Y,'Lunch',None),(0,4,1,PK,'Business process details','Helen'),
        (0,6,1,PK,'Introduce the screen flow','Brid'),(0,7,1,Y,'End of the day',None),
        (1,.45,1,PK,'Kick-off','Jeremy'),(1,2,1,BL,'Technical discovery','Bilal'),(1,4,1,BL,'Logistics for weeks 2 to 4','Anna')):
    o+=block(track,start,hours,c,name,host)
panel('agile-agenda-example',o,W,H,white=False)
