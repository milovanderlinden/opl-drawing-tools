# Change Agenda: the header and the five workshop stages, without words. From (today) is a column of grey sticky
# notes with writing, To (tomorrow) a column of yellow ones, and between them each change dimension is an MDI symbol on
# a white disc: customers (cart), culture (heart), data (database), process (cog) and people (a group). The green flag
# (the destination) is the two-colour flag of Start at the End. The stages Destination (a yellow note and the flag),
# Dimensions (blue notes with the symbols), From (grey notes, the symbols, empty dashed notes), To (the yellow notes
# filled in) and Validate (with a check and the flag). Icons from Material Design Icons. The printable template and the
# retailer example on the page are not drawn here.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
rnd=random.Random(12)
TODAY="#dfe5ec"; SOFT="#8aa0b8"
DIMS=['cart','heart-solid','database-solid','cog','account-group']
_fc=[0]
def flag2(x,y,w,c=B,fill=G):
    """The triangle-flag w wide with the foot of its pole at x y: the pole in c, the flag in fill (as in Start at the End)."""
    _fc[0]+=1; k=_fc[0]; cx,cy=x+w/6,y-w*.375; sx=cx-w/2+10*w/24; t=cy-w/2-10; b=cy+w/2+10
    return (f'<clipPath id="fp{k}"><rect x="{_n(cx-w/2-10)}" y="{_n(t)}" width="{_n(sx-cx+w/2+10)}" height="{_n(b-t)}"/></clipPath>'
            f'<clipPath id="ff{k}"><rect x="{_n(sx)}" y="{_n(t)}" width="{_n(cx+w/2+10-sx)}" height="{_n(b-t)}"/></clipPath>'
            f'<g clip-path="url(#fp{k})">'+icon('triangle-flag',cx,cy,w,c)+f'</g><g clip-path="url(#ff{k})">'+icon('triangle-flag',cx,cy,w,fill)+'</g>')
def note(cx,cy,c,w,lines=None):
    """Our sticky note, w wide in the 100 by 84 proportions, with writing (random 2, 3 or 4 lines), a little turned."""
    return sticky(cx,cy,c,rnd.uniform(-3,3),lines or rnd.choice((2,3)),w,w*.84)
def empty(cx,cy,w):
    """A place for a note still to write: a dashed outline in the note's size."""
    h=w*.84
    return f'<rect x="{_n(cx-w/2)}" y="{_n(cy-h/2)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(w*.06)}" fill="#fff" stroke="{SOFT}" stroke-width="2.5" stroke-dasharray="7 6"/>'
def dim(x,y,r,name):
    """A change dimension: its symbol on a white disc with a shadow."""
    return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="#fff"/></g>'+icon(name,x,y,r*1.2,B)
def rows(ys,xl,xm,xr,w,r,right,arrows=False,aw=ARROW_ST):
    """The agenda rows at ys: today's note at xl, the dimension at xm, and right(cx,cy,w) at xr."""
    o=''
    for k,y in enumerate(ys):
        if arrows: o+=arrow(xl+w/2+14,y,xr-w/2-16,y,R,aw)
        o+=note(xl,y,TODAY,w)+right(xr,y,w)+dim(xm,y,r,DIMS[k])
    return o
# header, on our board: four rows from today to tomorrow, and the flag of the destination
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=rows((300,435,570,705),480,800,1100,130,52,lambda x,y,w:note(x,y,Y,w),True,ARROW_PN)
o+=flag2(1235,330,140)
header('change-agenda-illustration',o)
# stages
stage('change-agenda-destination',note(175,135,Y,150,3)+flag2(270,175,110))
stage('change-agenda-dimensions',''.join(sticky(85+(k%3)*115,80+(k//3)*105,BL,rnd.uniform(-4,4),0,90,76)
                                         +icon((DIMS+['cash'])[k],85+(k%3)*115,80+(k//3)*105,46,B) for k in range(6)))
Y3=(50,130,210)
stage('change-agenda-from',rows(Y3,95,200,305,72,24,empty))
stage('change-agenda-to',rows(Y3,95,200,305,72,24,lambda x,y,w:note(x,y,Y,w,2)))
stage('change-agenda-validate',rows(Y3,80,175,270,72,24,lambda x,y,w:note(x,y,Y,w,2))+flag2(345,125,70)+ok(352,200,24))
