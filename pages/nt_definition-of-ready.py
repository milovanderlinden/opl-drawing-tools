# Definition of Ready: the header, a backlog item goes through the Definition of Ready to the team, who start on it; the
# panels, a board with the Definition of Ready and the Definition of Done between its columns, and INVEST; and the
# four stages.
# Icons from Material Design Icons (the parts of these names): clipboard-check, check-circle-solid, user, thumbs-up, apple-swift, chat-bubble-empty, star-fill (the star, to take a fill), calculator,
# compress, community and flask. Our sticky notes; orange arrows at the standard widths (lib.ARROW_HD, ARROW_PN, ARROW_ST).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import math,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

PN=NOTE*2   # a sticky note in a panel (1200 by 800): twice the standard size
def filled(name,x,y,w,c,f):
    """A fill-able part, w wide and centred at x y, with lines in c and filled with f."""
    return icon(name,x,y,w,c).replace('/>',f' fill="{f}"/>',1)

# Header: a yellow backlog item, the Definition of Ready, and the team who start on it.
o=sticky(510,500,Y,-4,3,140,140)+arrow(592,500,662,500,R,ARROW_HD)
o+=icon('clipboard-check',780,500,270,B)+arrow(905,500,958,500,R,ARROW_HD)
o+=icon('community',1072,530,212,B)+sticky(1072,380,Y,4,3,140,140)+icon('check-circle-solid',1130,318,64,G)
header('definition-of-ready-illustration',o)

# Panel: a board with three columns; the Definition of Ready stands between the first two, the Definition of Done
# between the last two, each with an arrow below it.
o=''
for k,(ns,x) in enumerate((((Y,PK,BL),50),((OR,LG),450),((LG,BL),850))):
    o+=card(x,110,300,580)+f'<rect x="{x+60}" y="136" width="180" height="18" rx="9" fill="#c7d3df"/>'
    o+=''.join(sticky(x+150,260+j*160,c,(-2,2,-1)[j],(3,2,4)[j],PN,PN) for j,c in enumerate(ns))
for x in (400,800):
    o+=icon('clipboard-check',x,330,96,B)+arrow(x-50,740,x+40,740,R,ARROW_PN)
panel('definition-of-ready-flow',o)

# Panel: INVEST, one card per letter: independent, negotiable, valuable, estimable, small and testable.
CARDS=((BL,icon('apple-swift',0,0,180,B)),(G,filled('chat-bubble-empty',0,0,180,B,"#fff")),(Y,filled('star-fill',0,0,180,B,Y)),
       (OR,icon('calculator',0,0,180,B)),(PK,icon('compress',0,0,180,B)),
       (LG,filled('flask',0,0,180,B,G)))
o=''
for i,(c,ic) in enumerate(CARDS):
    x=50+(i%3)*375; y=50+(i//3)*360
    o+=icard(x,y,345,330,c,f'<g transform="translate({x+172} {y+180})">{ic}</g>')
panel('definition-of-ready-invest',o)

# The stages.
o=''.join(sticky(120+(k%3)*82,92+(k//3)*82,(Y,PK,BL,LG,OR,Y)[k],(-4,3,-2,4,-3,2)[k],(3,2,4,2,3,4)[k],NOTE,NOTE) for k in range(6))
stage('definition-of-ready-brainstorm',o)
stage('definition-of-ready-agree',''.join(icon('thumbs-up',90+k*110,130,110,B) for k in range(3)))
stage('definition-of-ready-refine',sticky(110,130,Y,-4,3,NOTE*1.3,NOTE*1.3)+arrow(172,130,206,130,R,ARROW_ST)+icon('clipboard-check',288,130,170,B))
stage('definition-of-ready-revisit',icon('clipboard-check',200,132,120,B)+cycle_arrow(200,132,98,-40,-90))
