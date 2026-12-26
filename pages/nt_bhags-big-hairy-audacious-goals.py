# BHAGs (Big Hairy Audacious Goals): the header, a small team at the foot of a huge mountain, a dotted path up to a
# flag on the peak, and the moon; and the four element icons. Icons from Material Design Icons (the parts of these names): user, triangle-flag, half-moon, cloud,
# user-star, boxing-glove and refresh-circle. The mountains are drawn here as a contour; the path narrows to the top.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

# The mountains as a grey contour, and a couple of clouds (cloud) in the sky.
# The ridge goes through these points, with small rocky steps between them; the main peak stays at 854 306 for the flag.
RIDGE=[(256,802),(372,700),(440,648),(520,560),(590,490),(620,512),(648,540),(694,580),(738,500),(770,452),(812,372),
       (854,306),(892,360),(930,404),(980,470),(1030,548),(1074,600),(1106,648),(1150,606),(1204,576),(1250,640),(1300,712),(1362,802)]
import random as _r
rr=_r.Random(8848); pts=[RIDGE[0]]
for (x1,y1),(x2,y2) in zip(RIDGE,RIDGE[1:]):
    n=max(1,int(math.dist((x1,y1),(x2,y2))//34))
    for k in range(1,n):
        t=k/n; j=0 if (x2,y2)==(854,306) or (x1,y1)==(854,306) else rr.uniform(-7,7)
        pts.append((x1+(x2-x1)*t+rr.uniform(-3,3),y1+(y2-y1)*t+j))
    pts.append((x2,y2))
o=f'<path d="M'+' L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)+'" fill="none" stroke="#8a9bb0" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>'
# a few ridge lines down the faces, thinner, so the mountain has some depth
for d in ('M590 490 L600 540 L590 584','M1204 576 L1196 622 L1210 664','M854 306 L900 410 L944 470 L960 520'):
    o+=f'<path d="{d}" fill="none" stroke="#b3c2d1" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>'
# The path up: dots along a winding line, large at the foot and small at the top.
def bez(p0,p1,p2,p3,t): return tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d for a,b,c,d in zip(p0,p1,p2,p3))
SEG=[((752,790),(760,730),(690,700),(720,660)),((720,660),(800,630),(770,590),(780,540)),
     ((780,540),(790,490),(760,470),(800,440)),((800,440),(840,410),(846,380),(850,330))]
pts=[bez(*sg,k/40) for sg in SEG for k in range(40)]+[SEG[-1][3]]
L=[0]
for a_,b_ in zip(pts,pts[1:]): L.append(L[-1]+math.dist(a_,b_))
total=L[-1]; d=0; k=0
while d<=total:
    while L[k+1]<d: k+=1
    t=(d-L[k])/(L[k+1]-L[k]+1e-9); x=pts[k][0]+(pts[k+1][0]-pts[k][0])*t; y=pts[k][1]+(pts[k+1][1]-pts[k][1])*t
    f=d/total; r=7.5-5.5*f
    o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{R}"/>'
    d+=r*2.6+6
    if k>=len(pts)-2: break
o+=icon('triangle-flag',874,262,120,B).replace('/>',' fill="none"/>',1)    # the flag in lines, its pole on the peak
o+=icon('cloud',440,300,180,"#b3c2d1")+icon('cloud',1330,470,140,"#b3c2d1")
o+=icon('half-moon',1170,320,120,"#c9d6e3").replace('/>',' fill="#fff"/>',1)
for x,c in ((580,R),(640,"#2b8fd6"),(700,"#dea200")): o+=icon('user',x,767,70,c)   # the team at the foot
header('bhags-illustration',o)

# The four element icons: the icon on a light circle, on a transparent background.
for name,part_,li in (('role-model','user-star',0),('common-enemy','boxing-glove',3),('targeting','triangle-flag',4),('internal-transformation','refresh-circle',2)):
    body=icon(part_,120,120,ICON_W,B)
    if part_=='triangle-flag': body=body.replace('/>',f' fill="{R}"/>',1)
    element_icon('bhags-'+name,LIGHT[li],body=body)
