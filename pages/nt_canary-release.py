# Canary Release: the header, users connected to a router that sends most of the traffic to the old version (green,
# a thick line) and a little to the new one (blue, a thin line), with a canary on the new one; and the four stages.
# The same sizes and style as Blue Green Deployments: the router, environments, links and badges are in lib.py.
# The share of the traffic is the width of the line, and the percentages and version numbers are written on it
# (asked for on this page). Icons from Material Design Icons (the parts of these names): group, data-transfer-both,
# server, download-circle-solid and undo-circle-solid; the canary (svg/parts/canary.svg) is based on
# "Domestic canary silhouette" by Skimel (Wikimedia Commons, CC BY-SA 4.0), so the drawings with it are CC BY-SA 4.0.
# The rollout plan example keeps its image.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

def on(x1,y1,x2,y2,x):
    """The point at x on the line from x1 y1 to x2 y2: where a share label sits, so the line runs behind it."""
    return x,y1+(y2-y1)*(x-x1)/(x2-x1)
def canary(x,feet,w):
    """The canary, w wide, with its claws at x feet (at about 18.4 23.5 of the part's 24 grid)."""
    return icon('canary',x-w*6.4/24,feet-w*11.5/24,w,B).replace('/>',f' fill="{Y}"/>',1)

# Header: users, the router, a thin line to the new version (with the canary on it), a thick one to the old version.
o=icon('group',330,500,220,B)
# the lines run from the centre of the router to the centre of each server, behind the squares
o+=link(450,500,700,500,B,12)+link(700,500,1186,355,ENV_BLUE,5)+link(700,500,1186,645,ENV_GREEN,22)
o+=router(700,500,1.9)+environment(1186,355,ENV_BLUE,1.7,'v1.1')+environment(1186,645,ENV_GREEN,1.7,'v1.0')
o+=share(*on(700,500,1186,355,922),'5%',ENV_BLUE,1.5)+share(*on(700,500,1186,645,922),'95%',ENV_GREEN,1.5)
o+=canary(1200,270,156)
header('canary-release-illustration',o)

# The stages: the router on the left, the new version top right (with the canary) and the old version below it.
TOP,BOT=94,206
def board(new_w,new_p,old_p):
    """new_w is the width of the line to the new version: 0 for no traffic yet; new_p and old_p the shares."""
    o=link(80,150,310,TOP,ENV_BLUE,new_w) if new_w else link_idle(80,150,310,TOP,5)   # from centre to centre, behind the squares
    o+=link(80,150,310,BOT,ENV_GREEN,12)
    o+=router(80,150,.85)+environment(310,TOP,ENV_BLUE,.8,'v1.1')+environment(310,BOT,ENV_GREEN,.8,'v1.0')
    return o+share(*on(80,150,310,TOP,184),new_p,ENV_BLUE,.8)+share(*on(80,150,310,BOT,184),old_p,ENV_GREEN,.8)+canary(340,TOP-42,42)
stage('canary-release-deploy',board(0,'0%','100%')+disc_badge("download-circle-solid",250,50,18,R))
stage('canary-release-expose',board(3.5,'5%','95%'))

# Watch and compare: the error rate of the new version (blue) rises towards the limit (dashed), the old one (green) stays low.
X0,Y0,X1,Y1=74,54,326,196
o=card(40,26,320,200,rx=12)+chart_area(X0,Y0,X1,Y1,cols=8,rows=4,w=5)
o+=chart_line([(X0,80),(X1,80)],P,3.5,dash="10 9")
o+=chart_line([(X0+6,160),(110,157),(150,159),(190,148),(230,124),(270,100),(X1-6,86)],ENV_BLUE,5,dots=False)
o+=chart_line([(X0+6,168),(120,166),(170,170),(220,165),(270,168),(X1-6,166)],ENV_GREEN,5,dots=False)
o+=canary(362,236,52)
stage('canary-release-monitor',o)

# Grow, or roll back: the share of the new version grows step by step, or everyone goes back.
o=''
for k,h in enumerate((12,36,72,136)):
    x=60+k*80; o+=f'<g filter="url(#sh)"><rect x="{x}" y="{196-h}" width="58" height="{h}" rx="6" fill="{ENV_BLUE}"/></g>'+allowed_text(x+29,232,('5%','25%','50%','100%')[k],20,B,True)
o+=f'<path d="M70 136 Q170 50 284 44" fill="none" stroke="{G}" stroke-width="6" stroke-linecap="round" {HEAD}/>'
o+=disc_badge('undo-circle-solid',90,50,20,P)
stage('canary-release-grow',o)
