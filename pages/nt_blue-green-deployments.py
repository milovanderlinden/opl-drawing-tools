# Blue Green Deployments: the header, users connected to a router that sends their traffic to the blue
# environment, while the green one stands by for a roll back; and the four stages. Icons from Material Design Icons (the parts of these names): group,
# data-transfer-both (on its side, for the router), server, and the badges download-circle-solid,
# check-circle-solid, xmark-circle-solid and undo-circle-solid. The versions are told apart by colour, not by text.
# The router, environments and links are in lib.py, shared with Canary Release.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

import math
def head(x1,y1,x2,y2,tip_x,c,l=44,hw=26):
    """A filled arrowhead on the line from x1 y1 to x2 y2, its tip at tip_x: just before the square it points at;
    l long and 2*hw wide at its base."""
    a=math.atan2(y2-y1,x2-x1); ty=y1+(y2-y1)*(tip_x-x1)/(x2-x1)
    bx,by=tip_x-l*math.cos(a),ty-l*math.sin(a); px,py=-math.sin(a)*hw,math.cos(a)*hw
    return (f'<path d="M{_n(tip_x)} {_n(ty)} L{_n(bx+px)} {_n(by+py)} L{_n(bx-px)} {_n(by-py)}Z" fill="{c}" '
            f'stroke="{c}" stroke-width="4" stroke-linejoin="round"/>')

# Header: users, the router, blue live with the new version, green standing by. The lines start at the centre of the
# router, behind it; the dotted one runs behind the green server, the live one stops short of the blue one.
o=icon('group',330,500,220,B)
o+=link(450,500,700,500,B,12)
# the live line starts behind the router and stops short of the blue server, ending in an arrowhead
TIP=1034; ty=500+(355-500)*(TIP-700)/(1186-700); a=math.atan2(355-500,1186-700)
o+=link(700,500,TIP-40*math.cos(a),ty-40*math.sin(a),ENV_BLUE,12)+head(700,500,1186,355,TIP,ENV_BLUE)
o+=link_idle(700,500,1186,645,8)
o+=router(700,500,1.9)+environment(1186,355,ENV_BLUE,1.7)+environment(1186,645,ENV_GREEN,1.7)
o+=disc_badge('undo-circle-solid',1314,556,34,ENV_GREEN)
header('blue-green-deployments-illustration',o)

def board(top,bottom,live_to):
    """A stage: the router on the left, the blue environment top right and the green one below it."""
    o=''
    for (yy,is_live,c) in ((69,live_to=='blue',ENV_BLUE),(189,live_to=='green',ENV_GREEN)):   # centre to centre, behind the squares
        o+=link(80,130,310,yy,c,6) if is_live else link_idle(80,130,310,yy,5)
    o+=router(80,130,.85)
    return o+environment(310,69,top,.8)+environment(310,189,bottom,.8)
o=board(ENV_BLUE,ENV_GREEN,'green')+disc_badge('download-circle-solid',250,26,18,R); stage('blue-green-deployments-deploy',o)
o=board(ENV_BLUE,ENV_GREEN,'green')+disc_badge('check-circle-solid',250,26,18,G); stage('blue-green-deployments-test',o)
o=board(ENV_BLUE,ENV_GREEN,'blue'); stage('blue-green-deployments-switch',o)
o=board(ENV_RED,ENV_GREEN,'green')+disc_badge('xmark-circle-solid',250,26,18,ENV_RED); stage('blue-green-deployments-rollback',o)
