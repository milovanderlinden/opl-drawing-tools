# Backlog Filter (remote:af): the header, backlog items (our sticky notes with writing) dropping into a filter (MDI),
# which sorts them with our arrows into three trays of yellow notes, for proceed, plan and probe,
# each with its symbol (a green check mark, a blue calendar, a red cross), on our board. Icons from Material Design Icons. The canvas example on the page is remote:af's own and is not drawn here.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random, math
rnd=random.Random(7)
PROCEED=G; PLAN="#4aa3df"; PROBE="#e5484d"
def note(cx,cy,c,lines=None,rot=None):
    """Our sticky note, 100 by 84, centred at cx cy, with writing (random 2, 3 or 4 lines), a little turned."""
    return sticky(cx,cy,c,rot if rot is not None else rnd.uniform(-6,6),lines or rnd.choice((2,3,4)),100,84)
def solid_arrow(p0,c1,c2,p1,c=R,w=ARROW_HD):
    """Our arrow (lib.curve): a curved line from p0 to p1 (a cubic with controls c1 c2), with the arrow head marker on
    the line itself, its tip at p1."""
    return curve(f'M{p0[0]} {p0[1]} C{c1[0]} {c1[1]} {c2[0]} {c2[1]} {p1[0]} {p1[1]}',c,w)
def badge(x,y,sym):
    """A white disc with a shadow at x y, holding the tray's symbol."""
    return f'<g><g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="40" fill="#fff"/></g>'+sym+'</g>'
def tray(cx,y,c,n,sym):
    """A white tray holding n neutral (yellow) notes, its symbol on the top right corner."""
    w=260; o=card(cx-w/2,y,w,130,"#fff",14)
    xs=[cx-60,cx+60] if n==2 else [cx]
    return o+''.join(note(x,y+65,Y,rot=rnd.uniform(-3,3)) for x in xs)+badge(cx+w/2-10,y+4,sym)
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
for cx,cy in ((620,290),(720,265),(820,295),(920,262),(1000,300)):   # the backlog items, falling in
    o+=note(cx,cy,Y)
o+=solid_arrow((800,480),(700,540),(470,520),(470,622))+solid_arrow((800,480),(800,540),(800,570),(800,622))+solid_arrow((800,480),(900,540),(1130,520),(1130,622))   # behind the filter
o+=icon('filter',800,445,230,B)
o+=tray(460,640,PROCEED,2,ok(580,644,31,PROCEED))+tray(800,640,PLAN,2,icon('calendar',920,644,52,PLAN))+tray(1140,640,PROBE,2,bad(1260,644,31,PROBE))
header('backlog-filter-illustration',o)
