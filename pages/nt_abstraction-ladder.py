# Abstraction Laddering: the header and the example ladder, as drawings (they were pictures in svg/raster/).
# The header, on our board: a ladder with one of our stickies on each rung, the problem statement in yellow in the
# middle, broader statements in blue above and more concrete ones in green below. On the left an arrow up from a disc
# with a question mark (ask why), on the right an arrow down to a disc with a wrench (ask how). No words.
# The example ladder keeps its words (allowed_text): they are the example. Icons from Material Design Icons.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
rnd=random.Random(4)

def ladder(cx,y0,y1,half,w=18,rungs=()):
    """A ladder: two dark blue rails from y0 to y1, half apart from cx, and a rung at each y in rungs."""
    o=''.join(f'<path d="M{_n(cx+s*half)} {_n(y0)} V{_n(y1)}" {st(w,B)}/>' for s in (-1,1))
    return ''.join(f'<path d="M{_n(cx-half)} {_n(y)} H{_n(cx+half)}" {st(w*.7,B)}/>' for y in rungs)+o

# ---------- the header ----------
BX,BY,BW,BH=240,200,1120,600
o=card(BX,BY,BW,BH,rx=20)
ys=[280+k*110 for k in range(5)]                    # 280 … 720, the middle rung at 500
o+=ladder(800,225,775,130,w=20,rungs=ys)
for k,y in enumerate(ys):
    c=BL if k<2 else (Y if k==2 else LG)
    o+=sticky(800+rnd.uniform(-8,8),y,c,rnd.uniform(-4,4),rnd.choice((2,3,4)),112,112*.84)
o+=arrow(530,620,530,330,R,ARROW_HD)+icon_disc(530,700,'help',B)            # ask why: up the ladder
o+=icon_disc(1070,300,'wrench',B)+arrow(1070,380,1070,670,R,ARROW_HD)       # ask how: down the ladder
header('abstraction-ladder-illustration',o)

# ---------- the example ladder ----------
W,H=1400,780
def rung(y,label=None):
    if label is None:
        return f'<g filter="url(#sh)"><rect x="470" y="{y-34}" width="460" height="68" rx="10" fill="#e9eef3"/></g>'
    return card(470,y-34,460,68,"#fff",10)+allowed_text(700,y+9,label,26,B)
o=allowed_text(700,110,'More abstract',34,B,True)+allowed_text(700,730,'More concrete',34,B,True)
for y,l in ((184,'Communication'),(270,None),(356,'Opportunities unclear'),(442,'Poor access to activities'),(528,None),(614,'Bored students at lunch')):
    o+=rung(y,l)
o+=arrow(290,600,290,245,R,ARROW_PN)+allowed_text(290,660,'Ask “why?”',32,B,True)
o+=allowed_text(1110,210,'Ask “how?”',32,B,True)+arrow(1110,250,1110,600,R,ARROW_PN)
panel('abstraction-ladder-example-ladder',o,W,H)
