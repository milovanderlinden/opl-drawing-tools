# Build The Bridges: the header and the example "One bridge, up close".
# The header, on our board filled with water: the central island (a sand disc with a shadow and the MDI palm tree) with
# three team members, and bridges to four islands around it. Each bridge carries bricks (the MDI toy brick) in the
# colour of the link: green good, orange mediocre, red bad, purple not there yet.
# The example: one bridge between our island and the finance team's, with a green brick near ours, an orange one in
# the middle and a red one near theirs, each with our sticky note saying what it is, the two people, and the two
# commitments on yellow notes. Words are kept in the example (lib.allowed_text): it is about what the notes say.
# Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random, math
rnd=random.Random(4)
WATER="#d8eef8"; SAND="#f3e2b3"; PALM="#3f9b3a"; DECK="#b8875a"; RAIL="#9a6a40"; SOFT="#8aa0b8"
GOOD=G; MEH="#f59e0b"; BAD="#e5484d"; NONE="#9b59b6"
def island(x,y,r):
    """An island: a sand disc with a shadow and the palm tree on it."""
    return (f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{SAND}"/></g>'
            +icon('palm-tree',x,y-r*.05,r*1.15,PALM))
def bridge(x1,y1,x2,y2,w,bricks):
    """A bridge from x1 y1 to x2 y2, w wide: a deck with darker rails, and bricks (t along the bridge, colour) on it."""
    o=f'<path d="M{_n(x1)} {_n(y1)} L{_n(x2)} {_n(y2)}" {st(w,RAIL)}/><path d="M{_n(x1)} {_n(y1)} L{_n(x2)} {_n(y2)}" {st(w*.7,DECK)}/>'
    for t_,c in bricks:
        o+=brick(x1+(x2-x1)*t_,y1+(y2-y1)*t_,w*.95,c)
    return o
def brick(x,y,w,c):
    """A brick: the MDI toy brick in its colour, on a white disc so it stands out on the deck."""
    return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(w*.5)}" fill="#fff"/></g>'+icon('toy-brick',x,y,w*.72,c)
# header, on our board, the board filled with water
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,WATER,rx=20)
C=(800,500)
for (x,y),bs in (((420,320),((.42,GOOD),(.62,GOOD))),((1180,320),((.45,MEH),(.65,BAD))),
                 ((420,680),((.55,NONE),)),((1180,680),((.38,GOOD),(.55,MEH),(.72,GOOD)))):
    o+=bridge(*C,x,y,54,bs)
for x,y in ((420,320),(1180,320),(420,680),(1180,680)): o+=island(x,y,75)
o+=f'<g filter="url(#sh)"><circle cx="800" cy="500" r="125" fill="{SAND}"/></g>'
o+=icon('palm-tree',800,452,120,PALM)
for k,x in enumerate((745,800,855)): o+=person(x,528,.55,SKIN[k])   # the team on the central island
header('build-the-bridges-illustration',o)
# example: one bridge, up close
def words(x,y,ls,fs,bold=False,anchor="middle"):
    return ''.join(allowed_text(x,y+fs*.35+(k-(len(ls)-1)/2)*fs*1.25,l,fs,B,bold,anchor) for k,l in enumerate(ls))
def wnote(cx,cy,c,ls,w=250,fs=25):
    """Our sticky note, w wide in the 100 by 84 proportions, a little turned, with its words."""
    r=rnd.uniform(-2.5,2.5)
    return f'<g transform="rotate({_n(r)} {cx} {cy})">'+sticky(cx,cy,c,0,0,w,w*.84)+words(cx,cy,ls,fs)+'</g>'
o=f'<rect width="1700" height="1040" fill="{WATER}"/>'
A=(260,250); Z=(1440,660)
pt=lambda t_:(A[0]+(Z[0]-A[0])*t_,A[1]+(Z[1]-A[1])*t_)
g,m,b=pt(.25),pt(.5),pt(.76)
o+=f'<path d="M{_n(g[0])} {_n(g[1])} L480 470" {st(5,SOFT)}/><path d="M{_n(m[0])} {_n(m[1])} L880 610" {st(5,SOFT)}/><path d="M{_n(b[0])} {_n(b[1])} L1110 420" {st(5,SOFT)}/>'
o+=bridge(*A,*Z,70,((.25,GOOD),(.5,MEH),(.76,BAD)))
o+=island(*A,150)+island(*Z,150)
o+=words(260,440,['Our team'],34,True)+words(1440,850,['Finance team'],34,True)
o+=wnote(480,560,LG,['Maria shares','a status update','every week'])
o+=wnote(880,640,OR,['We have a monthly','meeting, but','nobody knows what','it is about'],250,23)
o+=wnote(1110,400,PK,['Sometimes, Alex','sends news about','project X'])
o+=person(680,470,.75,SKIN[0])+words(680,575,['Maria'],24,True)
o+=person(1330,400,.75,SKIN[2])+words(1330,505,['Alex'],24,True)
o+=words(70,760,['Commitments'],30,True,"start")
o+=wnote(230,900,Y,['Alex sends','information about','project X','systematically,','from next week'],250,23)
o+=wnote(530,900,Y,['Maria sends out','an agenda before','each monthly','meeting, by 1 April'],250,23)
render('ex_build-the-bridges-example',svg(1700,1040,o,bg=False),'static/images/build-the-bridges-example.webp')
