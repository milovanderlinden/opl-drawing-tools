# Blameless Postmortem: the header, the incident on a timeline (alert, search, two fixes, solved) above the team at
# a table; and the stages Set the stage (a shield with a heart), Walk the timeline and Act and share.
# Icons from Material Design Icons (the parts of these names): bell, search, wrench, check, user, shield and heart-solid. Gather keeps its earlier drawing.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

STEPS=[('bell',P),('search',R),('wrench',"#2b8fd6"),('wrench',"#2b8fd6"),('check',G)]   # the incident, step by step
def timeline(x0,x1,y,dot=16,disc=46,gap=100,iw=None):
    """The steps spread evenly from x0 to x1: a white icon on a coloured disc above a dot on the line at y."""
    iw=iw or disc*1.45; n=len(STEPS); xs=[x0+(x1-x0)*k/(n-1) for k in range(n)]
    o=f'<path d="M{x0-dot*2} {y} H{x1+dot*2}" {st(dot*.45,"#b3c2d1")}/>'
    for x,(name,c) in zip(xs,STEPS):
        o+=f'<circle cx="{_n(x)}" cy="{y-gap}" r="{disc}" fill="{c}"/>'+icon(name,x,y-gap,iw,'#fff')
        o+=f'<circle cx="{_n(x)}" cy="{y}" r="{dot}" fill="#fff" stroke="{B}" stroke-width="{dot*.35:.1f}"/>'
    return o,xs

# Header
o=card(240,180,1120,330,rx=16)
t,xs=timeline(360,1240,370)
o+=t
for x in xs: o+=f'<path d="M{_n(x-44)} 428 H{_n(x+44)}" {st(11,"#b3c2d1")}/><path d="M{_n(x-30)} 454 H{_n(x+30)}" {st(9,"#d5dde6")}/>'
o+=team_table(list(enumerate((B,"#5b7fa6","#dea200","#5b7fa6",B))))
header('blameless-postmortem-illustration',o)

# Set the stage: safety first, a shield with a heart.
stage('blameless-postmortem-safety',part('shield',100,30,200,200,B,"#8fd3f4")+icon('heart-solid',200,122,96,R))

# Walk the timeline: the steps, and a question asked at one of them.
t,xs=timeline(60,340,150,dot=13,disc=26,gap=60,iw=40)
o=t+f'<path d="M200 163 V186" {st(4,B)}/>'
o+='<g filter="url(#sh)"><rect x="150" y="182" width="100" height="58" rx="10" fill="#fff"/></g>'+qmark(200,208,.42,B)
stage('blameless-postmortem-timeline',o)

# Act and share: a checklist of actions, and a report to share.
o=card(50,30,200,200,rx=12)+'<path d="M62 30 H238 Q250 30 250 42 V70 H50 V42 Q50 30 62 30Z" fill="#ee6725"/>'
for y,l in ((104,116),(146,96),(188,106)):
    o+=icon("check",80,y,54,G)+f'<path d="M116 {y} H{116+l}" {st(10,"#b3c2d1")}/>'
o+=card(270,70,110,140,rx=10)
for y,l in ((96,78),(118,60),(140,78),(162,50),(184,78)): o+=f'<path d="M286 {y} H{286+l}" {st(9,"#b3c2d1")}/>'
stage('blameless-postmortem-act',o)
