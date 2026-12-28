# Autoscaling: the header and the two examples. The header: a chart of servers (server, each icon two units) in columns that rise and fall
# with the demand, an orange line; and the arrows for scaling up and down (arrow-up and arrow-down).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

o=''
BASE,W=752,92                                   # the bottom of the stacks, and the width of a server icon
N=(1,1,2,3,4,5,4,3,2,1)                         # servers in each column, from left to right
xs=[800-(len(N)-1)*W/2+k*W for k in range(len(N))]   # a server is 20 of 24 units wide and two 8-unit boxes 4 apart: a step of W leaves that 4-unit gap everywhere
for x,n in zip(xs,N):
    for i in range(n): o+=icon('server',x,BASE-W/2-i*W,W,B).replace('/>',' fill="#ddeffa"/>',1)
# the demand: a smooth line just above the tops of the columns
tops=[(xs[0]-52,BASE-W-40)]+[(x,BASE-n*W-46) for x,n in zip(xs,N)]+[(xs[-1]+52,BASE-W-40)]
d=f'M{tops[0][0]} {tops[0][1]}'
for k in range(len(tops)-1):
    p0,p1,p2,p3=tops[max(k-1,0)],tops[k],tops[k+1],tops[min(k+2,len(tops)-1)]
    c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
    d+=f' C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]} {p2[1]}'
o+=f'<path d="{d}" fill="none" stroke="{R}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
o+=f'<path d="M{xs[0]-W/2} {BASE+14} H{xs[-1]+W/2}" stroke="#b3c2d1" stroke-width="4" stroke-linecap="round"/>'
o+=icon('arrow-up',1210,300,96,G)+icon('arrow-down',1290,300,96,B)    # scale up and down, side by side
header('autoscaling-illustration',o)

# The two examples keep their text (allowed_text), all in vector (2026-12-28), as the earlier images had them: server
# tiles in their colour with the server icon on them in white, dashed empty places, brackets and labels.
SOFT="#8aa0b8"
def tile(c,x0,y0,x1,y1,iw):
    return f'<rect x="{x0-2}" y="{y0-2}" width="{x1-x0+4}" height="{y1-y0+4}" rx="14" fill="{c}"/>'+icon('server',(x0+x1)/2,(y0+y1)/2,iw,'#fff').replace('/>',f' fill="{c}"/>',1)
def empty(x0,y0,x1,y1):
    return f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="14" fill="none" stroke="{SOFT}" stroke-width="3" stroke-dasharray="10 8"/>'
def bracket(x0,x1,y,c,label,down=True,ly=None):
    """A bracket from x0 to x1: ends turned up (down=True: the ends go up from y, with a tick down in the middle),
    and its label centred under it."""
    o=f'<path d="M{x0} {y-22} V{y} H{x1} V{y-22}" {st(4,c)}/>'
    if down: o+=f'<path d="M{(x0+x1)/2} {y} V{y+16}" {st(4,c)}/>'
    return o+allowed_text((x0+x1)/2,ly,label,28,c,True)
o=card(61,59,1478,250,rx=16)+allowed_text(99,111,'An autoscaling group',30,B,True,anchor="start")
for x in (110,370,630): o+=tile(B,x,150,x+220,280,112)
for x in (890,1150): o+=empty(x,148,x+222,278)
o+=bracket(109,590,348,B,'Minimum: always running',ly=404)+bracket(890,1371,348,SOFT,'Scale out as needed',ly=404)
o+=bracket(109,850,467,G,'Desired: what the load needs now',down=False,ly=503)
o+=bracket(109,1371,547,R,'Maximum: the upper limit',down=False,ly=584)
panel('autoscaling-group-size',o,1600,630,white=False)
T=[(B,120,170,220,280),(B,360,170,460,280),("#c2400c",240,170,340,280),(B,640,170,740,280),(B,880,170,980,280),
   (B,1160,170,1260,280),(G,1280,170,1380,280),(B,1400,170,1500,280)]
o=allowed_text(61,78,'Self-healing with health checks',34,B,True,anchor="start")
for x0,x1 in ((91,489),(611,1009),(1131,1529)): o+=card(x0,120,x1-x0,260,rx=12)
for c,x0,y0,x1,y1 in T: o+=tile(c,x0,y0,x1,y1,82)
o+=empty(760,170,860,280)
o+=arrow(512,252,586,252,R,ARROW_PN)+arrow(1032,252,1106,252,R,ARROW_PN)
for x,label in ((290,'1 · The health check fails'),(810,'2 · The instance is removed'),(1330,'3 · A new one replaces it')):
    o+=allowed_text(x,350,label,24,B,True)
o+=disc_badge('xmark-circle-solid',290,162,BADGE,"#c2400c")   # the health check fails
panel('autoscaling-self-healing',o,1600,420,white=False)
