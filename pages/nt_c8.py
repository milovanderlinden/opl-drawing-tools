# Crazy 8s: the header, a sheet folded into eight panels with a sketch in seven of them, the pencil about to fill the
# eighth and the eight-minute timer; the eight sketches with a dot per minute; how to fold the sheet; the vote; and
# the stages Prepare, Fold, Sketch and Share and vote. The sketches are Iconoir icons: smartphone-device, list,
# view-grid, graph-up, map-pin, profile-circle, network and star; the people are the Iconoir user, the pencil is
# lib.pencil (Iconoir edit-pencil) and the timer svg/parts/timer-8.svg.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

IDEAS=['smartphone-device','list','view-grid','graph-up','map-pin','profile-circle','network','star']
FOLD="#c7d3df"
def sheet(x,y,w,h,filled=8,dots=None,shadow=True,iw=None):
    """A sheet folded into eight panels (two rows of four), with the first filled panels sketched (Iconoir icons) and
    dots, a dict of panel: number of voting dots."""
    pw,ph=w/4,h/2; iw=iw or min(pw,ph)*.62
    o=card(x,y,w,h,rx=max(6,w/90)) if shadow else f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff"/>'
    o+=''.join(f'<path d="M{_n(x+pw*k)} {y+8} V{y+h-8}" stroke="{FOLD}" stroke-width="{max(2,w/280):.1f}" stroke-dasharray="8 6"/>' for k in (1,2,3))
    o+=f'<path d="M{x+8} {_n(y+ph)} H{x+w-8}" stroke="{FOLD}" stroke-width="{max(2,w/280):.1f}" stroke-dasharray="8 6"/>'
    for k in range(filled): o+=icon(IDEAS[k],x+pw*(k%4+.5),y+ph*(k//4+.5),iw,B)
    for k,n in (dots or {}).items():
        cx,cy=x+pw*(k%4+.5),y+ph*(k//4+.5)
        o+=votes(cx+iw*.3,cy+iw*.42,n,r=max(5,pw/16),gap=max(12,pw/7),per=3)
    return o

# Header: the sheet, the pencil sketching in the eighth panel, the timer.
HX,HY,HW,HH=430,330,660,340     # the sheet in the header (not Y: that is the yellow)
o=sheet(HX,HY,HW,HH,7)+pencil(HX+HW*7/8-10,HY+HH*3/4+18,125)+timer(1110,300,8,70)
header('crazy-8s-illustration',o)

# The eight sketches, and below them a dot for each minute: orange for the first, yellow, then green.
o=f'<path d="M80 730 H1120" {st(10,"#c7d3df")}/>'
cl=[R,R,Y,Y,Y,G,G,G]
for k in range(8):
    x=70+(k%4)*275; y=60+(k//4)*310
    o+=card(x,y,240,240,rx=14)+icon(IDEAS[k],x+120,y+120,150,B)
    o+=f'<circle cx="{150+k*130}" cy="730" r="24" fill="{cl[k]}"/>'
panel('crazy-8s-minutes',o)

# Folding: a sheet; folded in half; again; once more; and open, with eight panels.
def paper(x,y,w,h,fold=False): return card(x,y,w,h,rx=6)+(f'<path d="M{x+w} {y+10} Q{x+w+24} {y+h/2} {x+w} {y+h-10}" {st(9,R)}/>' if fold else '')
o=paper(80,90,240,300)+arrow(350,240,410,240,"#9aa7b5",10)
o+=paper(470,90,120,300,True)+arrow(640,240,700,240,"#9aa7b5",10)
o+=paper(760,165,120,150,True)+f'<path d="M820 350 V420 Q820 440 800 440 H160 Q140 440 140 460 V490" {st(10,"#9aa7b5")} {HEAD}/>'
o+=paper(110,520,60,150,True)+arrow(205,595,265,595,"#9aa7b5",10)
o+=sheet(300,470,560,250,0)
panel('crazy-8s-folding',o)

# The vote: four sheets, each next to its author, with dots on some panels.
o=f'<rect x="30" y="80" width="1140" height="640" rx="24" fill="#eef2f6"/>'
DOTS=[{1:1,4:2},{2:2,5:1},{0:1,7:3},{3:1}]
for k in range(4):
    x=60+(k%2)*560; y=120+(k//2)*300
    o+=sheet(x,y,360,210,8,DOTS[k])+icon('user',x+450,y+105,120,(SKIN[0],SKIN[1],SKIN[2],SKIN[3])[k])
panel('crazy-8s-vote',o)

# The stages.
stage('crazy-8s-prepare',card(90,40,150,190,rx=6)+pencil(256,214,120,.6))
stage('crazy-8s-fold',sheet(70,50,260,160,0))
stage('crazy-8s-sketch',sheet(36,66,260,150,5)+timer(330,96,8,46))
stage('crazy-8s-share',sheet(50,32,300,150,8,{1:1,4:2,6:1})+icon('user',200,222,62,SKIN[0]))
