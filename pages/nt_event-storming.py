# Event Storming: the header, three panels and five stages, with our stickies (events orange, commands blue, actors
# small and yellow, aggregates large and yellow, policies purple, read models green, external systems pink, hot spots
# magenta and turned on their corner; with writing, slightly turned, never stretched) and MDI symbols. The header, on
# our board: a row of events along a dashed timeline, commands with actors, a policy and a read model above, a hot
# spot, and two aggregates below, each inside a dashed boundary. The key: each kind of note with its MDI symbol in
# white. Materials: a roll of paper, notes, and three MDI markers. Remote: a laptop with an online board and two video
# tiles. Icons from Material Design Icons. Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
EVT="#f59a3c"; CMD="#36a9e1"; ACT="#ffe066"; AGG="#ffd23f"; POL="#c9a7e8"; RM="#a8d672"; EXTS="#f7a8c8"; HOT="#e0457b"; GR="#c7d3df"; SOFT="#8aa0b8"
rnd=random.Random(3)
def n(x,y,c,w=80,lines=None,r=None):
    """One of our stickies in colour c, w wide (100:84), slightly turned (or turned r), with writing."""
    return sticky(x,y,c,rnd.uniform(-4,4) if r is None else r,rnd.choice((2,3,4)) if lines is None else lines,w,w*.84)
def hot(x,y,w=60):
    """A hot spot: a magenta square sticky turned on its corner."""
    return sticky(x,y,HOT,45,0,w,w)
# ---------- header, on our board ----------
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=f'<path d="M320 500 H1260" stroke="{GR}" stroke-width="5" stroke-dasharray="16 12" stroke-linecap="round"/>'+arrow(1240,500,1280,500,GR,5)
for k in range(8): o+=n(360+k*120,430,EVT,88)
o+=n(480,320,CMD,88)+n(445,285,ACT,40,0)+n(840,320,CMD,88)+n(805,285,ACT,40,0)
o+=n(660,320,POL,88)+n(1080,320,RM,88)
o+=hot(1020,438,54)
o+=f'<rect x="520" y="560" width="200" height="170" rx="30" fill="none" stroke="{B}" stroke-width="5" stroke-dasharray="14 10"/><rect x="880" y="560" width="200" height="170" rx="30" fill="none" stroke="{R}" stroke-width="5" stroke-dasharray="14 10"/>'
o+=n(620,645,AGG,130)+n(980,645,AGG,130)
header('event-storming-illustration',o)

# ---------- key ----------
items=[(EVT,'lightning-bolt',170),(CMD,'exclamation-thick',170),(ACT,'account',110),(AGG,'package-variant-closed',210),
       (POL,'cog',170),(RM,'monitor',170),(EXTS,'power-plug',210),(HOT,'help',140)]
o=''
for i,(c,ic,w) in enumerate(items):
    x=165+(i%4)*290; y=230+(i//4)*340
    o+=(sticky(x,y,c,45,0,w,w)+icon(ic,x,y,w*.55,'#fff')) if c==HOT else (n(x,y,c,w,0)+icon(ic,x,y,w*.5,'#fff'))
panel('event-storming-key',o)

# ---------- materials ----------
o=f'<g filter="url(#sh)"><rect x="80" y="420" width="520" height="140" rx="20" fill="#fff"/></g><ellipse cx="100" cy="490" rx="40" ry="70" fill="#eef1f5" stroke="{GR}" stroke-width="5"/><ellipse cx="100" cy="490" rx="14" ry="26" fill="{GR}"/>'
o+=f'<path d="M600 430 L1120 330 L1120 470 L600 550Z" fill="#fff" stroke="{GR}" stroke-width="4"/>'
for i,c in enumerate((EVT,CMD)): o+=n(250+i*180,220,c,140)
for i,c in enumerate((ACT,POL,RM,HOT)): o+=sticky(720+i*110,170,c,rnd.uniform(-4,4),0,86,86)
o+=''.join(f'<g transform="rotate(-30 {x} 650)">'+icon('marker',x,650,150,B)+'</g>' for x in (280,440,600))
panel('event-storming-materials',o)

# ---------- remote ----------
o=f'<g filter="url(#sh)"><rect x="200" y="110" width="800" height="500" rx="24" fill="{B}"/></g><rect x="225" y="135" width="750" height="450" rx="10" fill="#fff"/><path d="M120 640 H1080 L1020 690 H180Z" fill="{SOFT}"/>'
for k in range(6): o+=n(290+k*120,330,EVT,80)
o+=n(410,225,CMD,80)+n(650,225,CMD,80)+n(530,455,AGG,110)+n(890,455,RM,80)
o+=card(830,150,130,90,"#eef1f5",10)+icon('account',895,195,70,SKIN[2])
o+=card(240,490,130,80,"#eef1f5",10)+icon('account',305,530,62,SKIN[0])
panel('event-storming-remote',o)

# ---------- stages ----------
stage('event-storming-explore',''.join(n(x,y,EVT,52) for x,y in ((100,70),(170,100),(250,60),(320,95),(120,160),(200,185),(285,165),(85,225),(340,215))))
stage('event-storming-timeline',arrow(40,205,360,205,SOFT,5)+''.join(n(70+k*52,130,EVT,46) for k in range(6)))
stage('event-storming-hotspots',''.join(n(70+k*52,145,EVT,46) for k in range(6))+hot(174,80,34)+hot(278,80,34))
stage('event-storming-commands',''.join(n(90+k*110,175,EVT,62)+n(90+k*110,100,CMD,62)+n(62+k*110,62,ACT,28,0) for k in range(3)))
stage('event-storming-aggregates',f'<path d="M40 50 Q30 225 200 220 Q250 220 240 50Z" fill="none" stroke="{B}" stroke-width="5" stroke-dasharray="12 8"/><path d="M262 50 Q252 225 362 220" fill="none" stroke="{R}" stroke-width="5" stroke-dasharray="12 8"/>'
      +n(140,95,AGG,86)+n(105,175,EVT,46)+n(175,175,EVT,46)+n(318,100,AGG,70)+n(318,175,EVT,44))
