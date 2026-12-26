# Empathy Mapping: the header, a head in profile with a heart and a star inside, among sticky notes; an empathy
# map with the symbols of the printable AEIOU empathy map; and the stages Go big, Sticky notes, Colours, A face and A name.
# Icons from Material Design Icons (the parts of these names): city, multi-bubble, cube, group, running, triangle-flag, flash,
# heart-solid, star-solid, emoji-quite and label; the head is svg/parts/head-profile.svg, the MDI head
# icon; the pencil is lib.pencil.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

def head(cx,cy,w,c=B):
    """The head in profile, facing right, w wide, with the middle of the head (11 10 of the icon's 24) at cx cy."""
    u=w/24; return part('head-profile',cx-11*u,cy-10*u,w,w,c,'#fff')
def inside(cx,cy,w,left,right,line="#c7d3df"):
    """A line down the middle of the head at cx cy (w the head's width), with left and right drawn on either side."""
    u=w/24
    return f'<path d="M{_n(cx+.5*u)} {_n(cy-6.5*u)} V{_n(cy+7*u)}" stroke="{line}" stroke-width="{_n(u*.35)}" stroke-linecap="round"/>'+left+right

# Header: the head, a heart (what they feel) and a star (what they hope for), and sticky notes around it.
HW=520; hx,hy=780,500; u=HW/24
o=head(hx,hy,HW)+inside(hx,hy,HW,icon('heart-solid',hx-3.4*u,hy,4.6*u,R),icon('star-solid',hx+4*u,hy,4.6*u,Y))
for x,y,c,r in ((470,250,Y,-6),(1110,250,BL,5),(450,720,PK,4),(1130,720,LG,-4),(566,212,OR,3),(1010,196,PK,-3)):
    o+=sticky(x,y,c,r,2,NOTE,NOTE)
header('empathy-mapping-illustration',o)

# The empathy map, with the symbols of the printable AEIOU empathy map (pages/nt_aeiou-empathy-map.py): environment
# (city) at the top, interactions (multi-bubble) and objects (cube) on the right, users (group) at the bottom and
# activities (running) on the left; pains (flash) and the goal (triangle-flag) inside the head.
L="#5b7fa6"
o=f'<rect x="40" y="40" width="1120" height="720" rx="10" fill="#fff" stroke="{B}" stroke-width="6"/>'
o+=f'<path d="M40 40 L470 300 M1160 40 L730 300 M40 760 L470 520 M1160 760 L730 520 M890 400 H1160" stroke="{L}" stroke-width="4"/>'
CW=440; cx,cy=600,410; u=CW/24
o+=head(cx,cy,CW)+inside(cx,cy,CW,icon('flash',cx-3.4*u,cy,4.4*u,R).replace('/>',f' fill="{R}"/>',1),
                         icon('triangle-flag',cx+4*u,cy,4.4*u,B).replace('/>',f' fill="{G}"/>',1))
o+=icon('city',600,110,100,B)+icon('multi-bubble',1050,290,100,B)+icon('cube',1050,530,100,B)
o+=icon('group',470,690,100,B)+icon('running',150,330,100,B)
# Sticky notes in each area, as a team fills the map in.
for x,y,c,r in ((440,110,Y,-4),(760,110,LG,4),(130,470,PK,3),(250,420,Y,-5),(950,270,BL,4),(1100,190,Y,-3),
                (950,500,PK,-4),(1100,650,LG,3),(620,700,OR,3),(740,690,Y,-4)):
    o+=sticky(x,y,c,r,2,NOTE,NOTE)
panel('empathy-mapping-canvas',o)

# The stages.
stage('empathy-mapping-paper',card(80,40,200,180,rx=6)+head(182,132,130)+pencil(314,214,115,.55))
stage('empathy-mapping-notes',head(200,130,150)+''.join(sticky(x,y,Y,r,2,NOTE*.8,NOTE*.8) for x,y,r in ((80,60,-5),(320,60,4),(80,200,3),(320,200,-4))))
stage('empathy-mapping-colours',''.join(sticky(76+k*62,130,c,(k*5)%9-4,2,NOTE*.75,NOTE*.75) for k,c in enumerate((Y,PK,BL,LG,OR))))
stage('empathy-mapping-face',icon('emoji-quite',200,130,190,B).replace('/>',' fill="#fff"/>',1))
stage('empathy-mapping-name',head(150,120,140)+icon('label',292,186,120,B).replace('/>',f' fill="{OR}"/>',1))
