# Start at the End: the header, a person with a map pin at the start of a dotted path to a flag and a star at the end,
# and an arrow back from the end to the start, on our board; the stages Success (flag and star), Failure (alert),
# Questions and Assumptions (our sticky notes with writing and a help-circle or alert-circle in the corner) and
# Prioritise (sticky notes with voting dots); the board panel in four parts. Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math, random
rnd=random.Random(8)
def star(x,y,w,c="#f2b705"): return icon('star-solid',x,y,w,c)
_fc=[0]
def flag2(x,y,w,c=B,fill=G):
    """The triangle-flag (MDI flag-triangle) w wide with the foot of its pole at x y: the pole in c, the flag in fill,
    split by two clip paths at 10 of its 24 units."""
    _fc[0]+=1; k=_fc[0]; cx,cy=x+w/6,y-w*.375; sx=cx-w/2+10*w/24; t=cy-w/2-10; b=cy+w/2+10
    return (f'<clipPath id="fp{k}"><rect x="{_n(cx-w/2-10)}" y="{_n(t)}" width="{_n(sx-cx+w/2+10)}" height="{_n(b-t)}"/></clipPath>'
            f'<clipPath id="ff{k}"><rect x="{_n(sx)}" y="{_n(t)}" width="{_n(cx+w/2+10-sx)}" height="{_n(b-t)}"/></clipPath>'
            f'<g clip-path="url(#fp{k})">'+icon('triangle-flag',cx,cy,w,c)+f'</g><g clip-path="url(#ff{k})">'+icon('triangle-flag',cx,cy,w,fill)+'</g>')
def alert(x,y,w,c=R): return icon('warning-triangle',x,y,w,c)
def cnote(x,y,w,c,rot,ic,icc,lines=None):
    """Our sticky note w square centred at x y, with writing (random 2, 3 or 4 lines) and the icon ic in its top right
    corner, on a small white disc."""
    cx,cy=x+w*.38,y-w*.38
    return (sticky(x,y,c,rot,lines or rnd.choice((2,3,4)),w,w)+f'<g transform="rotate({_n(rot)} {_n(x)} {_n(y)})"><circle cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(w*.15)}" fill="#fff"/>'
            +icon(ic,cx,cy,round(w*.36,1),icc)+'</g>')
def vdots(x,y,n,r=9,c=R):
    """n voting dots in a row centred at x y."""
    return ''.join(f'<circle cx="{_n(x+(k-(n-1)/2)*r*2.3)}" cy="{_n(y)}" r="{r}" fill="{c}"/>' for k in range(n))
def rnote(x,y,w,h,c):
    """A sticky note with random writing, a little turned."""
    return sticky(x,y,c,rnd.uniform(-4,4),rnd.choice((2,3,4)),w,h)
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=f'<path d="M520 690 C700 690 720 560 860 560 S1000 650 1070 650" fill="none" stroke="{B}" stroke-width="12" stroke-dasharray="4 28" stroke-linecap="round"/>'
o+=person(440,560,1.7,SKIN[1])+icon('map-pin',440,410,110,G)
o+=flag2(1100,690,280,B,G)+star(1240,330,120)
o+=curve("M1040 380 C900 260 680 280 560 400",R,ARROW_HD)
header('start-at-the-end-illustration',o)
# stages
stage('start-at-the-end-success', flag2(170,235,200,B,G)+star(300,95,90))
stage('start-at-the-end-failure', alert(200,135,200))
stage('start-at-the-end-questions', cnote(135,125,105,BL,-4,'help-circle-solid',B)+cnote(265,140,105,BL,3,'help-circle-solid',B))
stage('start-at-the-end-assumptions', cnote(135,125,105,Y,-4,'warning-circle-solid',P)+cnote(265,140,105,Y,3,'warning-circle-solid',P))
stage('start-at-the-end-prioritise', ''.join(sticky(105+k*95,130,[BL,Y,BL][k],[-3,2,4][k],2,84,84)+vdots(105+k*95,158,n,7) for k,n in enumerate((3,1,2))))
# panel: the board in four parts
o=''
Q=[(100,90,G,'s'),(620,90,R,'f'),(100,430,BL,'q'),(620,430,Y,'a')]
for x,y,c,k in Q:
    o+=f'<rect x="{x}" y="{y}" width="480" height="300" rx="16" fill="#fff" filter="url(#sh)"/><rect x="{x}" y="{y}" width="480" height="20" rx="10" fill="{c}"/>'
    nc={'s':LG,'f':PK,'q':BL,'a':Y}[k]; n=4 if k in 'sf' else 3
    if k=='s': o+=flag2(x+60,y+235,110,B,G)+star(x+130,y+95,52)
    if k=='f': o+=alert(x+85,y+160,110)
    if k=='q': o+=icon('help-circle-solid',x+85,y+160,100,B)
    if k=='a': o+=icon('warning-circle-solid',x+85,y+160,100,P)
    for j in range(n):
        nx,ny=x+235+(j%2)*140,y+100+(j//2)*120
        if k in 'qa':   # voting dots on the notes, below two lines of writing
            o+=sticky(nx,ny,nc,rnd.uniform(-4,4),2,110,96)+vdots(nx,ny+26,{('q',0):1,('q',1):0,('q',2):3,('a',0):2,('a',1):1,('a',2):0}[k,j],10)
        else: o+=rnote(nx,ny,110,96,nc)
panel('start-at-the-end-board-drawing',o)
