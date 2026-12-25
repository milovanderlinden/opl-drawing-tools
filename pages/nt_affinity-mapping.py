# Affinity Mapping: the header, a pile of loose notes in a circle with a pencil, an arrow, and the same notes sorted under
# five headings on a board, with a parking lot for the notes that fit nowhere. Notes in the standard size.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,random
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

# The same pile of ideas with the pencil as on 10 for 10 (lib.idea_pile), a little to the left.
o=idea_pile(430,500)
o+=big_arrow(760,500,854,500)

X=50          # the board, moved right to make room for the pile
o+=card(830+X,206,592,588,rx=16)
GROUPS=[(0,0,Y,4),(1,0,BL,3),(2,0,PK,2),(0,1,LG,4),(1,1,OR,2)]   # column, row, colour, number of notes
R2=random.Random(3)
for col,row,c,n in GROUPS:
    x0=860+X+col*188; y0=236+row*290
    o+=f'<rect x="{x0}" y="{y0}" width="152" height="40" rx="3" fill="{R}"/>'
    o+=f'<path d="M{x0+10} {y0+12} H{x0+10+R2.randint(60,95)}" stroke="#000" stroke-opacity=".3" stroke-width="3" stroke-linecap="round"/>'
    for k in range(n):
        cx=x0+36+(k%2)*80; cy=y0+96+(k//2)*80
        o+=sticky(cx+R2.uniform(-2,2),cy+R2.uniform(-2,2),OR if (c==LG and k==3) else c,R2.uniform(-2,2),R2.choice((2,3)),NOTE,NOTE)
# the parking lot
o+=f'<rect x="{1236+X}" y="526" width="160" height="240" rx="10" fill="none" stroke="#8a9bb0" stroke-width="3" stroke-dasharray="12 9"/>'
o+=sticky(1290+X,596,BL,6,2,NOTE,NOTE)+sticky(1342+X,700,PK,-5,2,NOTE,NOTE)
header('affinity-mapping-illustration',o)
