# Cognitive Loadometer: the header, our gauge (lib.gauge) with the needle at 3, half way along the five steps of the Subjective
# Cognitive Load Scale, filled in the colour of step 3, and five faces under it, from happy to unhappy, each in the
# colour of its step; and the
# stages Copy, Customise, Share and Analyse, and the results example. The scale example on the page is not drawn here.
# Words kept, as asked (2026-12-25): the team's name and the numbers under the chart.
# Icons from Material Design Icons (the icons of these names): emoji-satisfied, emoji, emoji-quite, emoji-really and
# emoji-sad for the five steps, copy, send-diagonal and user; the pencil is lib.pencil.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

SCALE=("#4cae4f","#9bc53d","#fbbf2f","#f7943f","#e5374d")   # the five steps, from green 1 to red 5
FACES=('emoji-satisfied','emoji','emoji-quite','emoji-really','emoji-sad')   # happy to unhappy
PURPLE="#7e57c2"
def face(k,x,y,w):
    """The face of step k (0 to 4), w wide, centred at x y, in the step's colour."""
    return icon(FACES[k],x,y,w,SCALE[k])
def faces(x,y,w,gap):
    return ''.join(face(k,x+(k-2)*gap,y,w) for k in range(5))
def load(x,y,r,value):
    """Our gauge (lib.gauge) for value on the scale of 1 to 5, filled in the colour of that step."""
    return gauge(x,y,r,(value-1)/4,SCALE[min(4,round(value)-1)])

# Header, on our board: the gauge, and the five faces under it.
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
header('cognitive-loadometer-illustration',o+load(800,570,250,3)+faces(800,705,100,135))

def form(x,y,w,h,title=None):
    """The form: a card with a purple band, a title, a question and the five faces to choose from."""
    o=card(x,y,w,h,rx=8)+f'<path d="M{x+8} {y} H{x+w-8} Q{x+w} {y} {x+w} {y+8} V{y+10} H{x} V{y+8} Q{x} {y} {x+8} {y}Z" fill="{PURPLE}"/>'
    o+=(allowed_text(x+16,y+44,title,22,B,True,"start") if title else f'<rect x="{x+16}" y="{y+28}" width="{_n(w*.55)}" height="13" rx="6" fill="{B}"/>')
    o+=f'<rect x="{x+16}" y="{y+(60 if title else 54)}" width="{_n(w*.7)}" height="9" rx="4.5" fill="#9aa7b5"/>'
    return o+faces(x+w/2,y+h-34,w*.15,w*.18)

# 1 · Copy: a copy of the form, from the original.
stage('cognitive-loadometer-copy',form(40,70,180,135)+form(150,40,180,135)
      +icon_disc(326,198,body=icon("copy",326,198,DISC_W*.9,B).replace('/>',' fill="#fff"/>',1)))
# 2 · Customise: the team's name in the form, with a pencil.
stage('cognitive-loadometer-customise',form(80,40,240,170,'Team Rocket')+pencil(305,92,150,.5))
# 3 · Share: the link goes out to the team.
o=form(30,62,190,140)
o+=icon('send-diagonal',264,132,84,B).replace('/>',f' fill="{OR}"/>',1)
o+=icon('user',338,72,58,"#5b7fa6")+icon('user',356,146,58,B)+icon('user',330,212,58,"#8ea7c4")
stage('cognitive-loadometer-share',o)
# 4 · Analyse: the answers in a bar chart, one bar for each step.
o=card(70,30,260,200,rx=10)
for k,v in enumerate((.18,.55,.75,.36,0)):
    x=104+k*42
    if v: o+=f'<rect x="{x}" y="{_n(186-120*v)}" width="30" height="{_n(120*v)}" fill="{SCALE[k]}"/>'
    o+=allowed_text(x+15,214,str(k+1),16,"#5b6b7c")
o+=f'<path d="M96 187 H308" stroke="#9aa7b5" stroke-width="3"/>'
stage('cognitive-loadometer-analyse',o)

