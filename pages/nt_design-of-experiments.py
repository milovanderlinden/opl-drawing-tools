# Design of Experiments: the header, a hypothesis page leading to test tubes and a flask, and on to a pass; the
# Build-Measure-Learn loop; the experiment card; the three kinds of result; and the stages Hypothesis, Design, Run and
# Learn.
# Icons from Material Design Icons (the parts of these names): page, light-bulb, test-tube, flask, settings, graph-up, refresh, clock, triangle-flag,
# warning-triangle, check-circle-solid, xmark-circle-solid and help-circle-solid; the pencil is lib.pencil.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

def filled(name,x,y,w,c,f):
    """A fill-able part, w wide and centred at x y, with lines in c and filled with f."""
    return icon(name,x,y,w,c).replace('/>',f' fill="{f}"/>',1)
def hypothesis(x,y,w):
    """A page, w wide and centred at x y, with a light bulb on a yellow disc at its corner: what the team believes,
    written down."""
    bx,by=x+.3*w,y+.32*w
    return (filled('page',x,y,w,B,'#fff')+f'<circle cx="{_n(bx)}" cy="{_n(by)}" r="{_n(.2*w)}" fill="#fff"/>'
            f'<circle cx="{_n(bx)}" cy="{_n(by)}" r="{_n(.17*w)}" fill="{Y}"/>'+icon('light-bulb',bx,by,.26*w,B))
def tubes(x,y,w,cs=(BL,PK,LG)):
    """Test tubes side by side, centred at x y, each w wide, with liquids in the colours cs, and a flask after them."""
    n=len(cs); o=''.join(filled('test-tube',x+(i-(n)/2)*.62*w,y,w,B,c) for i,c in enumerate(cs))
    return o+filled('flask',x+(n/2)*.62*w+.3*w,y,1.15*w,B,OR)

# Header: the hypothesis at the top left, down to the experiments, and up to the pass.
o=hypothesis(560,370,270)+arrow(690,535,720,572,"#9aa7b5",11)
o+=tubes(780,660,170,(BL,PK))+arrow(950,560,1000,500,R,12)+icon('check-circle-solid',1065,390,220,G)
header('design-of-experiments-illustration',o)

# The experiment card: seven parts as coloured rows with icons.
ROWS=[(Y,lambda x,y,w:f'<circle cx="{x}" cy="{y}" r="{w*.5}" fill="{Y}"/>'+icon('light-bulb',x,y,w*.82,B)),
      (BL,lambda x,y,w:filled('clock',x,y,w,B,'#fff')),
      (LG,lambda x,y,w:filled('triangle-flag',x,y,w,B,G)),
      (PK,lambda x,y,w:filled('warning-triangle',x,y,w,P,Y)),
      (G,lambda x,y,w:icon('check-circle-solid',x,y,w,G)),
      (OR,lambda x,y,w:icon('graph-up',x,y,w,B)),
      (Y,lambda x,y,w:icon('refresh',x,y,w,B))]
o=card(80,30,1040,740)
for i,(c,ic) in enumerate(ROWS):
    y=60+i*100; cy=y+40
    o+=f'<rect x="120" y="{y}" width="18" height="80" rx="9" fill="{c}"/>'+ic(200,cy,DISC_W)
    o+=f'<rect x="280" y="{cy-10}" width="{[700,520,400,640,560,680,600][i]}" height="20" rx="10" fill="#dfe5ec"/>'
panel('design-of-experiments-card',o)

# The Build-Measure-Learn loop around the idea.
o=''; cx,cy=600,420
pos=[(B,cx+300,cy-170,'settings'),(R,cx,cy+250,'graph-up'),(G,cx-300,cy-170,'refresh')]
arrs=[((cx+300,cy-70),(cx+300,cy+230),(cx+120,cy+250),B),((cx-120,cy+250),(cx-300,cy+230),(cx-300,cy-70),R),((cx-190,cy-170),(cx,cy-260),(cx+190,cy-170),G)]
for (x1,y1),(qx,qy),(x2,y2),c in arrs:
    a=math.atan2(y2-qy,x2-qx); ex,ey=x2-16*math.cos(a),y2-16*math.sin(a)
    o+=f'<path d="M{x1} {y1} Q{qx} {qy} {ex:.0f} {ey:.0f}" {st(14,c)}/><path d="M{x2+12*math.cos(a):.0f} {y2+12*math.sin(a):.0f} L{x2-26*math.cos(a)+22*math.sin(a):.0f} {y2-26*math.sin(a)-22*math.cos(a):.0f} L{x2-26*math.cos(a)-22*math.sin(a):.0f} {y2-26*math.sin(a)+22*math.cos(a):.0f}Z" fill="{c}"/>'
for c,x,y,name in pos: o+=f'<circle cx="{x}" cy="{y}" r="95" fill="{c}"/>'+icon(name,x,y,120,'#fff')
o+=f'<circle cx="{cx}" cy="{cy}" r="80" fill="{Y}"/>'+icon('light-bulb',cx,cy,120,B)
panel('design-of-experiments-loop',o)

# The results: confirmed, rejected and unclear.
def res(x,val,c,mark):
    return icard(x,80,350,640,None,spark(x+45,160,260,240,val,c)+icon(mark,x+175,560,130,c))
o=res(40,[.1,.25,.4,.55,.7,.85],G,'check-circle-solid')
o+=res(425,[.3,.32,.28,.3,.27,.3],R,'xmark-circle-solid')
o+=res(810,[.3,.9,.1,.75,.2,.6],"#9aa7b5",'help-circle-solid')
panel('design-of-experiments-results',o)

# The stages.
stage('design-of-experiments-hypothesis',hypothesis(180,130,170)+pencil(318,206,115,.55))
o=card(110,30,180,200,rx=10)
for i,(c,ic) in enumerate(ROWS[1:6]): o+=ic(150,62+i*34,28)+f'<rect x="178" y="{56+i*34}" width="{[90,70,96,64,84][i]}" height="12" rx="6" fill="#c7d3df"/>'
stage('design-of-experiments-design',o)
stage('design-of-experiments-run',tubes(185,130,120,(BL,PK)))
stage('design-of-experiments-learn',f'<circle cx="200" cy="130" r="80" fill="{G}"/>'+icon('refresh',200,130,110,'#fff'))
