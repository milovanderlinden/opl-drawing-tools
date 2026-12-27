# How-Now-Wow prioritization matrix: the header, the matrix (how hard to do up, how new across) with an icon in each
# quadrant: holy cow (xmark-circle-solid), how (question-mark), now (check-circle-solid), wow (star-solid, outlined in
# green); the placing panel with our sticky notes; the stages Hard, New and Choose. The axes are arrows with the arrow
# head marker. Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math, random
rnd=random.Random(5)
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
def star(x,y,r,c="#d9a400"): return icon('star-solid',round(x,1),round(y,1),round(r*2.4,1),c)
def matrix(x,y,w,h,s=1,icons=True,notes=True,hi=True):
    hw,hh=w/2,h/2
    o=f'<rect x="{x}" y="{y}" width="{hw:.0f}" height="{hh:.0f}" fill="#d5dbe2"/>'   # holy cow (top-left)
    o+=f'<rect x="{x+hw:.0f}" y="{y}" width="{hw:.0f}" height="{hh:.0f}" fill="#fff1c9"/>'  # how
    o+=f'<rect x="{x}" y="{y+hh:.0f}" width="{hw:.0f}" height="{hh:.0f}" fill="#d6e8f7"/>'  # now
    o+=f'<rect x="{x+hw:.0f}" y="{y+hh:.0f}" width="{hw:.0f}" height="{hh:.0f}" fill="#dcefc6"/>'  # wow
    if hi: o+=f'<rect x="{x+hw+6:.0f}" y="{y+hh+6:.0f}" width="{hw-12:.0f}" height="{hh-12:.0f}" fill="none" stroke="{G}" stroke-width="{8*s:.0f}" rx="8"/>'
    o+=arrow(x,round(y+h+4,1),x,round(y-40*s,1),D,round(ARROW_HD*s,1))+arrow(x-4,round(y+h,1),round(x+w+40*s,1),round(y+h,1),D,round(ARROW_HD*s,1))   # the axes
    if icons:
        o+=f'<circle cx="{x+hw*.5:.0f}" cy="{y+hh*.5:.0f}" r="{38*s:.0f}" fill="#fff"/>'+icon('xmark-circle-solid',round(x+hw*.5,1),round(y+hh*.5,1),round(96*s,1),"#8aa0b8")
        o+=qmark(x+hw*1.5,y+hh*.5,1.1*s,"#d9a400")
        o+=ok(round(x+hw*.5,1),round(y+hh*1.5,1),round(40*s,1),B)
        o+=star(x+hw*1.5,y+hh*1.5,50*s)
    return o
# header
BX,BY,BW,BH=240,200,1120,600   # the standard board, as the AEIOU Observation Framework header
o=card(BX,BY,BW,BH,rx=20)+matrix(495,290,570,460,1.0)   # the matrix with its axes centred on the board
header('how-now-wow-prioritization-matrix-illustration',o)
# panel: placing ideas
o=matrix(420,110,680,560,1.0,icons=False,hi=False)
notes=[(500,200,"#8aa0b8"),(620,520,B),(540,600,B),(830,230,"#d9a400"),(980,330,"#d9a400"),(840,470,G),(960,560,G),(900,600,G)]
def note(x,y,c,w=72,h=64):
    """Our sticky note (lib.sticky) with its top left at x y, shifted, turned and written on at random."""
    return sticky(round(x+w/2+rnd.uniform(-4,4),1),round(y+h/2+rnd.uniform(-4,4),1),c,round(rnd.uniform(-6,6),1),rnd.choice((2,3)),w,h)
for x,y,c in notes: o+=note(x,y,{"#8aa0b8":"#c7d3df",B:BL,"#d9a400":Y,G:LG}[c])
for k in range(4): o+=note(64+(k%2)*92,214+(k//2)*90,[Y,PK,LG,BL][k])
o+=arrow(262,320,380,320,R,ARROW_PN)
panel('how-now-wow-prioritization-matrix-placing',o)
# stages
stage('how-now-wow-prioritization-matrix-hard', arrow(200,230,200,40,D,ARROW_ST*2)+f'<path d="M250 96 H216" {st(5,GR)}/>'+sticky(260,96,Y,4,2,64,58))   # high on the axis: hard to do
stage('how-now-wow-prioritization-matrix-new', arrow(70,200,330,200,D,ARROW_ST*2)+f'<path d="M260 166 V196" {st(5,GR)}/>'+sticky(260,136,Y,-4,2,64,58))   # far along the axis: new
stage('how-now-wow-prioritization-matrix-choose', matrix(120,50,180,160,.32))