# The results example: the answers of Team Rocket as bars in the colours of the steps, with the coloured faces and
# numbers under them, the average as a dashed line, and the average over six sprints in a small chart on a card.
# Words kept, as on the earlier picture: the title, the counts, the average and the first and last sprint.
o=allowed_text(80,62,'Team Rocket · 10 responses',28,B,True,'start')
X0,BASE,TOP,SL=180,480,320,150          # the first bar's centre, the base line, the height of 4 answers, the slot
for k,n in enumerate((1,3,4,2,0)):
    x=X0+k*SL; h=TOP*n/4
    if n: o+=f'<rect x="{x-60}" y="{_n(BASE-h)}" width="120" height="{_n(h)}" rx="8" fill="{SCALE[k]}"/>'+allowed_text(x,BASE-h-14,str(n),24,B,True)
    o+=face(k,x,530,56)+allowed_text(x,586,str(k+1),20,"#5b6b7c",True)
o+=f'<path d="M100 {BASE} H870" stroke="#9aa7b5" stroke-width="3" stroke-linecap="round"/>'
ax=X0+(2.7-1)*SL
o+=f'<path d="M{_n(ax)} 132 V{BASE}" stroke="{R}" stroke-width="4" stroke-dasharray="10 8"/>'+allowed_text(ax,118,'average 2.7',22,R,True)
o+=card(900,110,340,300,"#fff",16)+allowed_text(924,152,'Over time',22,B,True,'start')
vals=(2.2,2.5,2.9,3.5,2.9,2.5); pts=[(940+k*54,380-(v-1)*70) for k,v in enumerate(vals)]
o+=f'<path d="M930 380 H1220" stroke="#9aa7b5" stroke-width="2"/>'+'<path d="M'+' L'.join(f'{_n(a)} {_n(b)}' for a,b in pts)+f'" {st(5,B)}/>'
o+=''.join(f'<circle cx="{_n(a)}" cy="{_n(b)}" r="8" fill="{SCALE[min(4,round(v)-1)]}" stroke="#fff" stroke-width="2"/>' for (a,b),v in zip(pts,vals))
o+=allowed_text(940,402,'sprint 1',14,"#5b6b7c",False,'start')+allowed_text(1210,402,'sprint 6',14,"#5b6b7c",False,'end')
render('ex_cognitive-loadometer-results',svg(1300,600,o,bg=False,white=True),'static/images/cognitive-loadometer-results.webp')

# The scale, with its words (allowed_text), all in vector (2026-12-28): a gauge of five segments from green 1 to red 5
# with the needle at 3, the two ends described, and five faces (emoji-grin-wide to emoji-sad) in the colours.
import math
SC=["#4caf50","#9cc43c","#fbc02d","#f5923e","#e53950"]
W,H=1200,610; CX,CY=600,372
o=allowed_text(600,58,'Subjective Cognitive Load Scale',40,B,True)
for k,c in enumerate(SC):
    a0=math.radians(180-k*36-1.2); a1=math.radians(180-(k+1)*36+1.2); r0,r1=168,265
    pt=lambda r,a:f'{CX+r*math.cos(a):.1f} {CY-r*math.sin(a):.1f}'
    o+=f'<path d="M{pt(r0,a0)} L{pt(r1,a0)} A{r1} {r1} 0 0 1 {pt(r1,a1)} L{pt(r0,a1)} A{r0} {r0} 0 0 0 {pt(r0,a0)}Z" fill="{c}"/>'
    am=math.radians(180-k*36-18); o+=allowed_text(CX+214*math.cos(am),CY-214*math.sin(am)+22,str(k+1),62,'#fff',True)
o+=f'<path d="M{CX-148} {CY} A148 148 0 0 1 {CX+148} {CY}" {st(16,B)}/>'
o+=f'<path d="M{CX-11} {CY} L{CX} {CY-140} L{CX+11} {CY}Z" fill="{B}"/><circle cx="{CX}" cy="{CY}" r="21" fill="{B}"/><circle cx="{CX}" cy="{CY}" r="8" fill="#fff"/>'
for x,c,s in ((32,SC[0],"1 · I can focus, get things done and still have time to learn"),(880,SC[4],"5 · I feel so overloaded, tired, I cannot focus")):
    o+=card(x,160,288,240,c,rx=14)+allowed_lines(x+144,280,wrap(s,248,26,True),26,'#fff',True)
for k,(name,c) in enumerate(zip(('emoji-grin-wide','emoji-satisfied','emoji-quite','emoji-really','emoji-sad'),SC)):
    o+=icon(name,408+k*96,480,84,c)
o+=allowed_text(600,560,'How cognitively loaded do you feel? Pick one number.',20,"#5b7290")
panel('cognitive-loadometer-scale',o,W,H,white=False)
