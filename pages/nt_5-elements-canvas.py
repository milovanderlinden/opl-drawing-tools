# 5 Elements Canvas: the header, the canvas with its two axes, the four groups in the quadrants (development,
# operations, product with the owner's star, architecture) and leadership in the centre, the pains as red circles
# with arrows to the groups they reach (the star is Iconoir's solid star), and two notes with ideas; and the five element icons. No words.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

PART={'dev':'settings','ops':'shield-check','prod':'clipboard-check','arch':'cube','lead':'light-bulb'}
CX,CY=800,500
EL={'dev':(575,320,70),'ops':(1025,320,70),'prod':(575,680,70),'arch':(1025,680,70),'lead':(CX,CY,80)}
AX='#a9bbcf'; LN='#6f8fb0'

def pain(x,y,r=22):
    """A pain: Iconoir's solid minus-circle in red, on a white disc that shows through its minus."""
    return (f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="{r*.8:.1f}" fill="#fff"/>'
        +part('minus-circle-solid',x-r,y-r,2*r,2*r,R)+'</g>')
def to(p,k,gap=10):
    """An arrow from the pain at p to the edge of element k."""
    (x,y),(ex,ey,er)=p,EL[k]; d=math.hypot(ex-x,ey-y); ux,uy=(ex-x)/d,(ey-y)/d
    return curve(f'M{x+ux*24:.1f} {y+uy*24:.1f} L{ex-ux*(er+gap):.1f} {ey-uy*(er+gap):.1f}',LN,5)

PAINS=[((470,340),None),((500,440),None),((520,570),'prod'),((470,650),None),
       ((660,380),'lead'),((700,430),'prod'),((670,620),'lead'),
       ((940,390),'lead'),((930,580),'prod'),((975,620),None),
       ((1130,350),None),((1110,440),'arch'),((1130,640),None)]
o=f'<g stroke="{AX}" stroke-width="8" stroke-linecap="round">'
# Each axis as two halves from the centre, so both ends get the arrow head.
for x2,y2 in ((440,CY),(1160,CY),(CX,185),(CX,815)): o+=f'<line x1="{CX}" y1="{CY}" x2="{x2}" y2="{y2}" {HEAD}/>'
o+='</g>'
for p,k in PAINS:
    if k: o+=to(p,k)
for k,(x,y,r) in EL.items():
    o+=f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/></g>'+icon(PART[k],x,y,r*1.4)
o+=f'<g filter="url(#sh)">{icon("star-solid",640,742,74,G)}</g>'
for p,k in PAINS: o+=pain(*p)
o+=sticky(705,300,Y,-4,3,74,70)+sticky(895,300,Y,3,3,74,70)
header('5-elements-canvas-illustration',o)

# The five element icons of the canvas: the group's icon on a white disc, on a transparent background.
for k,name in PART.items():
    icon_image('5-elements-canvas-'+k,'<g filter="url(#sh)"><circle cx="120" cy="120" r="92" fill="#fff"/></g>'+icon(name,120,120,120))

# The worked example: the panels and the full canvas keep their text. Each is its raster base (svg/raster/, the old
# image with its old icons taken out) with the Iconoir icons drawn on the white discs. In the full canvas two pains
# lie over the leadership disc, so the base is drawn once more over the bulb, clipped to those two circles.
def base(name,w,h): return f'<image href="raster/{name}-base.webp" x="0" y="0" width="{w}" height="{h}"/>'
for k in ['arch','dev','lead','ops','prod']:
    r=128 if k=='prod' else 150
    o=base('5-elements-example-'+k,1800,1040)+f'<circle cx="300" cy="460" r="{r}" fill="#fff"/>'+icon(PART[k],300,460,240)
    if k=='prod': o+=f'<g filter="url(#sh)">{icon("star-solid",429,322,170,G)}</g>'
    panel('5-elements-example-'+k,o,1800,1040)
o=base('5-elements-example-full',2504,1782)
for k,(x,y) in {'dev':(390,374),'ops':(2104,374),'prod':(390,1440),'arch':(2104,1440)}.items():
    o+=f'<circle cx="{x}" cy="{y}" r="112" fill="#fff"/>'+icon(PART[k],x,y,180)
o+=f'<g filter="url(#sh)">{icon("star-solid",594,1592,178,G)}</g>'+icon('light-bulb',1246,872,180)
o+='<clipPath id="pains"><circle cx="1158" cy="958" r="90"/><circle cx="1341" cy="958" r="90"/></clipPath>'
o+=f'<g clip-path="url(#pains)">{base("5-elements-example-full",2504,1782)}</g>'
panel('5-elements-example-full',o,2504,1782)
