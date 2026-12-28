# Affinity Mapping: the header, a pile of loose notes in a circle with a pencil, an arrow, and the same notes sorted under
# five headings on a board, with a parking lot for the notes that fit nowhere. Notes in the standard size. The stages
# Collect, Post, Cluster, Park and Name, and the example with its words (allowed_text), all in vector (2026-12-28).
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

# The stages, our notes on a small board.
R3=random.Random(7)
NC=(Y,BL,PK,LG,OR)
def tilt(a): return R3.uniform(-a,a)
def lines(): return R3.choice((2,3))
def groups(x0,heads=False):
    """Three clusters of notes (yellow, blue, pink) in two columns, from x0; with heads, an orange bar on top of each."""
    o=''
    for g,(c,n) in enumerate(((Y,5),(BL,4),(PK,5))):
        gx=x0+g*104
        if heads: o+=f'<rect x="{gx-4}" y="38" width="90" height="20" rx="3" fill="{R}"/>'+f'<path d="M{gx+6} 48 H{gx+6+R3.randint(34,52)}" stroke="#000" stroke-opacity=".3" stroke-width="3" stroke-linecap="round"/>'
        for k in range(n): o+=sticky(gx+20+(k%2)*44+tilt(1.5),(92 if heads else 72)+(k//2)*44+tilt(1.5),c,tilt(4),2,40)
    return o

# Collect: the question on a card, and everyone's notes under it.
o=card(40,28,320,56,rx=10)+f'<rect x="64" y="48" width="200" height="16" rx="8" fill="{R}"/>'
o+=''.join(sticky(78+k*62+tilt(3),170+tilt(8),c,tilt(9),lines(),64) for k,c in enumerate(NC))
stage('affinity-mapping-collect',o)

# Post: the notes on the board, in no order yet.
o=card(30,20,340,220,rx=12)
SPOT=[(90,70),(150,58),(232,62),(300,84),(78,140),(160,128),(236,140),(312,160),(110,200),(200,196),(282,214),(266,110)]
o+=''.join(sticky(x+tilt(4),y+tilt(4),NC[k%5],tilt(12),lines(),52) for k,(x,y) in enumerate(SPOT))
stage('affinity-mapping-post',o)

# Cluster: notes that belong together move together.
stage('affinity-mapping-cluster',card(30,20,340,220,rx=12)+groups(64))

# Park: what fits nowhere goes to the parking lot, next to the board.
o=card(20,20,250,220,rx=12)
for g,(c,n) in enumerate(((Y,5),(BL,4))):
    for k in range(n): o+=sticky(64+g*104+(k%2)*44+tilt(1.5),66+(k//2)*48+tilt(1.5),c,tilt(4),2,40)
o+=f'<rect x="290" y="28" width="92" height="204" rx="12" fill="none" stroke="#8a9bb0" stroke-width="4" stroke-dasharray="12 9"/>'
o+=''.join(sticky(336+tilt(4),y,c,tilt(10),2,46) for y,c in ((76,LG),(132,OR),(188,PK)))
stage('affinity-mapping-park',o)

# Name: each cluster gets a heading.
stage('affinity-mapping-name',card(30,20,340,220,rx=12)+groups(64,True))

# The example, with its words: interviews about a team calendar, three named clusters and a parking lot.
CL=[("Finding a time",Y,["I never know when my colleagues are free","Booking a room takes longer than the meeting",
                         "We go back and forth by email to find a slot","Time zones make planning hard"]),
    ("Reminders",BL,["I miss meetings when I'm away from my desk","Too many notifications, so I mute them all",
                     "I want a reminder on my phone"]),
    ("Working on the go",LG,["I check my schedule on the train","The app is hard to use on my phone",
                             "I want to accept invites with one tap"])]
W,H=1800,650
o=f'<rect width="{W}" height="{H}" fill="#fff"/>'+allowed_text(50,72,'Affinity map: interviews about a team calendar',40,B,True,anchor="start")
NW=196; GX=50
for k,(head,c,notes) in enumerate(CL):
    x0=GX+k*440
    o+=f'<rect x="{x0}" y="112" width="416" height="64" rx="8" fill="{R}"/>'+allowed_text(x0+208,155,head,30,'#fff',True)
    for j,txt in enumerate(notes):
        o+=text_sticky(x0+100+(j%2)*216,290+(j//2)*196,c,txt,NW,24)
o+=f'<rect x="1380" y="112" width="370" height="500" rx="16" fill="none" stroke="#8a9bb0" stroke-width="4" stroke-dasharray="16 12"/>'
o+=allowed_text(1565,160,'Parking lot',30,"#5b7290",True)
o+=text_sticky(1565,290,PK,"Our team uses two calendars",NW,24)+text_sticky(1565,486,PK,"Can I see my holidays too?",NW,24)
panel('affinity-mapping-example',o,W,H,white=False)
