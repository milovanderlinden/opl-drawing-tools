# Design the Box: the header, a product box being drawn on, with two people; the panels, the faces of the box and the
# box combined with other practices; and the four stages.
# The product box (lib.pbox) with the smartphone-device on its front; icons from Material Design Icons (the parts of these names): user, light-bulb and
# check-circle-solid; the standard pencil; our sticky notes; orange arrows at the standard widths (lib.ARROW_HD,
# ARROW_PN, ARROW_ST).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import math,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

def filled(name,x,y,w,c,f):
    """A fill-able part, w wide and centred at x y, with lines in c and filled with f."""
    return icon(name,x,y,w,c).replace('/>',f' fill="{f}"/>',1)
def box(x,y,w,h,d,**k): return pbox(x,y,w,h,d,art="icon",**k)

# Header: the box, the pencil drawing on its side, and a person on either side.
o=box(610,300,320,450,140)+pencil(1012,590,125)
o+=icon('user',505,650,180,B)+icon('user',1118,720,140,B)
header('design-the-box-illustration',o)

# Panel: the faces of the box: the front, a side with the features and the back with the benefits.
o=box(70,200,300,440,120,feat=False)
o+=f'<g filter="url(#sh)"><rect x="560" y="200" width="220" height="440" fill="#e8945c"/></g>'+''.join(f'<circle cx="600" cy="{270+k*90}" r="16" fill="#fff"/><rect x="630" y="{262+k*90}" width="{[120,90,110,100][k]}" height="16" rx="8" fill="#fff"/>' for k in range(4))
o+=f'<g filter="url(#sh)"><rect x="860" y="200" width="290" height="440" fill="{OR}"/></g>'+''.join(icon('check-circle-solid',912,280+k*100,52,G)+f'<rect x="950" y="{272+k*100}" width="{[160,130,150,120][k]}" height="16" rx="8" fill="#fff"/>' for k in range(4))
panel('design-the-box-faces',o)

# Panel: the box leads to three other practices: an impact map, a lean canvas and an event storming timeline.
o=box(70,250,240,340,100)
for k in range(3):
    y=80+k*240
    o+=arrow(452,420,_n(642-ARROW_PN/2),y+95,R,ARROW_PN)+icard(660,y,460,190,None,'')
o+=f'<circle cx="740" cy="170" r="34" fill="{R}"/>'+''.join(f'<path d="M774 170 L870 {120+j*50}" {st(6,"#9aa7b5")}/>'+sticky(900,120+j*50,(BL,Y,LG)[j],0,0,56,38)+f'<path d="M930 {120+j*50} L990 {120+j*50}" {st(5,"#9aa7b5")}/><rect x="990" y="{108+j*50}" width="90" height="24" rx="6" fill="#dfe5ec"/>' for j in range(3))
o+=f'<g transform="translate(700 335)"><rect width="380" height="150" rx="6" fill="#fff" stroke="{B}" stroke-width="5"/>'+''.join(f'<path d="M{76*j} 0 V{110 if j in (2,3) else 150}" stroke="{B}" stroke-width="4"/>' for j in (1,2,3,4))+f'<path d="M76 75 H152 M228 75 H304 M0 110 H380" stroke="{B}" stroke-width="4"/></g>'
o+=f'<path d="M690 655 H1090" {st(6,"#9aa7b5")}/>'+''.join(sticky(732+j*84,(640 if j%2 else 652),(OR if j!=3 else BL),(-3,2,-2,3,-1)[j],2,64,64) for j in range(5))
panel('design-the-box-combine',o)

# The stages.
stage('design-the-box-imagine',icon('user',110,145,130,B)+icon('light-bulb',186,62,96,B)+f'<rect x="240" y="60" width="110" height="150" rx="4" fill="none" stroke="#9aa7b5" stroke-width="6" stroke-dasharray="12 10"/>')
stage('design-the-box-design',box(130,90,120,150,55)+pencil(290,176,125,.6))
stage('design-the-box-pitch',icon('user',72,140,120,B)+box(140,92,76,108,36,star=False,feat=False)+''.join(icon('user',284+k*68,150+(k%2)*10,78,B) for k in range(2)))
o=''.join(sticky(100+(k%2)*82,90+(k//2)*82,(Y,PK,BL,LG)[k],(-4,3,-2,4)[k],(3,2,4,3)[k],NOTE,NOTE) for k in range(4))
o+=arrow(236,130,274,130,R,ARROW_ST)+sticky(324,130,Y,3,3,NOTE,NOTE)+icon('check-circle-solid',356,94,40,G)
stage('design-the-box-harvest',o)
