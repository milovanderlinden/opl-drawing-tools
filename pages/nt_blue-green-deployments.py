# Blue Green Deployments: the header, users connected to a router that sends their traffic to the blue
# environment, while the green one stands by for a roll back; and the four stages. Icons from Iconoir: group,
# data-transfer-both (on its side, for the router), server, and the badges download-circle-solid,
# check-circle-solid, xmark-circle-solid and undo-circle-solid. The versions are told apart by colour, not by text.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

BLUE,GREEN,RED="#2b8fd6",G,"#c2410c"
LIGHTC={BLUE:"#ddeffa",GREEN:"#e6f4d9",RED:"#fde0d6"}
def router(x,y,s=1):
    """The router: white arrows left and right on a dark rounded square."""
    w=96*s
    return (f'<g filter="url(#sh)"><rect x="{_n(x-w/2)}" y="{_n(y-w*.42)}" width="{_n(w)}" height="{_n(w*.84)}" rx="{_n(12*s)}" fill="{B}"/></g>'
            f'<g transform="rotate(90 {_n(x)} {_n(y)})">'+icon('data-transfer-both',x,y,64*s,'#fff')+'</g>')
def env(x,y,c,s=1):
    """An environment: a white card with a border in its colour and the Iconoir server in it."""
    w,h=150*s,112*s
    return (f'<g filter="url(#sh)"><rect x="{_n(x-w/2)}" y="{_n(y-h/2)}" width="{_n(w)}" height="{_n(h)}" rx="{_n(12*s)}" fill="#fff" stroke="{c}" stroke-width="{_n(6*s)}"/></g>'
            +icon('server',x,y,76*s,c).replace('/>',f' fill="{LIGHTC[c]}"/>',1))
def badge(name,x,y,r,c): return f'<g filter="url(#sh)"><circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r+3)}" fill="#fff"/></g>'+part(name,x-r,y-r,2*r,2*r,c)
def live(x1,y1,x2,y2,c,w=8): return f'<path d="M{_n(x1)} {_n(y1)} L{_n(x2)} {_n(y2)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def idle(x1,y1,x2,y2,w=6): return f'<path d="M{_n(x1)} {_n(y1)} L{_n(x2)} {_n(y2)}" fill="none" stroke="#a3b1c0" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="1 {w*2.2:.0f}"/>'

# Header: users, the router, blue live with the new version, green standing by.
o=icon('group',330,500,220,B)
o+=live(450,500,606,500,B,12)+router(700,500,1.9)
o+=live(796,470,1040,372,BLUE,12)+f'<path d="M1006 352 L1046 370 L1026 410" fill="none" stroke="{BLUE}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
o+=idle(796,530,1048,630,8)
o+=env(1186,355,BLUE,1.7)+env(1186,645,GREEN,1.7)
o+=badge('undo-circle-solid',1314,556,34,GREEN)
header('blue-green-deployments-illustration',o)

def board(top,bottom,live_to):
    """A stage: the router on the left, the blue environment top right and the green one below it."""
    o=router(80,130,.85)
    for (yy,is_live,c) in ((69,live_to=='blue',BLUE),(189,live_to=='green',GREEN)):
        x2,y2=246,yy+(14 if yy<130 else -14)
        o+=live(122,130+(yy-130)*.15,x2,y2,c,6) if is_live else idle(122,130+(yy-130)*.15,x2,y2,5)
    return o+env(310,69,top,.8)+env(310,189,bottom,.8)
o=board(BLUE,GREEN,'green')+badge('download-circle-solid',250,26,18,R); stage('blue-green-deployments-deploy',o)
o=board(BLUE,GREEN,'green')+badge('check-circle-solid',250,26,18,G); stage('blue-green-deployments-test',o)
o=board(BLUE,GREEN,'blue'); stage('blue-green-deployments-switch',o)
o=board(RED,GREEN,'green')+badge('xmark-circle-solid',250,26,18,RED); stage('blue-green-deployments-rollback',o)
