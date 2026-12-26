# Design Retro: Active: the header, the design journey on a card, with the designer and the Product Owner facing the
# design guild; the panels, an example board and the four steps before the retro; and the four stages.
# Icons from Material Design Icons (the parts of these names): user, thumbs-up, thumbs-down, chat-bubble, chat-bubble-question, journal, presentation, graph-up,
# search, plus-circle-solid; the standard pencil; our sticky notes; orange arrows at the standard widths
# (lib.ARROW_HD, ARROW_PN, ARROW_ST).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import math,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

def filled(name,x,y,w,c,f):
    """A fill-able part, w wide and centred at x y, with lines in c and filled with f."""
    return icon(name,x,y,w,c).replace('/>',f' fill="{f}"/>',1)
def journey(xs,y,nw,cols=None,x0=None,x1=None,lw=7):
    """The design journey: a dotted line at height y from x0 to x1, with a sticky note nw wide at each of xs."""
    x0=xs[0]-nw if x0 is None else x0; x1=xs[-1]+nw if x1 is None else x1
    o=f'<path d="M{_n(x0)} {_n(y)} H{_n(x1)}" stroke="#9aa7b5" stroke-width="{lw}" stroke-dasharray="{_n(lw*.6)} {_n(lw*2.3)}" stroke-linecap="round"/>'
    return o+''.join(sticky(x,y,(cols or [Y]*len(xs))[i],(-3,2,-2,3,-1)[i%5],(3,2,4,3,2)[i%5],nw,nw) for i,x in enumerate(xs))

# Header: the journey on a card; the designer and the Product Owner talk with the guild, who answer with a thumb up,
# a question and a thumb down.
o=card(440,190,720,250)+journey((545,705,865,1025),315,140,x0=470,x1=1130)
o+=icon('user',515,690,120,B)+icon('user',635,700,120,B)
o+=arrow(712,658,858,658,R,ARROW_HD)+arrow(858,712,712,712,R,ARROW_HD)
o+=''.join(icon('user',935+k*95,695+(k%2)*12,110,B) for k in range(3))
o+=icon('thumbs-up',935,570,84,B)+filled('chat-bubble-question',1030,570,84,B,"#fff")+icon('thumbs-down',1125,570,84,B)
header('design-retro-active-illustration',o)

# Panel: an example board, redrawn without its words. The journey on top with two action notes under its first two
# practices; below, what worked and what to improve.
o=journey((140,370,600,830,1060),112,140,x0=50,x1=1150)+sticky(140,268,BL,2,2,118,118)+sticky(370,268,BL,-2,3,118,118)
o+=f'<path d="M40 350 H1160" stroke="#dbe3ec" stroke-width="5"/>'
o+=icon('thumbs-up',110,412,84,B)+icon('thumbs-down',700,412,84,B)
for x0,c in ((110,LG),(700,OR)):
    o+=''.join(sticky(x0+(i%4)*125,530+(i//4)*128,c,(-3,2,-1,3)[i%4],(2,3,2,4)[(i+i//4)%4],112,112) for i in range(8))
panel('design-retro-active-board',o)

# Panel: before the retro, four steps: keep a diary, share new practices in lightning talks, brief the Product Owner,
# and the Product Owner gathers feedback.
steps=(icon('journal',-30,0,170,B)+pencil(70,40,125,.7),
       icon('presentation',-50,0,170,B)+icon('user',90,20,120,B),
       icon('user',-70,30,120,B)+icon('user',70,30,120,B)+filled('chat-bubble',0,-70,80,B,"#fff"),
       icon('graph-up',-50,0,170,B)+sticky(95,10,Y,4,3,NOTE*1.4,NOTE*1.4))
o=''
for i,sg in enumerate(steps):
    x=60+(i%2)*580; y=60+(i//2)*370
    o+=icard(x,y,500,320,None,f'<g transform="translate({x+250} {y+165})">{sg}</g>')
o+=arrow(572,220,628,220,R,ARROW_PN)+arrow(572,590,628,590,R,ARROW_PN)
o+=arrow(700,350,500,460,R,ARROW_PN)   # from step 2 down to step 3, on top of the cards
panel('design-retro-active-before',o)

# The stages.
stage('design-retro-active-review',journey((100,200,300),140,NOTE,x0=30,x1=370)+icon('search',214,128,150,B))
stage('design-retro-active-iterate',journey((100,200,300),168,NOTE,x0=30,x1=370)+curve('M100 108 Q200 34 292 104',R,ARROW_ST))
o=''.join(sticky(120+(k%3)*82,92+(k//3)*82,(Y,PK,BL,LG,OR,Y)[k],(-4,3,-2,4,-3,2)[k],(3,2,4,2,3,4)[k],NOTE,NOTE) for k in range(6))
stage('design-retro-active-ideate',o)
stage('design-retro-active-act',journey((100,200,300),140,NOTE,(Y,Y,LG),x0=30,x1=370)+icon('plus-circle-solid',332,104,46,G))
