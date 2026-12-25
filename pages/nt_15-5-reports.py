# 15/5 Reports: the header and the four stages of the weekly rhythm, drawn from parts: the paper sheet (lib.paper),
# the timers (lib.timer), the Iconoir edit-pencil (lib.pencil), the Iconoir eye (solid) on a white disc, and the arrow of
# 10 for 10 (lib.big_arrow).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

# The eye on its white disc, as on the read stage: on the bottom-right corner of the report.
def eye(x,y,r,w): return f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/></g>'+icon('eye-solid',x,y,w,B)

# Writing: the report with the 15-minute timer on its top left corner and the pencil at its bottom right, w wide with
# its top left corner at x y. The header and the write stage both draw it, so the pencil sits the same on both.
def write(x,y,w=328):
    k=w/328
    return paper(x,y,w)+timer(x-2*k,y+31*k,15,90*k)+pencil(x+267*k,y+432*k,122,PENCIL*k)

# Reading: the report with the 5-minute timer on its top right corner and the eye at its bottom right, drawn the same
# way by the header and the read stage.
def read(x,y,w=328):
    k=w/328
    return paper(x,y,w)+timer(x+330*k,y+34*k,5,74*k)+eye(x+336*k,y+375*k,106*k,231*k)

# Write on the left, read on the right, the arrow centred between the pencil and the second report; the whole drawing
# is shifted by SX to stay centred.
SX=-26; WX=63+SX
o=write(256+WX,260,328)
o+=big_arrow(779+SX,514,934+SX,514)
o+=read(984+SX,260,328)
header('15-5-reports-illustration',o)

# The four stages of the weekly rhythm.
LN="#aebccd"
# 1. Take notes: the week as five days, with notes on the days, and the report day marked.
o=card(70,40,260,180,rx=14)+f'<path d="M70 54 a14 14 0 0 1 14 -14 h232 a14 14 0 0 1 14 14 v24 h-260z" fill="{B}"/>'
for d in range(5):
    x=86+d*48
    o+=f'<rect x="{x}" y="92" width="40" height="114" rx="6" fill="{"#fff" if d==4 else "#eef1f5"}"'+(f' stroke="{R}" stroke-width="5"' if d==4 else '')+'/>'
for d,y,c,r in ((0,120,Y,-4),(1,150,BL,3),(2,118,LG,-2),(3,160,PK,4),(1,112,PK,2),(3,124,Y,-3)):
    o+=sticky(106+d*48,y,c,r,2,30,30)
fitstage('15-5-reports-notes',o)
# 2. Write: the report, the 15-minute timer and the pencil writing.
fitstage('15-5-reports-write',write(140,40,140))
# 3. Read: the report, the 5-minute timer and the eye reading.
fitstage('15-5-reports-read',read(130,40,140))
# 4. Respond: the report's message, and a reply with a tick.
o=f'<g filter="url(#sh)"><path d="M70 40 h170 a16 16 0 0 1 16 16 v62 a16 16 0 0 1 -16 16 h-120 l-28 28 v-28 h-22 a16 16 0 0 1 -16 -16 v-62 a16 16 0 0 1 16 -16z" fill="#fff"/></g>'
o+=''.join(f'<rect x="78" y="{62+k*20}" width="{w}" height="9" rx="4.5" fill="{LN}"/>' for k,w in enumerate((140,100,120)))
o+=f'<g filter="url(#sh)"><path d="M190 120 h120 a16 16 0 0 1 16 16 v52 a16 16 0 0 1 -16 16 h-8 v26 l-28 -26 h-84 a16 16 0 0 1 -16 -16 v-52 a16 16 0 0 1 16 -16z" fill="{B}"/></g>'
o+=check(250,164,1.3,"#fff",11)
fitstage('15-5-reports-respond',o)
