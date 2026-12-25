# Minimum Viable Product: the header, a skateboard, a scooter, a bicycle, a motorcycle and a car in a row, each usable, with a face
# above each that smiles wider at every step; the panel where minimum and viable overlap; and the stages Objectives,
# Problems, Choose, Plan and Feedback.
# Icons from Iconoir: skateboard, bicycle, motorcycle, car, emoji, emoji-satisfied, square, square-dashed, view-grid, xmark-circle-solid,
# check-circle-solid, triangle-flag, user, question-mark and chat-bubble-empty. Made from Iconoir's emoji:
# emoji-smile-small, emoji-grin and emoji-grin-wide; skateboard-low is the skateboard with its board lower; the kick-scooter is our own part in the same lines.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

RD="#d6334a"
def filled(name,x,y,w,c,f):
    """A fill-able Iconoir part, w wide and centred at x y, with lines in c and filled with f."""
    return icon(name,x,y,w,c).replace('/>',f' fill="{f}"/>',1)
FACES=('emoji-smile-small','emoji','emoji-satisfied','emoji-grin','emoji-grin-wide')   # from a small smile to a wide open grin
def face(k,x,y,w): return filled(FACES[k],x,y,w,B,Y)
def stand(name,x,ground,w,bottom,c=B):
    """A vehicle, w wide and centred at x, with its wheels (at bottom of its 24 grid) on the ground."""
    return icon(name,x,ground-(bottom-12)/24*w,w,c)

# Header: a product grows step by step, each version usable, each with a happier user.
GROUND=660
o=f'<path d="M440 {GROUND} H1160" {st(6,"#c7d3df")}/>'
xs=(490,645,800,955,1110)
# name, the bottom of the wheels on the 24 grid, width, and whether it is mirrored (the bicycle faces the other way)
VEHICLES=(('skateboard-low',16.75,108,0),('kick-scooter',21.25,124,0),('bicycle',19.75,122,1),('motorcycle',19.75,145,0),('car',21.75,145,0))
for k,(name,bottom,w,flip) in enumerate(VEHICLES):
    x=xs[k]; v=stand(name,x,GROUND,w,bottom)
    o+=(f'<g transform="translate({2*x} 0) scale(-1 1)">{v}</g>' if flip else v)+face(k,x,420,96)
    if k<4: o+=big_arrow(x+56,420,xs[k+1]-54,420,R,12,24,18)
header('minimum-viable-product-illustration',o)

# The panel: minimum and viable overlap.
o=f'<circle cx="480" cy="400" r="250" fill="#fde2e2" stroke="{RD}" stroke-width="10"/><circle cx="720" cy="400" r="250" fill="#dff3d8" stroke="{G}" stroke-width="10"/>'
o+=f'<path d="M600 181 A250 250 0 0 1 600 619 A250 250 0 0 1 600 181Z" fill="{Y}"/>'
o+=icon('square-dashed',355,400,170,B)+icon('xmark-circle-solid',430,325,80,P)
o+=icon('view-grid',850,400,230,B)
o+=filled('square',600,370,140,B,"#fff")+icon('check-circle-solid',600,500,90,G)
panel('minimum-viable-product-overlap',o)

# The stages.
SX,SY,SW=160,130,150   # the main icon of Objectives, Problems and Feedback: the same size, in the same place
stage('minimum-viable-product-objectives',filled('triangle-flag',SX,SY,SW,B,"none"))
stage('minimum-viable-product-problems',icon('user',SX,SY,SW,B)+icon('question-mark',268,78,90,B))
NOTES=(Y,PK,LG,BL)
o=''.join(sticky(90+(k%2)*84,88+(k//2)*84,NOTES[k],(-4,3,-2,4)[k],(3,2,4,3)[k],NOTE,NOTE) for k in range(4))
o+=big_arrow(230,130,290,130,R,14,30,22)+sticky(330,130,LG,3,2,NOTE,NOTE)
stage('minimum-viable-product-choose',o)
# Plan: a board with three columns, the work as our sticky notes: two to do, one in progress, none done yet.
o=card(50,14,300,232,"#fff",14)+''.join(f'<rect x="{_n(70+k*100)}" y="32" width="60" height="12" rx="6" fill="#c7d3df"/>' for k in range(3))
o+=''.join(f'<path d="M{150+k*100} 26 V232" {st(4,"#c7d3df")}/>' for k in range(2))
o+=sticky(100,100,Y,-3,3,NOTE,NOTE)+sticky(100,184,PK,2,2,NOTE,NOTE)+sticky(200,100,LG,3,4,NOTE,NOTE)
stage('minimum-viable-product-plan',o)
def cycle(cx,cy,r,a0,a1,c=R,w=14,hl=30,hw=22):
    """A circular arrow in the style of big_arrow, clockwise from angle a0 to its tip at angle a1 (degrees, 0 = right):
    a round-ended shaft w wide along the circle and a solid head hl long and 2*hw wide, with a soft shadow."""
    P=lambda a:(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))
    ah=math.degrees(hl/r); ab=a1-ah; ae=a1-math.degrees((hl-8)/r)          # the head's base, and where the shaft ends
    (bx,by),(ex,ey),(tx,ty)=P(ab),P(ae),P(a1); nx,ny=math.cos(math.radians(ab)),math.sin(math.radians(ab))
    shaft=f'M{_n(P(a0)[0])} {_n(P(a0)[1])} A{r} {r} 0 {int((ae-a0)%360>180)} 1 {_n(ex)} {_n(ey)}'
    head=f'M{_n(bx+hw*nx)} {_n(by+hw*ny)} L{_n(tx)} {_n(ty)} L{_n(bx-hw*nx)} {_n(by-hw*ny)}Z'
    return (f'<g filter="url(#sh)"><path d="{shaft}" {st(w,c)}/>'
            f'<path d="{head}" fill="{c}" stroke="{c}" stroke-width="10" stroke-linejoin="round"/></g>')
o=cycle(SX,SY+4,94,-30,-75)+icon('skateboard-low',SX,SY,SW,B)
o+=filled('chat-bubble-empty',330,82,104,B,"#fff")+face(2,330,82,50)
stage('minimum-viable-product-feedback',o)
