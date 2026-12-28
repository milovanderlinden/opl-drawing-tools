# Agile Health Check: the header, on a blank canvas: a heartbeat line and a heart (heart-solid), and five
# statements, each a coloured label (a bar, not words) with a scale from red to green, the team's dot votes on it
# and an orange marker at the median.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

def pos(v): return 530+80*(v-1)        # a score from 1 to 10 on the scale
ROWS=[(Y,{6:1,7:2,8:3,9:1},8),(BL,{3:1,4:2,5:2,6:1,9:1},5),(PK,{7:1,8:3,9:2,10:1},8),
      (LG,{2:1,3:2,4:2,5:2},4),(OR,{5:1,6:3,7:2,8:1},6)]                  # label colour, votes per score, median
o='<defs><linearGradient id="scale" x1="0" x2="1"><stop offset="0" stop-color="#f4b9a0"/><stop offset=".5" stop-color="#fde39a"/><stop offset="1" stop-color="#c9e6a4"/></linearGradient></defs>'
o+=card(280,170,1040,660,rx=20)          # the same canvas as the Agile Agenda header
o+=f'<path d="M320 256 H530 L560 214 L600 306 L634 234 L658 260 H1160" fill="none" stroke="{R}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
o+=icon('heart-solid',1236,250,124,P)
for i,(c,votes,med) in enumerate(ROWS):
    y=392+i*94
    o+=f'<rect x="320" y="{y-14}" width="170" height="28" rx="4" fill="{c}"/><path d="M338 {y} H{338+(92,104,104,88,92)[i]}" {st(7,"#000")} opacity=".3"/>'
    o+=f'<rect x="530" y="{y-11}" width="720" height="22" rx="11" fill="url(#scale)"/>'
    for v in range(2,10): o+=f'<path d="M{pos(v):.1f} {y-6} V{y+6}" stroke="#fff" stroke-width="2"/>'
    for v,n in votes.items():
        for k in range(n): o+=f'<circle cx="{pos(v):.1f}" cy="{y-24-k*23}" r="9" fill="{B}"/>'
    m=pos(med); o+=f'<path d="M{m:.1f} {y+14} L{m+10:.1f} {y+31} H{m-10:.1f}Z" fill="{R}"/>'
header('agile-health-check-illustration',o)

# The example, with its words (allowed_text): one statement on our card, the two ends of the scale described, the
# votes as dots above a scale from 1 to 10, the median and the outlier marked (2026-12-28).
W,H=1700,760
o=card(40,40,1620,680,rx=22)+allowed_text(850,118,'“Working software is the primary measure of progress.”',40,B,True)
for x,c,head,body in ((80,PK,'1 · Terrible','We report percentages done, but nothing works until the very end.'),
                      (1200,LG,'10 · Great','Every sprint ends with working software that users can try.')):
    o+=card(x,165,420,195,c,rx=6)+allowed_text(x+26,214,head,30,B,True,anchor="start")+allowed_lines(x+26,280,wrap(body,370,26),26,B,anchor="start")
X0,XS,YB=160,153,560
pos=lambda v:X0+(v-1)*XS
o+=f'<defs><linearGradient id="scale" x1="0" x2="1"><stop offset="0" stop-color="#f4b69c"/><stop offset=".5" stop-color="#ffe39a"/><stop offset="1" stop-color="#c9e3a4"/></linearGradient></defs>'
o+=f'<rect x="{X0-10}" y="{YB-18}" width="{pos(10)-X0+20}" height="36" rx="18" fill="url(#scale)"/>'
o+=''.join(f'<path d="M{pos(v)} {YB-18} V{YB+18}" stroke="#fff" stroke-width="3"/>'+allowed_text(pos(v),YB+62,str(v),28,B) for v in range(1,11))
for v,n in ((3,1),(4,2),(5,3),(6,2),(9,1)):
    o+=''.join(f'<circle cx="{pos(v)}" cy="{YB-54-k*36}" r="15" fill="{B}"/>' for k in range(n))
o+=f'<circle cx="{pos(9)}" cy="{YB-54}" r="34" fill="none" stroke="{P}" stroke-width="5" stroke-dasharray="11 7"/>'+allowed_text(pos(9),YB-118,'Outlier: talk about it',27,P,True)
m=pos(5); o+=f'<path d="M{m} {YB+82} L{m+18} {YB+112} H{m-18}Z" fill="{R}"/>'+allowed_text(m,YB+160,'Median: 5',30,R,True)
panel('agile-health-check-example',o,W,H,white=False)
