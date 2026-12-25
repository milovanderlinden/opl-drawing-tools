# 6 Dimensions of Discovery: the header, a board in six sections (people and culture, tools and technology,
# process, work environment, communication, governance), each with its icon and the notes that the team wrote
# for it, pink and green, and the six element icons. The section names are left out.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,random
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

PART={'people':'community','tools':'tools','process':'refresh-double','environment':'computer','communication':'multi-bubble','governance':'bank'}
# Each dimension's light colour, for its pane and its icon's circle, as on the 4Ls Retrospective.
PANE={'people':"#fff3cc",'tools':"#ddeffa",'process':"#e6f4d9",'environment':"#ffe6d6",'communication':"#fde0e6",'governance':"#ece6fa"}

SECT=[('people',[LG,LG,LG]),('tools',[PK,PK,LG,PK,PK]),('process',[LG,PK,PK,LG,LG]),
      ('environment',[PK,LG,PK]),('communication',[PK,PK,LG,PK]),('governance',[LG,PK,PK])]
rnd=random.Random(6)
BX,BY,BW,BH,g=240,200,1120,600,16          # the board (the same as AEIOU), and the space around and between the panes, as on 4Ls
o=card(BX,BY,BW,BH,rx=18)
cw,ch=(BW-4*g)/3,(BH-3*g)/2
for i,(k,cols) in enumerate(SECT):
    x0,y0=BX+g+(i%3)*(cw+g),BY+g+(i//3)*(ch+g)
    o+=f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="14" fill="{PANE[k]}"/>'
    cx=x0+cw/2
    # The icon on a white disc at the pane's top left, placed and sized as on the 4Ls Retrospective board.
    o+=icon_disc(x0+72,y0+72,PART[k])
    # The notes sized and spaced as on the 4Ls board (72 wide, 80 apart), closer together where five must fit.
    n=len(cols); step=min(80,(cw-40-NOTE)/(n-1)) if n>1 else 0
    for j,c in enumerate(cols):
        nx=cx+(j-(n-1)/2)*step+rnd.uniform(-4,4); ny=y0+186+rnd.uniform(-12,12)
        o+=sticky(nx,ny,c,rnd.uniform(-7,7),rnd.choice((2,3,4)),NOTE,NOTE)
header('6-dimensions-of-discovery-illustration',o)

# The six element icons of the Introduction: the dimension's icon on a light circle, on a transparent background.
for k,name in PART.items(): element_icon('6-dimensions-'+k,PANE[k],name)
