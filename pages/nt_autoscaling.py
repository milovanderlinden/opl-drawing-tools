# Autoscaling: the header and the two examples. The header: a chart of servers (Iconoir server, each icon two units) in columns that rise and fall
# with the demand, an orange line; and the arrows for scaling up and down (Iconoir arrow-up and arrow-down).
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

# The two examples keep their text: the earlier images are the base (svg/raster/autoscaling-*-base.webp), and each
# server tile is laid over again in its colour with the Iconoir server icon on it, in white.
def tiles(base,w,h,T,iw):
    o=f'<image href="raster/{base}" x="0" y="0" width="{w}" height="{h}"/>'
    for c,x0,y0,x1,y1 in T:
        o+=f'<rect x="{x0-2}" y="{y0-2}" width="{x1-x0+4}" height="{y1-y0+4}" rx="14" fill="{c}"/>'
        o+=icon('server',(x0+x1)/2,(y0+y1)/2,iw,'#fff').replace('/>',f' fill="{c}"/>',1)
    return o
o=tiles('autoscaling-group-size-base.webp',1600,630,[(B,110,150,330,280),(B,370,150,590,280),(B,630,150,850,280)],112)
panel('autoscaling-group-size',o,1600,630,white=False)
T=[(B,120,170,220,280),(B,360,170,460,280),("#c2400c",240,170,340,280),(B,640,170,740,280),(B,880,170,980,280),
   (B,1160,170,1260,280),(G,1280,170,1380,280),(B,1400,170,1500,280)]
o=tiles('autoscaling-self-healing-base.webp',1600,420,T,82)
o+=f'<g filter="url(#sh)"><circle cx="290" cy="162" r="27" fill="#fff"/></g>'+part('xmark-circle-solid',266,138,48,48,"#c2400c")   # the health check fails
panel('autoscaling-self-healing',o,1600,420,white=False)
