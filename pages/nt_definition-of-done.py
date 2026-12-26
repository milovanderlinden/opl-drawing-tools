# Definition of Done: the header, a work item goes through the Definition of Done and comes out done; the panels,
# acceptance criteria per item against one Definition of Done, and the team making it together; and the four stages.
# Icons from Material Design Icons (the parts of these names): clipboard-check, check-circle-solid, user, thumbs-up and thumbs-down. Our sticky notes; orange
# arrows at the standard widths (lib.ARROW_HD, ARROW_PN, ARROW_ST).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import math,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

PN=NOTE*2   # a sticky note in a panel (1200 by 800): twice the standard size

# Header: an orange work item, the Definition of Done, and the item done: green, with a tick.
o=sticky(510,500,OR,-4,3,140,140)+arrow(592,500,662,500,R,ARROW_HD)
o+=icon('clipboard-check',790,500,300,B)+arrow(935,500,1005,500,R,ARROW_HD)
o+=sticky(1090,500,LG,4,3,140,140)+icon('check-circle-solid',1140,440,64,G)
header('definition-of-done-illustration',o)

# Panel: each item has its own acceptance criteria (the dots); all of them meet the same Definition of Done.
o=''
for k,c in enumerate((Y,PK,BL)):
    y=170+k*230
    o+=sticky(170,y,c,(-3,2,-2)[k],2,PN,PN)+''.join(f'<circle cx="{_n(126+j*26)}" cy="{y+48}" r="9" fill="#fff"/>' for j in range(k+2))
    o+=arrow(262,y,452,400+(k-1)*60,R,ARROW_PN)
o+=icon('clipboard-check',600,400,300,B)+arrow(760,400,870,400,R,ARROW_PN)+icon('check-circle-solid',1010,400,190,G)
panel('definition-of-done-vs-acceptance-criteria',o)

# Panel: the team makes it together, on a sheet of criteria; three agree, one does not yet.
o=card(330,90,540,620)
for k,c in enumerate((Y,PK,BL,LG,OR,Y)):
    o+=sticky(480+(k%2)*240,190+(k//2)*200,c,(k%3)-1,(3,2,4,2,3,4)[k],PN,PN)
for k,(x,up) in enumerate(((120,True),(240,True),(960,True),(1080,False))):
    o+=icon('user',x,560,140,B)+icon('thumbs-up' if up else 'thumbs-down',x,400,100,B)
panel('definition-of-done-create',o)

# The stages.
o=''.join(sticky(120+(k%3)*82,92+(k//3)*82,(Y,PK,BL,LG,OR,Y)[k],(-4,3,-2,4,-3,2)[k],(3,2,4,2,3,4)[k],NOTE,NOTE) for k in range(6))
stage('definition-of-done-brainstorm',o)
stage('definition-of-done-agree',''.join(icon('thumbs-up',90+k*110,130,110,B) for k in range(3)))
stage('definition-of-done-visible',icon('clipboard-check',200,130,190,B))
stage('definition-of-done-revisit',icon('clipboard-check',200,132,120,B)+cycle_arrow(200,132,98,-40,-90))
