# Backlog Refinement: the header, a pile of ideas with the pencil (the same pile as
# 10 for 10, lib.idea_pile), an arrow, and the ordered backlog: the top three items ready, the rest not yet.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

o=idea_pile()
o+=big_arrow(820,500,914,500)
ROWS=[(Y,270,200,True),(BL,220,260,True),(LG,250,170,True),(PK,200,140,False),(OR,230,110,False)]
for i,(c,l1,l2,ready) in enumerate(ROWS):
    y=222+i*115
    f="#fff" if ready else "#f7f9fb"
    o+=f'<g filter="url(#sh)"><rect x="950" y="{y}" width="480" height="94" rx="8" fill="{f}"/></g>'
    o+=f'<path d="M958 {y} H950 Q950 {y} 950 {y+8} V{y+86} Q950 {y+94} 958 {y+94} H970 V{y}Z" fill="{c}"' + ('' if ready else ' opacity=".55"') + '/>'
    o+=f'<path d="M998 {y+34} H{998+l1}" {st(12,"#3b5f8a" if ready else "#6f8aa8")}/><path d="M998 {y+60} H{998+l2}" {st(9,"#b0bfd0" if ready else "#c9d3de")}/>'
    o+=ok(1375,y+47,25) if ready else f'<circle cx="1375" cy="{y+47}" r="22" fill="none" stroke="#b3bfcc" stroke-width="4" stroke-dasharray="7 6" stroke-linecap="round"/>'
header('backlog-refinement-illustration',o)
