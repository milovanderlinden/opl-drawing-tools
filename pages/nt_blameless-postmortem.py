# Blameless Postmortem: the header, the incident on a timeline (alert, search, two fixes, solved) above the team at
# a table; and the stages Set the stage (a shield with a heart), Walk the timeline and Act and share.
# Icons from Material Design Icons (the icons of these names): bell, search, wrench, check, user, shield and heart-solid. Gather keeps its earlier drawing.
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

# Gather: everyone's account of what happened, three cards fanned out, each with a title and lines (2026-12-28).
o=''
for k,(x,y,a) in enumerate(((60,58,-8),(100,72,-4),(136,86,-2))):
    g=card(x,y,200,140,rx=12)+f'<rect x="{x+22}" y="{y+22}" width="{150 if k==2 else 120}" height="14" rx="7" fill="#9aabbd"/>'
    for j,l in enumerate((100,80,110,70)):
        g+=f'<rect x="{x+22}" y="{y+52+j*22}" width="34" height="11" rx="5.5" fill="#f0a27a"/><rect x="{x+66}" y="{y+52+j*22}" width="{l}" height="11" rx="5.5" fill="#c7d3df"/>'
    o+=f'<g transform="rotate({a} {x+100} {y+70})">{g}</g>'
stage('blameless-postmortem-gather',o)

# The five whys, with their words (allowed_text): the incident, five arrows each asking why, and the action (2026-12-28).
W,H=1700,930
o=allowed_text(60,82,'Five whys: why was the web shop down?',42,B,True,anchor="start")
o+=card(60,122,1580,82,PK,rx=10)+allowed_text(96,177,'Incident: the web shop was down for 40 minutes',34,B,True,anchor="start")
for k,s in enumerate(("The database ran out of disk space.","Old log files were never cleaned up.",
                      "The clean-up job had been switched off during a migration.","Nobody noticed, because the job had no monitoring.",
                      "Our checklist for migrations does not include background jobs.")):
    x=60+k*56; y=232+k*112; h=88
    e=x+max(1010,int(214+len(s)*16+40))
    o+=f'<g filter="url(#sh)"><path d="M{x+150} {y} H{e} L{e+40} {y+h/2} L{e} {y+h} H{x+150} L{x+190} {y+h/2}Z" fill="{BL}"/>'
    o+=f'<path d="M{x} {y} H{x+120} L{x+160} {y+h/2} L{x+120} {y+h} H{x}Z" fill="{B}"/></g>'
    o+=allowed_text(x+64,y+h/2+11,'Why?',30,'#fff',True)+allowed_text(x+214,y+h/2+10,s,28,B,anchor="start")
o+=card(60,808,1580,82,LG,rx=10)+allowed_text(96,862,'Action: add background jobs and their monitoring to the migration checklist',33,B,True,anchor="start")
panel('blameless-postmortem-five-whys',o,W,H,white=False)
