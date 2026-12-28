# Backcasting / Pre-mortem: the header, on our board: today (MDI calendar) and the project's
# gravestone (MDI grave-stone, its mound green) in the future, with our sticky notes (writing, randomized) around it for the reasons it
# failed, with the MDI sync arrows between them: to the future and back to today to act on them. Icons from Material Design Icons. The hand-drawn template
# example on the page is not drawn here.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
rnd=random.Random(5)
STONE="#8aa0b8"
def note(cx,cy,c):
    """Our sticky note, 100 by 84, centred at cx cy, with writing (random 2, 3 or 4 lines), a little turned."""
    return sticky(cx,cy,c,rnd.uniform(-7,7),rnd.choice((2,3,4)),100,84)
def grave(x,y,w):
    """The MDI grave-stone, w wide and centred at x y, in two colours: the stone grey-blue, its mound green.
    Its two parts are the icon's own paths, split where the mound's subpath starts."""
    d=open(ICONS+'grave-stone.svg').read().split(' d="')[1].split('"')[0]
    k=d.index('M3,22'); sc=w/24
    tr=f'transform="translate({_n(x-w/2)} {_n(y-w/2)}) scale({_n(sc)})"'
    return f'<path d="{d[:k]}" fill="{STONE}" {tr}/><path d="{d[k:]}" fill="{G}" {tr}/>'
# header, on our board
BX,BY,BW,BH=240,200,1120,600; o=card(BX,BY,BW,BH,rx=20)
o+=icon('sync',750,495,200,R)   # to the future and back to today
o+=icon('calendar',500,495,230,B)
o+=grave(1105,500,250)
for (cx,cy),c in zip(((1250,375),(960,420),(1265,555),(950,600)),(PK,Y,Y,OR)):
    o+=note(cx,cy,c)
header('premortem-illustration',o)
