# Virtual Office: the header and the panels, a picture of a ship as the office, its areas circled and the team's
# sticky notes placed in them; the stages Picture, Areas, Place and Return. The notes are our sticky notes.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
SEA='#4fb3d9'
def waves(x1,x2,y,c="#fff",w=6):
    d=f'M{x1} {y}'+''.join(f' q20 -16 40 0' for _ in range(int((x2-x1)/40)))
    return f'<path d="{d}" {st(w,c)}/>'
def boat(cx,cy,s=1):
    # hull, mast, sail, flag, wheel
    o=f'<rect x="{cx-330*s:.0f}" y="{cy+40*s:.0f}" width="{660*s:.0f}" height="{250*s:.0f}" fill="{SEA}" rx="{10*s:.0f}"/>'
    o+=f'<path d="M{cx-300*s:.0f} {cy+40*s:.0f} H{cx+300*s:.0f} L{cx+230*s:.0f} {cy+150*s:.0f} H{cx-230*s:.0f}Z" fill="#a0522d" stroke="{B}" stroke-width="{6*s:.0f}" stroke-linejoin="round"/>'
    o+=''.join(f'<circle cx="{cx+k*90*s:.0f}" cy="{cy+92*s:.0f}" r="{16*s:.0f}" fill="#ffe9a8" stroke="{B}" stroke-width="{4*s:.0f}"/>' for k in (-2,-1,0,1,2))
    o+=f'<path d="M{cx} {cy+40*s:.0f} V{cy-300*s:.0f}" {st(10*s,B)}/>'
    o+=f'<path d="M{cx+10*s:.0f} {cy-270*s:.0f} Q{cx+200*s:.0f} {cy-130*s:.0f} {cx+10*s:.0f} {cy+10*s:.0f}Z" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}"/>'
    o+=f'<path d="M{cx-10*s:.0f} {cy-220*s:.0f} Q{cx-150*s:.0f} {cy-110*s:.0f} {cx-10*s:.0f} {cy+10*s:.0f}Z" fill="#f4f6f8" stroke="{B}" stroke-width="{5*s:.0f}"/>'
    o+=f'<path d="M{cx} {cy-300*s:.0f} L{cx+60*s:.0f} {cy-284*s:.0f} L{cx} {cy-268*s:.0f}Z" fill="{R}"/>'
    o+=f'<rect x="{cx-30*s:.0f}" y="{cy-250*s:.0f}" width="{60*s:.0f}" height="{24*s:.0f}" rx="{4*s:.0f}" fill="{B}"/>'  # crow's nest
    wx=cx-240*s; wy=cy+10*s
    o+=f'<circle cx="{wx:.0f}" cy="{wy:.0f}" r="{30*s:.0f}" {st(7*s,B)}/>'+''.join(f'<path d="M{wx-40*s*c:.0f} {wy-40*s*d:.0f} L{wx+40*s*c:.0f} {wy+40*s*d:.0f}" {st(5*s,B)}/>' for c,d in ((1,0),(0,1),(.7,.7),(.7,-.7)))
    o+=waves(cx-330*s,cx+330*s,cy+180*s,"#fff",5*s)+waves(cx-310*s,cx+310*s,cy+240*s,"#fff",5*s)
    return o
ZONES=lambda cx,cy,s:[(cx,cy-238*s,70*s),(cx+90*s,cy-120*s,70*s),(cx-240*s,cy+10*s,60*s),(cx+180*s,cy+92*s,70*s),(cx-180*s,cy+92*s,70*s),(cx+250*s,cy+225*s,60*s)]
def zones(cx,cy,s): return ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="none" stroke="{R}" stroke-width="{5*s:.0f}" stroke-dasharray="{14*s:.0f} {10*s:.0f}"/>' for x,y,r in ZONES(cx,cy,s))
def note(x,y,w,h,c,r=0,lines=2):
    """Our sticky note (lib.sticky), w by h with its top left at x y, turned r degrees, with two lines of writing."""
    return sticky(x+w/2,y+h/2,c,r,2,w,h)
NC=[Y,PK,G,BL,OR,Y,PK,BL]
def notes(cx,cy,s,counts=(2,1,1,3,2,1)):
    o='';k=0
    for (x,y,r),n in zip(ZONES(cx,cy,s),counts):
        for j in range(n):
            w=46*s; ox=(j-(n-1)/2)*w*1.1
            o+=note(x+ox-w/2,y-w/2,w,w,NC[k%len(NC)],[-6,4,-3,7][k%4],0);k+=1
    return o
header('virtual-office-illustration',boat(800,505,1.1)+notes(800,505,1.1))
panel('virtual-office-areas',boat(600,450,1.0)+zones(600,450,1.0))
panel('virtual-office-team',boat(600,450,1.0)+zones(600,450,1.0)+notes(600,450,1.0))
# stages
frame=f'<rect x="110" y="50" width="180" height="150" rx="8" fill="#fff" stroke="{B}" stroke-width="8"/><path d="M122 188 L180 110 L220 160 L245 135 L278 188Z" fill="{G}"/><circle cx="250" cy="90" r="16" fill="{Y}"/>'
stage('virtual-office-picture',frame)
ar=frame+''.join(f'<circle cx="{x}" cy="{y}" r="30" fill="none" stroke="{R}" stroke-width="5" stroke-dasharray="12 8"/>' for x,y in ((160,95),(240,160)))
stage('virtual-office-areas-stage',ar)
pl=frame+''.join(f'<circle cx="{x}" cy="{y}" r="30" fill="none" stroke="{R}" stroke-width="5" stroke-dasharray="12 8"/>' for x,y in ((160,95),(240,160)))+note(220,140,40,40,Y,-6,0)+note(140,75,40,40,PK,5,0)
stage('virtual-office-place',pl)
cyc=f''+carrow(201,130,70,-90,192,B,12)+f''+note(178,108,44,44,Y,-6,0)
stage('virtual-office-return',cyc)
