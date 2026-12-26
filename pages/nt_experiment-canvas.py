# Experiment Canvas: the header, a small canvas; the canvas redrawn without words, with sticky notes; the four parts
# of the hypothesis (if, by, will, because); deciding together (success, partial success, failure); and a stage for each
# of the eight sections.
# Icons from Material Design Icons (the parts of these names): group, flask, warning-circle-solid, clipboard-check, check-circle-solid, xmark-circle-solid,
# test-tube, calendar, triangle-flag, settings-filled, graph-up, heart-solid, refresh and plus-circle-solid.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

D="#2b3a4a"
NOTES=(Y,PK,BL,LG,OR,Y,BL,PK,LG)   # the colours of the sticky notes, in turn
def filled(name,x,y,w,c,f):
    """A fill-able part, w wide and centred at x y, with lines in c and filled with f."""
    return icon(name,x,y,w,c).replace('/>',f' fill="{f}"/>',1)
def ic(kind,x,y,w):
    """The symbol of a section of the canvas, about w wide, centred at x y."""
    if kind=='scientists': return icon('group',x-.12*w,y,w,SKIN[1])+filled('flask',x+.5*w,y+.14*w,.5*w,B,G)
    if kind=='problem': return icon('warning-circle-solid',x,y,w,R)
    if kind=='outcome': return icon('clipboard-check',x,y,w,B)
    if kind=='hypothesis': return ''.join(f'<rect x="{_n(x-.45*w)}" y="{_n(y-.42*w+k*.24*w)}" width="{_n(.9*w)}" height="{_n(.17*w)}" rx="{_n(.05*w)}" fill="{c}"/>' for k,c in enumerate((Y,BL,LG,PK)))
    if kind=='results': return icon('check-circle-solid',x-.34*w,y,.62*w,G)+icon('xmark-circle-solid',x+.34*w,y,.62*w,R)
    if kind=='people': return icon('group',x,y,w,SKIN[0])
    if kind=='litmus': return ''.join(filled('test-tube',x+(k-1)*.48*w,y,w*.85,B,c) for k,c in enumerate((R,G,PK)))
    if kind=='trials': return filled('calendar',x,y,w,B,'#fff')
    return ''
GRID=[['scientists','problem','outcome'],['hypothesis',None,'results'],['people','litmus','trials']]
def canvas(x0,y0,w,h,notes=False,s=1):
    """The canvas in the box x0 y0 w h: three by three sections, each with its symbol, and the experiment in the middle.
    notes adds sticky notes to the outer columns, in the standard size NOTE when cw is 360; s scales the lines."""
    cw,ch=w/3,h/3
    o=f'<g filter="url(#sh)"><rect x="{_n(x0)}" y="{_n(y0)}" width="{_n(w)}" height="{_n(h)}" rx="10" fill="#fff" stroke="{D}" stroke-width="{_n(4*s)}"/></g>'
    o+=f'<path d="M{_n(x0+cw)} {_n(y0)} V{_n(y0+h)} M{_n(x0+2*cw)} {_n(y0)} V{_n(y0+h)} M{_n(x0)} {_n(y0+ch)} H{_n(x0+w)} M{_n(x0)} {_n(y0+2*ch)} H{_n(x0+w)}" {st(3*s,D)}/>'
    iw=.42*ch
    for r,row in enumerate(GRID):
        for c,k in enumerate(row):
            if not k: continue
            o+=ic(k,x0+cw*c+cw*.5,y0+ch*r+ch*(.6 if r==2 and c==1 else .36),iw)
            if notes and c!=1:
                n=2 if (r+c)%2 else 3
                for j in range(n):
                    k=r*3+c+j; nw=NOTE*cw/360
                    o+=sticky(x0+cw*c+cw*(.285+j*.22)+(k*7%9-4)*cw/360,y0+ch*r+ch*(.76+(k*5%7-3)*.012),
                              NOTES[k%len(NOTES)],(k*11%13)-6,(2,3,0,2,3)[k%5],nw,nw)
    o+=f'<rect x="{_n(x0+cw*.82)}" y="{_n(y0+ch*.9)}" width="{_n(cw*1.36)}" height="{_n(ch*1.2)}" rx="{_n(40*s)}" fill="#eef3f8" stroke="{D}" stroke-width="{_n(4*s)}"/>'
    o+=filled('flask',x0+w/2,y0+h/2-.2*ch,.5*ch,B,"#8a63c8")
    o+=f'<rect x="{_n(x0+w/2-cw*.45)}" y="{_n(y0+h/2+.16*ch)}" width="{_n(cw*.9)}" height="{_n(.11*ch)}" rx="{_n(6*s)}" fill="#fff" stroke="{D}" stroke-width="{_n(3*s)}"/>'
    return o
header('experiment-canvas-illustration',canvas(440,190,720,620,False,1.1))
panel('experiment-canvas-canvas',canvas(60,40,1080,720,True,1.3))

# The hypothesis: if (the flag of the goal), by (a cog), will (a rising line) and because (a heart).
o=''
for k,(c,sym) in enumerate(((Y,lambda x,y:filled('triangle-flag',x,y,96,B,R)),(BL,lambda x,y:icon('settings-filled',x,y,96,B)),
                             (LG,lambda x,y:icon('graph-up',x,y,96,G)),(PK,lambda x,y:icon('heart-solid',x,y,96,R)))):
    y=110+k*165; yc=y+65
    o+=f'<g filter="url(#sh)"><rect x="260" y="{y}" width="680" height="130" rx="10" fill="{c}"/></g>'+sym(350,yc)
    o+=''.join(f'<rect x="440" y="{yc-30+j*36}" width="{[400,300][j]}" height="18" rx="9" fill="#ffffff99"/>' for j in range(2))
panel('experiment-canvas-hypothesis',o)

# Deciding together: success, partial success and failure.
o=card(40,140,340,520)+card(430,140,340,520)+card(820,140,340,520)
o+=icon('check-circle-solid',210,300,150,G)+''.join(icon('group',130+k*80,540,96,SKIN[k]) for k in range(3))
o+=icon('refresh',600,300,190,Y)+canvas(530,450,140,120,False,.18)
o+=icon('xmark-circle-solid',990,300,150,R)+canvas(920,450,140,120,False,.18)+icon('plus-circle-solid',1070,455,64,G)
panel('experiment-canvas-decide',o)

# A stage for each of the eight sections.
for k in ['problem','people','outcome','hypothesis','results','litmus','trials','scientists']:
    stage('experiment-canvas-s-'+k,ic(k,200,130,150))
