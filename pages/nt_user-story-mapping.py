# User Story Mapping: the header, a story map (an arrow along the top, a row of magenta activity notes, columns of blue
# story notes, dashed slice lines and MDI rockets for the releases); the slices panel; and the stages Backbone, Stories,
# Slice and Plan. The notes are our sticky notes (lib.sticky). Run from the website root. An SVG that already exists
# in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
MAG="#d63aa8"
def storymap(x,y,w,h,s,cols=5,stories=True,slices=True,seed=3,hl=None,arrowtop=True):
    """A story map w wide from x y: the arrow, a row of magenta activity notes and below each a column of blue story
    notes of the same size, rows `step` apart; slice lines after every second row, the slice hl highlighted under the notes."""
    random.seed(seed)
    cw=w/cols; nw=cw*.7; nh=nw*.6; step=nw*.68; top=y+nw*.72   # top of the first row of stories
    line=lambda k: top+(2*k+2)*step-(step-nh)/2               # slice line k, in the gap above row 2k+2
    o=''
    if slices and hl is not None:
        o+=f'<rect x="{x:.0f}" y="{line(hl)-2*step:.0f}" width="{w:.0f}" height="{2*step:.0f}" fill="{G}" opacity=".18"/>'
    if arrowtop: o+=arrow(int(x),int(y-24*s),int(x+w),int(y-24*s),B,int(6*s))
    ink=2 if s>=1 else 0
    for c in range(cols):
        cx=x+c*cw+cw/2
        o+=sticky(cx,y+nh/2,MAG,random.uniform(-3,3),ink,nw,nh)
        if stories:
            for k in range(random.randint(3,6)):
                sy=top+k*step
                if sy+nh>y+h: break
                o+=sticky(cx+random.uniform(-.04,.04)*nw,sy+nh/2,BL,random.uniform(-4,4),ink,nw,nh)
    if slices:
        for k,c in enumerate((G,Y,"#9aa7b5")):
            o+=f'<path d="M{x:.0f} {line(k):.0f} H{x+w:.0f}" stroke="{c}" stroke-width="{6*s:.0f}" stroke-dasharray="{16*s:.0f} {8*s:.0f}"/>'
    return o
# header: the story map on a board, as the AEIOU Observation Framework header: the same board, notes NOTE square
# and 84 apart. Rockets for the releases in the first column, the map in the other five: the arrow, the activities,
# and below them the stories; a slice line after rows 2, 4 and 5.
BX,BY,BW,BH=240,200,1120,600
SL=(G,Y,"#9aa7b5")
def board_map(rockets=True,stories=True,slices=True,hl=None,seed=5):
    """The story map on the board BX BY BW BH. rockets: a first column with a rocket per slice, else the map takes
    all six columns. stories, slices: draw those. hl: the slice (0, 1 or 2) to highlight, under the notes."""
    random.seed(seed)
    o=card(BX,BY,BW,BH,rx=20)
    cw=BW/6; x0=BX+cw if rockets else BX+36; x1=BX+BW-36
    top=BY+200; lines=(top+1.5*84,top+3.5*84,top+4.5*84)     # the gaps after rows 2, 4 and 5
    span=((top-42,lines[0]),(lines[0],lines[1]),(lines[1],lines[2]))
    if slices and hl is not None: o+=f'<rect x="{x0:.0f}" y="{span[hl][0]:.0f}" width="{x1-x0:.0f}" height="{span[hl][1]-span[hl][0]:.0f}" fill="{G}" opacity=".18"/>'
    o+=arrow(int(x0+20),BY+44,int(x1),BY+44,B,ARROW_HD)
    cols=(5,3,5,4,5) if rockets else (5,3,5,4,5,2)
    cwm=(x1-x0)/len(cols)
    for c,n in enumerate(cols):
        cx=x0+cwm*(c+.5)
        o+=sticky(round(cx,1),BY+102,MAG,round(random.uniform(-4,4),1),2,NOTE,NOTE)
        if stories:
            for k in range(n): o+=sticky(round(cx+random.uniform(-4,4),1),top+k*84,BL,round(random.uniform(-5,5),1),random.choice((2,3)),NOTE,NOTE)
    if slices:
        for ly,c in zip(lines,SL): o+=f'<path d="M{x0:.0f} {ly:.0f} H{x1}" stroke="{c}" stroke-width="6" stroke-dasharray="16 8"/>'
    if rockets:
        mids=(top+42,top+2*84+42,top+4*84)                   # the middle of each slice
        for k,(my,c) in enumerate(zip(mids,SL)): o+=rocket_part(BX+cw/2+6,my+8,[.9,.75,.6][k],c)
    return o
def fit(body,cx,cy,sc):
    """The board, drawn at header size, scaled by sc and centred at cx cy."""
    return f'<g transform="translate({cx} {cy}) scale({sc}) translate({-(BX+BW/2)} {-(BY+BH/2)})">{body}</g>'
header('user-story-mapping-illustration',board_map())
# the slices panel and the stages: the same board, the first slice highlighted on the panel and on Plan
panel('user-story-mapping-slices',fit(board_map(False,hl=0,seed=4),600,400,1.0))
def stg(n,b): stage('user-story-mapping-'+n,fit(b,200,130,.33))
stg('backbone',board_map(False,False,False))
stg('stories',board_map(False,True,False))
stg('slice',board_map(False))
stg('plan',board_map(False,hl=0))
