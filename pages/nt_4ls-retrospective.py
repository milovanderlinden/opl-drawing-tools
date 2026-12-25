# 4Ls Retrospective: the header, a board in four quarters (liked, learned, lacked, longed for), each with its icon and
# sticky notes in its colour; and the four element icons. The quarter names are on the page, not in the drawing.
# Icons: Iconoir heart, light-bulb and star, and for lacked the Iconoir square-dashed with the question-mark part in it.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,random
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

# name, light colour of the quarter, colour of its notes, number of notes
Q=[('liked',"#fff3cc",Y,4),('learned',"#ddeffa",BL,4),('lacked',"#fde0e6",PK,3),('longed',"#e6f4d9",LG,4)]
def mark(k,x,y,w,c=B):
    """The icon of quarter k, w wide and centred at x y."""
    if k=='lacked': q=w*.0048; return icon('square-dashed',x,y,w,c)+qmark(x,y+5*q,q,R)  # the mark's box is centred 5*q above its stem
    return icon({'liked':'heart','learned':'light-bulb','longed':'star'}[k],x,y,w,c)

rnd=random.Random(4)
BX,BY,BW,BH,g=430,200,740,600,16           # the board, and the space around and between the quarters
o=card(BX,BY,BW,BH,rx=20)
cw,ch=(BW-3*g)/2,(BH-3*g)/2
for i,(k,bg,c,n) in enumerate(Q):
    x0,y0=BX+g+(i%2)*(cw+g),BY+g+(i//2)*(ch+g)
    o+=f'<rect x="{x0}" y="{y0}" width="{cw}" height="{ch}" rx="14" fill="{bg}"/>'
    o+=icon_disc(x0+72,y0+72,body=mark(k,x0+72,y0+72,DISC_W))
    for j in range(n):
        nx=x0+cw/2+(j-(n-1)/2)*80+rnd.uniform(-5,5); ny=y0+188+rnd.uniform(-12,12)
        o+=sticky(nx,ny,c,rnd.uniform(-7,7),rnd.choice((2,3,4)),NOTE,NOTE)
header('4ls-retrospective-illustration',o)

# The four element icons: the quarter's icon on its light colour, on a transparent background.
for k,bg,c,n in Q:
    element_icon('4ls-retrospective-'+k,bg,body=mark(k,120,120,ICON_W))
