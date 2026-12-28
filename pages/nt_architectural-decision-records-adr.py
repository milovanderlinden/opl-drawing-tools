# Architectural Decision Records (ADR): the header, on our board, a timeline of four decision records (our cards with a
# folded corner), each with a bar for its number and a pill in the colour of its status (accepted green, superseded
# grey, proposed orange); the superseded record is faded and struck through, with a dotted arrow to the record that
# replaced it; next to it a signpost where the green sign with a tick (check) is chosen over the grey one.
# The example, the life of a decision record, keeps its words (allowed_text). All in vector (2026-12-28).
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

GREY="#9aabbd"
def record(x,y,status,faded=False,w=470,h=92):
    """A decision record: a white card with a folded top right corner, a bar for its number and a status pill."""
    f=22
    o=f'<g filter="url(#sh)"{" opacity=\".6\"" if faded else ""}><path d="M{x} {y} H{x+w-f} L{x+w} {y+f} V{y+h} H{x}Z" fill="#fff"/>'
    o+=f'<path d="M{x+w-f} {y} V{y+f} H{x+w}" fill="#e3e9f0"/></g>'
    nb=B if not faded else GREY
    o+=f'<rect x="{x+26}" y="{y+24}" width="120" height="20" rx="10" fill="{nb}"/>'
    o+=f'<rect x="{x+168}" y="{y+20}" width="96" height="28" rx="14" fill="{status}"/>'
    o+=f'<rect x="{x+26}" y="{y+62}" width="{w*.48:.0f}" height="12" rx="6" fill="#c7d3df"/>'
    if faded: o+=f'<path d="M{x+16} {y+34} H{x+156}" stroke="{SOFT}" stroke-width="5" stroke-linecap="round"/>'
    return o
SOFT="#8aa0b8"
o=card(240,200,1120,600,rx=20)
X,Y0,DY=420,276,128
o+=f'<path d="M{X-60} {Y0-14} V{Y0+3*DY+106}" stroke="#c7d3df" stroke-width="10" stroke-linecap="round"/>'
for k,(c,faded) in enumerate(((G,False),(GREY,True),(G,False),(R,False))):
    y=Y0+k*DY
    o+=f'<circle cx="{X-60}" cy="{y+46}" r="20" fill="#fff" stroke="{B}" stroke-width="9"/>'+record(X,y,c,faded)
o+=curve(f'M{X+478} {Y0+DY+46} C{X+560} {Y0+DY+60} {X+560} {Y0+2*DY+40} {X+490} {Y0+2*DY+46}',R,7).replace('/>',f' stroke-dasharray="2 14"/>',1)
# the signpost: a pole, the chosen sign (green, pointing right, a tick) over the other (grey, pointing left)
PX=1180
o+=f'<rect x="{PX-9}" y="370" width="18" height="380" rx="9" fill="#8a6a4f"/>'
o+=f'<g filter="url(#sh)"><path d="M{PX-20} 420 H{PX+110} L{PX+150} 465 L{PX+110} 510 H{PX-20}Z" fill="{G}"/></g>'+icon('check',PX+58,465,84,'#fff')
o+=f'<g filter="url(#sh)"><path d="M{PX+20} 540 H{PX-110} L{PX-150} 585 L{PX-110} 630 H{PX+20}Z" fill="#d5dde6"/></g>'
header('architectural-decision-records-illustration',o)

# The example, with its words: the four states of a record, from proposed to accepted, then deprecated or superseded.
def state(x,y,c,head,body,w=400,h=150):
    return (card(x,y,w,h,rx=12)+f'<path d="M{x+6} {y} H{x+12} V{y+h} H{x+6} Q{x} {y+h} {x} {y+h-6} V{y+6} Q{x} {y} {x+6} {y}Z" fill="{c}"/>'
            +allowed_text(x+36,y+56,head,38,B,True,anchor="start")+allowed_lines(x+36,y+104,wrap(body,w-60,25),25,B,anchor="start"))
o=allowed_text(60,82,'The life of a decision record',42,B,True,anchor="start")
o+=state(60,200,R,'Proposed','Written down, and open for review')
o+=state(640,200,G,'Accepted','Agreed and in force; the text no longer changes')
o+=state(1240,120,GREY,'Deprecated','No longer relevant')+state(1240,335,GREY,'Superseded','Replaced by a newer decision: ADR-0007')
dot=lambda x,y:f'<circle cx="{x}" cy="{y}" r="9" fill="#5b7fa6"/>'
o+=f'<path d="M470 275 H630" {st(6,"#7d93ab")}/>'+dot(630,275)
o+=f'<path d="M1050 255 L1230 195 M1050 300 L1230 410" {st(6,"#7d93ab")}/>'+dot(1230,195)+dot(1230,410)
panel('architectural-decision-records-lifecycle',o,1700,520,white=False)
