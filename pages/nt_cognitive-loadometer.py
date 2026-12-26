# Cognitive Loadometer: the header, a gauge of the five steps of the Subjective Cognitive Load Scale with the needle near
# 4, and the five faces under it; and the stages Copy, Customise, Share and Analyse. The scale and results examples on
# the page are not drawn here.
# Words kept, as asked (2026-12-25): the numbers 1 to 5 of the scale, the team's name and the numbers under the chart.
# Icons from Material Design Icons (the parts of these names): emoji-satisfied, emoji, emoji-quite, emoji-really and emoji-sad for the five steps, copy,
# send-diagonal and user; the pencil is lib.pencil.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

SCALE=("#4cae4f","#9bc53d","#fbbf2f","#f7943f","#e5374d")   # the five steps, from green 1 to red 5
FACES=('emoji-satisfied','emoji','emoji-quite','emoji-really','emoji-sad')
PURPLE="#7e57c2"; INK="#2b3a4a"
def face(k,x,y,w):
    """The face of step k (0 to 4), w wide, centred at x y, in the step's colour."""
    return icon(FACES[k],x,y,w,INK).replace('/>',f' fill="{SCALE[k]}"/>',1)
def faces(x,y,w,gap):
    return ''.join(face(k,x+(k-2)*gap,y,w) for k in range(5))
def pt(cx,cy,r,a): return cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))
def gauge(cx,cy,r0,r1,value,s=1):
    """A half gauge centred at cx cy, from r1 inside to r0 outside, with the five steps and the needle at value (1 to 5)."""
    o=''
    for k in range(5):
        a0,a1=180+k*36+1,180+(k+1)*36-1
        (x0,y0),(x1,y1),(x2,y2),(x3,y3)=pt(cx,cy,r0,a0),pt(cx,cy,r0,a1),pt(cx,cy,r1,a1),pt(cx,cy,r1,a0)
        o+=f'<path d="M{_n(x0)} {_n(y0)} A{r0} {r0} 0 0 1 {_n(x1)} {_n(y1)} L{_n(x2)} {_n(y2)} A{r1} {r1} 0 0 0 {_n(x3)} {_n(y3)}Z" fill="{SCALE[k]}"/>'
        nx,ny=pt(cx,cy,(r0+r1)/2,180+k*36+18)
        o+=allowed_text(nx,ny+.21*(r0-r1)*.9,str(k+1),_n(.5*(r0-r1)),"#fff",True)
    ri=r1-.2*(r0-r1)
    (ax,ay),(bx,by)=pt(cx,cy,ri,180),pt(cx,cy,ri,360)
    o+=f'<path d="M{_n(ax)} {_n(ay)} A{_n(ri)} {_n(ri)} 0 0 1 {_n(bx)} {_n(by)}" fill="none" stroke="{B}" stroke-width="{_n(16*s)}" stroke-linecap="round"/>'
    a=180+(value-.5)*36; tx,ty=pt(cx,cy,ri*.95,a); lx,ly=pt(cx,cy,10*s,a+90); rx,ry=pt(cx,cy,10*s,a-90)
    o+=f'<path d="M{_n(lx)} {_n(ly)} L{_n(tx)} {_n(ty)} L{_n(rx)} {_n(ry)}Z" fill="{B}"/>'
    return o+f'<circle cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(20*s)}" fill="{B}"/><circle cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(8*s)}" fill="#fff"/>'

# Header: the gauge, and the five faces under it.
header('cognitive-loadometer-illustration',gauge(800,590,320,200,3.8,1.6)+faces(800,745,96,124))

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
stage('cognitive-loadometer-customise',form(80,40,240,170,'Team Rocket')+pencil(262,84,150,.55))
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
