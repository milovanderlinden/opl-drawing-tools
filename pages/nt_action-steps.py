# Action Steps: the header, footprints walking to an action-step card with notes tucked behind it.
# The footprints and the card come from the earlier image (svg/raster/action-steps-illustration-base.webp, with
# the old notes taken out, and -card.webp, the card alone, and -shadow.webp, its shadow); the notes are drawn again in the standard size
# and the shadow and the card are laid back over them.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

o='<image href="raster/action-steps-illustration-base.webp" x="0" y="0" width="1600" height="1000"/>'
for cx,cy,c,r in [(1068,258,Y,1),(1196,262,BL,2.5),(1306,266,PK,-2),(1006,752,LG,8),(1128,758,OR,10)]:
    o+=sticky(cx,cy,c,r,2,NOTE,NOTE)
o+='<image href="raster/action-steps-illustration-shadow.webp" x="780" y="180" width="640" height="660"/>'
o+='<image href="raster/action-steps-illustration-card.webp" x="800" y="230" width="600" height="540"/>'
header('action-steps-illustration',o)
