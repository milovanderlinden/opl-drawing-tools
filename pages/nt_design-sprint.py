# Design Sprint: the header, five days, ideas on sticky notes, a prototype and a user who approves; the panels, the
# five phases and a remote sprint; and a stage for each day.
# Icons from Material Design Icons (the parts of these names): smartphone-device, user, community, chat-bubble, chat-bubble-check, map, view-grid, hammer,
# presentation, check-circle-solid, microphone, video-camera and phone-xmark; the standard pencil; our sticky notes;
# orange arrows at the standard widths (lib.ARROW_HD, ARROW_PN, ARROW_ST).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import math,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

def filled(name,x,y,w,c,f):
    """A fill-able part, w wide and centred at x y, with lines in c and filled with f."""
    return icon(name,x,y,w,c).replace('/>',f' fill="{f}"/>',1)
def notes4(cx,cy,nw,gap=10):
    """Four of our sticky notes nw wide in a square, centred at cx cy."""
    d=(nw+gap)/2
    return ''.join(sticky(cx+(k%2*2-1)*d,cy+(k//2*2-1)*d,(Y,PK,BL,LG)[k],(-3,2,3,-2)[k],(3,2,4,2)[k],nw,nw) for k in range(4))
def votes(x,y,n,r):
    """n orange voting dots in a column, the first at x y."""
    return ''.join(f'<circle cx="{_n(x)}" cy="{_n(y+j*r*2.6)}" r="{_n(r)}" fill="{R}" stroke="#fff" stroke-width="{_n(r/3)}"/>' for j in range(n))

# Header: the sprint's five days as five calendar pages, each with its phase; the ideas lead to a prototype, and the
# user approves it.
def day(x,y,w,body):
    """A calendar page w wide with its top left at x y: a white card with a blue top bar and two rings, holding body."""
    h=w*1.05
    return (card(x,y,w,h,"#fff",12)+f'<path d="M{_n(x)} {_n(y+w*.22)} V{_n(y+12)} Q{_n(x)} {_n(y)} {_n(x+12)} {_n(y)} H{_n(x+w-12)} Q{_n(x+w)} {_n(y)} {_n(x+w)} {_n(y+12)} V{_n(y+w*.22)}Z" fill="{B}"/>'
            +''.join(f'<path d="M{_n(x+w*f)} {_n(y-w*.07)} V{_n(y+w*.08)}" {st(w*.06,"#9aa7b5")}/>' for f in (.3,.7))+body)
WEEK=(lambda x,y,w:icon('map',x,y,w,B),lambda x,y,w:icon('view-grid',x,y,w*.85,B),
      lambda x,y,w:sticky(x,y,Y,-3,2,w*.62,w*.62)+icon('check-circle-solid',x+w*.3,y-w*.3,w*.34,G),
      lambda x,y,w:icon('hammer',x,y,w,B),lambda x,y,w:icon('user',x,y,w,B))
def week(x0,y,w,gap,aw):
    """The five days as calendar pages w wide, gap apart, from x0 at height y, joined by orange arrows aw wide.
    The header and the phases panel."""
    o=''
    for i in range(5):
        x=x0+i*(w+gap); o+=day(x,y,w,WEEK[i](x+w/2,y+w*.6,w*.6))
        if i<4: o+=arrow(_n(x+w+gap*.18),_n(y+w*.57),_n(x+w+gap*.82-aw/2),_n(y+w*.57),R,aw)
    return o
o=week(448,182,116,32,ARROW_ST)
o+=notes4(545,590,100)+arrow(660,590,712,590,R,ARROW_HD)+icon('smartphone-device',800,590,220,B)+arrow(880,590,932,590,R,ARROW_HD)
o+=icon('user',1030,620,150,B)+filled('chat-bubble-check',1112,475,104,B,"#fff")
header('design-sprint-illustration',o)

# Panel: five phases, one week: the five calendar pages of the header, larger.
o=week(35,290,190,45,ARROW_PN)
panel('design-sprint-phases',o)

# Panel: a remote sprint, a shared whiteboard with six sticky notes and six people on the call, with the call buttons.
o=f'<rect x="20" y="80" width="1160" height="640" rx="24" fill="#1e2b3a"/><rect x="50" y="110" width="680" height="520" rx="12" fill="#eef4fb"/>'
o+=''.join(sticky(175+(k%3)*215,250+(k//3)*230,(Y,BL,Y,LG,Y,BL)[k],(-4,3,-2,2,-3,4)[k],(3,4,2,4,3,2)[k],170,170) for k in range(6))
for k in range(6):
    x=760+(k%2)*200; y=110+(k//2)*175
    o+=f'<rect x="{x}" y="{y}" width="185" height="160" rx="10" fill="#3f5f80"/>'+icon('user',x+92,y+82,104,"#c7d3df")
for k,(name,disc,c) in enumerate((('microphone','#fff',B),('video-camera','#fff',B),('phone-xmark',P,'#fff'))):
    o+=f'<circle cx="{330+k*100}" cy="676" r="30" fill="{disc}"/>'+icon(name,330+k*100,676,38,c)
panel('design-sprint-remote',o)

# The stages, one per day: a calendar page as in the header, with the day's phases in the same sequence. Monday holds
# understand and sketch; Friday is the showcase.
SW=196; SX=200-SW/2; SY=36
def stage_day(*bodies):
    """A calendar page SW wide, centred in the stage, holding one or two of the phase drawings of WEEK side by side."""
    n=len(bodies); w=SW*.6/n**.5
    return day(SX,SY,SW,''.join(b(SX+SW*(k+.5)/n,SY+SW*.6,w*(1 if n==1 else 1.05)) for k,b in enumerate(bodies)))
stage('design-sprint-monday',stage_day(WEEK[0],WEEK[1]))
stage('design-sprint-tuesday',stage_day(WEEK[2]))
stage('design-sprint-wednesday',stage_day(WEEK[3]))
stage('design-sprint-thursday',stage_day(WEEK[4]))
stage('design-sprint-friday',stage_day(lambda x,y,w:icon('presentation',x,y,w,B)))
