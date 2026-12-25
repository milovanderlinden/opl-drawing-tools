# Agile Agenda: the header, an agenda for one day on a blank canvas: a column of hours (bars, not numbers),
# two tracks of notes, each with its owner's face (Iconoir emoji), a clock (Iconoir clock), and one note moved
# from its slot to a new one, with a dotted arc.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *

X0,Y0,W,H=280,170,1040,660            # the same canvas as the Agile Health Check header
ROW,TOP=62,300                          # the height of an hour, and the top of the first hour
T1,T2,TW=432,866,326                    # the two tracks: left edges and width
def slot(h): return TOP+h*ROW           # the top of hour h (0 is the first)
def note(x,h,n,c,lines=1,dx=0,dy=0,a=0):
    """A note in hours h to h+n, with its lines and its owner's face at the right."""
    y=slot(h)+6+dy; hh=n*ROW-12; x+=dx
    o=f'<g transform="rotate({a} {x+TW/2} {y+hh/2})"><g filter="url(#sh)"><rect x="{x}" y="{y}" width="{TW}" height="{hh}" rx="4" fill="{c}"/></g>'
    for k in range(lines): o+=f'<path d="M{x+20} {y+22+k*18} H{x+(190 if k==0 else 130)}" {st(7,"#000")} opacity=".28"/>'
    return o+icon('emoji',x+TW-26,y+hh-24,34,B).replace('/>',' fill="#fff"/>',1)+'</g>'

o=card(X0,Y0,W,H,rx=20)
o+=f'<path d="M{X0+36} 270 H{X0+W-36}" {st(4,"#5b7fa6")}/>'                       # under the title row
o+=f'<path d="M{X0+42} 222 H{X0+340}" {st(14,"#3b5f8a")}/>'                        # the title, as a bar
for h in range(1,8): o+=f'<path d="M412 {slot(h)} H{X0+W-36}" stroke="#e3e9f0" stroke-width="2"/>'
o+=f'<path d="M412 274 V{slot(8)+10}" {st(4,"#5b7fa6")}/><path d="M846 274 V{slot(8)+10}" {st(4,"#5b7fa6")}/>'
for h in range(8): o+=f'<path d="M{X0+48} {slot(h)+ROW/2} H{X0+48+(30 if h<1 else 40)}" {st(9,"#9fb0c3")}/>'
for h,n,c,l in [(0,1,PK,1),(1,1,Y,1),(2,2,PK,2),(5,1,LG,1),(6,1,PK,1),(7,1,OR,1)]: o+=note(T1,h,n,c,l)
for h,n,c,l in [(1,2,BL,2),(4,1,BL,1),(5,2,Y,2)]: o+=note(T2,h,n,c,l)
# the empty slot the green note came from, and the note in its new place
o+=f'<rect x="{T2}" y="{slot(3)+6}" width="{TW}" height="{ROW-12}" rx="4" fill="none" stroke="{R}" stroke-width="3" stroke-dasharray="9 7"/>'
o+=f'<path d="M{T2+TW+4} {slot(3)+ROW/2} Q{T2+TW+92} {slot(5)+20} {T2+TW+20} {slot(7)+26}" fill="none" stroke="{R}" stroke-width="6" stroke-dasharray="1 13" stroke-linecap="round"/>'
o+=note(T2,7,1,LG,1,dx=110,dy=14,a=-4)
o+=icon('clock',X0+W-78,220,84,B).replace('/>',' fill="#fff"/>',1)
header('agile-agenda-illustration',o)
