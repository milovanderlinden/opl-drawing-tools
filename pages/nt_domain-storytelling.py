# Domain Storytelling: the header, a domain expert tells a story and a moderator draws it on a board; the panel, a domain
# story of seven sentences in pictograms; and the five stages.
# Icons from Material Design Icons (the parts of these names): user, chat-bubble, chat-bubble-empty, chat-bubble-question, page, laptop, info-circle and
# check-circle-solid. The pictograms are all drawn at the same scale, so their lines are the same width.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import math,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

def filled(name,x,y,w,c,f):
    """A fill-able part, w wide and centred at x y, with lines in c and filled with f."""
    return icon(name,x,y,w,c).replace('/>',f' fill="{f}"/>',1)
PICT={'actor':'user','bubble':'chat-bubble-empty','doc':'page','system':'laptop','info':'info-circle'}
def pict(kind,x,y,w): return filled(PICT[kind],x,y,w,B,"#fff") if kind!='actor' else icon('user',x,y,w,B)
def link(a,b,gap,w):
    """An orange arrow, with the arrow head marker, from node a to node b (x y pairs), gap short of their centres at both ends
    (a quarter more for a diagonal)."""
    (x1,y1),(x2,y2)=a,b; L=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/L,(y2-y1)/L
    if abs(ux)>.3 and abs(uy)>.3: gap*=1.25   # a diagonal arrow keeps clear of the corners of the pictograms
    return arrow(_n(x1+ux*gap),_n(y1+uy*gap),_n(x2-ux*gap),_n(y2-uy*gap),R,w)
def story(nodes,sentences,ox,oy,s,w,gap,aw):
    """A domain story: pictograms at nodes (kind, x, y), and sentences, each a chain of node names linked by arrows,
    Placed at ox oy and scaled by s."""
    P={k:(ox+x*s,oy+y*s) for k,(kind,x,y) in nodes.items()}
    o=''.join(pict(kind,*P[k],w*s) for k,(kind,x,y) in nodes.items())
    for chain in sentences:
        for j in range(len(chain)-1): o+=link(P[chain[j]],P[chain[j+1]],gap*s,aw*s)
    return o

# The worked example: a customer reserves cinema seats with a cashier, who uses the ticket system. The layout is kept
# from the earlier drawing; only the pictograms are now icons.
NODES={'C':('actor',150,400),'K':('actor',600,400),'S':('system',1060,400),
       'b1':('bubble',360,130),'b2':('bubble',360,400),'b3':('bubble',360,600),'b4':('bubble',360,740),
       'd1':('doc',850,150),'d2':('doc',850,400),'i':('info',870,660)}
SENTENCES=(('C','b1','K'),('K','d1','S'),('K','b2','C'),('C','b3','K'),('K','d2','S'),('S','i','K'),('K','b4','C'))
panel('domain-storytelling-story',story(NODES,SENTENCES,0,-20,1,110,70,ARROW_PN))

# A short story for the board: actor tells actor something, then works with a document in a system.
MINI={'A':('actor',70,80),'B':('bubble',220,80),'A2':('actor',370,80),'D':('doc',220,240),'L':('system',370,240)}
def mini(x,y,s): return story(MINI,(('A','B','A2'),('A2','D','L')),x,y,s,96,58,5)
def board(x,y,s):
    """A white board 440*s by 320*s with its top left at x y, with the short story on it."""
    return card(x,y,_n(440*s),_n(320*s),"#fff",14)+mini(x,y,s)

# Header: the domain expert tells, the moderator draws on the board.
def header_board(x,y,s,pen=False):
    """The header's board, 440 by 320 at scale 1, its top left at x y, scaled by s, and with pen the pencil leaning on its right
    side, outside the board, as 10 for 10 holds it. Reused in the stages."""
    return f'<g transform="translate({_n(x)} {_n(y)}) scale({s})">'+board(0,0,1)+(pencil(444,262,125,.9) if pen else '')+'</g>'
o=header_board(614,210,1,True)
o+=icon('user',516,640,220,B)+filled('chat-bubble',566,404,130,B,"#fff")
o+=icon('user',980,725,175,B)
header('domain-storytelling-illustration',o)

# The stages.
SX,SY,SW=150,140,150   # the person in Pick an example and Check
stage('domain-storytelling-example',icon('user',SX,SY,SW,B)+filled('chat-bubble',272,82,110,B,"#fff"))
stage('domain-storytelling-questions',''.join(filled('chat-bubble-question',90+k*110,130,104,B,"#fff") for k in range(3)))
stage('domain-storytelling-draw',header_board(66,56,.5,True))
stage('domain-storytelling-check',icon('user',SX-62,SY,SW,B)+header_board(166,52,.437)+icon('check-circle-solid',366,212,56,G))
o=header_board(12,80,.307)+arrow(160,130,190,130,R,ARROW_ST)
o+=''.join(sticky(250+(k%2)*80,90+(k//2)*80,(Y,PK,LG,BL)[k],(-4,3,-2,4)[k],(3,2,4,3)[k],NOTE,NOTE) for k in range(4))
stage('domain-storytelling-next',o)
