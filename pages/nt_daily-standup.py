# Daily Standup: the header, the team in front of its board, with the 15-minute timer; the panels, two ways to run it
# and a remote stand-up; and the four stages.
# Icons from Material Design Icons (the parts of these names): user, warning-circle-solid, undo (also mirrored, for today), triangle-flag and parking; the timer-15 part; our sticky
# notes; orange arrows at the standard widths (lib.ARROW_HD, ARROW_PN, ARROW_ST).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import math,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

PN=NOTE*1.5   # a sticky note in a panel or on the header's board
def filled(name,x,y,w,c,f):
    """A fill-able part, w wide and centred at x y, with lines in c and filled with f."""
    return icon(name,x,y,w,c).replace('/>',f' fill="{f}"/>',1)
def team_board(x,y,w,h,cols,nw,blocked=None):
    """A white board w by h with its top left at x y: columns, each with a grey heading bar, holding our sticky notes nw
    wide; cols is a list of colour lists (None leaves a place empty). blocked (column, row) gets the warning sign on its corner."""
    o=card(x,y,w,h); cw=w/len(cols)
    for i,ns in enumerate(cols):
        cx=x+cw*i+cw/2
        o+=f'<rect x="{_n(cx-cw*.3)}" y="{_n(y+20)}" width="{_n(cw*.6)}" height="14" rx="7" fill="#c7d3df"/>'
        if i: o+=f'<path d="M{_n(x+cw*i)} {_n(y+16)} V{_n(y+h-16)}" stroke="#c7d3df" stroke-width="4"/>'
        for j,c in enumerate(ns):
            if c is None: continue   # an empty place
            ny=y+52+nw/2+j*(nw+14); k=i*3+j
            o+=sticky(cx,ny,c,(k*7%9-4)*.8,(3,2,4,2,3)[k%5],nw,nw)
            if blocked==(i,j): o+=icon('warning-circle-solid',cx+nw*.42,ny-nw*.42,nw*.42,P)
    return o

# Header: the team in front of a large board; one item is blocked; the timer runs in the top right corner.
o=team_board(450,214,700,440,[(Y,PK,BL),(OR,LG),(Y,LG,BL),(None,LG)],PN,(1,0))+timer(1112,236,15,64)
o+=''.join(icon('user',520+k*140,762,130,B) for k in range(5))
header('daily-standup-illustration',o)

# Panel: two ways. Left, person by person: what was done, what is next, what is in the way. Right, walk the board,
# from right to left.
o=f'<rect x="30" y="40" width="540" height="720" rx="24" fill="#eef2f6"/><rect x="630" y="40" width="540" height="720" rx="24" fill="#eef2f6"/>'
signs=(icon('undo',0,0,140,R),'<g transform="scale(-1 1)">'+icon('undo',0,0,140,R)+'</g>',   # today: the same arrow, mirrored; both orange, as arrows are
      icon('warning-circle-solid',0,0,96,P))
for k,(c,sg) in enumerate(zip((BL,G,P),signs)):
    y=90+k*220
    o+=icard(80,y,440,180,None,f'<rect x="80" y="{y}" width="18" height="180" rx="9" fill="{c}"/><g transform="translate(210 {y+90})">{sg}</g>'+icon('user',400,y+90,120,B))
o+=team_board(670,110,460,470,[(Y,PK),(OR,LG,BL),(LG,),(BL,PK,LG)],78,(1,0))
o+=arrow(1100,660,710,660,R,ARROW_PN)
panel('daily-standup-two-ways',o)

# Panel: remote, six people on a video call, the timer, and a parking lot of three topics on sticky notes.
o=f'<rect x="30" y="120" width="760" height="560" rx="24" fill="#1e2b3a"/>'
for k in range(6):
    x=60+(k%3)*240; y=150+(k//3)*260
    o+=f'<rect x="{x}" y="{y}" width="220" height="240" rx="14" fill="#3f5f80"/>'+icon('user',x+110,y+120,150,"#c7d3df")
o+=timer(1010,220,15,100)+card(840,370,340,330)+filled('parking',920,450,96,B,"#fff")
o+=''.join(sticky((1060,920,1060)[k],(450,590,590)[k],c,(-3,2,4)[k],2,PN,PN) for k,c in enumerate((Y,PK,LG)))
panel('daily-standup-remote',o)

# The stages.
stage('daily-standup-gather',team_board(60,14,280,156,[(Y,),(OR,),(LG,)],68)+''.join(icon('user',200+(k-2)*62,216,56,B) for k in range(5)))   # the five people of the header
stage('daily-standup-align',arrow(80,150,170,150,R,ARROW_ST)+filled('triangle-flag',250,130,170,B,"none"))
stage('daily-standup-blockers',sticky(190,140,PK,-3,3,130,130)+icon('warning-circle-solid',262,72,70,P))
stage('daily-standup-park',filled('parking',110,130,130,B,"#fff")+''.join(sticky(232+(k%2)*86,90+(k//2)*86,c,(-3,2,4)[k],2,NOTE,NOTE) for k,c in enumerate((Y,PK,LG))))
