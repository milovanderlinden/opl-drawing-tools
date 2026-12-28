# Burnup Chart: the header, a release burnup on our board: the work done (green) rises towards the scope (blue),
# which steps up twice; a dashed forecast meets the scope at the green flag (triangle-flag); two of our sticky notes and
# the pencil (edit-pencil) next to it, and a plus badge (plus-circle-solid) where work is added; and the
# stages Draw the scope, Track the work done, Move the scope and Forecast. The example keeps its text (allowed_text),
# all in vector (2026-12-28), as the earlier image had it.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

DONE=[0,.1,.19,.29,.38,.47,.57]           # the work done at the end of each sprint, as a share of the chart's height
SCOPE=[(0,.66),(3,.66),(3,.8),(6,.8),(6,.86),(10,.86)]   # the scope: it steps up after sprint 3 and after sprint 6
def xy(x0,y0,x1,y1,k,v,n=10): return (x0+(x1-x0)*k/n,y1-(y1-y0)*v)
def scope(x0,y0,x1,y1,steps=SCOPE,w=8): return chart_line([xy(x0,y0,x1,y1,k,v) for k,v in steps],B,w,dots=False)
def done(x0,y0,x1,y1,n=len(DONE),w=8): return chart_line([xy(x0,y0,x1,y1,k,v) for k,v in enumerate(DONE[:n])],G,w)
def forecast(x0,y0,x1,y1,w=8):
    """The dashed forecast from the last sprint done to where it meets the final scope, and the flag there."""
    k0,v0=len(DONE)-1,DONE[-1]; rate=(DONE[-1]-DONE[0])/k0; k1=k0+(SCOPE[-1][1]-v0)/rate
    a,b=xy(x0,y0,x1,y1,k0,v0),xy(x0,y0,x1,y1,k1,SCOPE[-1][1])
    return chart_line([a,b],G,w*.7,dash=f"{w*1.6:.0f} {w*1.4:.0f}"),b

# Header: on our board, the chart with the plus badge where work is added, two of our sticky notes and the pencil.
X0,Y0,X1,Y1=340,270,1020,730
o=card(240,200,1120,600,rx=20)+chart_area(X0,Y0,X1,Y1,w=8,ticks=True)
f,end=forecast(X0,Y0,X1,Y1,9)
o+=scope(X0,Y0,X1,Y1)+f+done(X0,Y0,X1,Y1,w=9)+flag_pole(end[0],end[1],120,G,G)
o+=disc_badge('plus-circle-solid',X0+(X1-X0)*.3,xy(X0,Y0,X1,Y1,3,.8)[1]-48,BADGE,P)   # the work added, where the scope steps up
o+=sticky(1190,330,LG,-3,3,NOTE)+sticky(1190,450,Y,3,2,NOTE)
o+=pencil(1205,650,120)
header('burnup-chart-illustration',o)

# The stages, on a small canvas.
SX0,SY0,SX1,SY1=72,46,340,200
def base(): return card(22,16,356,228,rx=12)+chart_area(SX0,SY0,SX1,SY1,w=5)
FLAT=[(0,.66),(10,.66)]
stage('burnup-chart-scope',base()+scope(SX0,SY0,SX1,SY1,FLAT,5))
p=xy(SX0,SY0,SX1,SY1,4,DONE[4])
stage('burnup-chart-done',base()+scope(SX0,SY0,SX1,SY1,FLAT,5)+done(SX0,SY0,SX1,SY1,5,5)+pencil(p[0]+18,p[1]+26,115,.32))
stage('burnup-chart-change',base()+scope(SX0,SY0,SX1,SY1,SCOPE[:4]+[(10,.8)],5)+done(SX0,SY0,SX1,SY1,6,5)+disc_badge('plus-circle-solid',SX0+(SX1-SX0)*.3,49,BADGE_ST,P))
f,end=forecast(SX0,SY0,SX1,SY1,5)
stage('burnup-chart-forecast',base()+scope(SX0,SY0,SX1,SY1,w=5)+f+done(SX0,SY0,SX1,SY1,w=5)+flag_pole(end[0],end[1],60,G,G))

# The release burnup example, all in vector: a title bar, the chart with stories (0 to 60) against sprints (0 to 10),
# the scope moved up twice with its callouts, the work done per sprint, the forecast to the flag, and the legend.
X0,XS,Y0,YS=130,96,690,9                                     # sprint 0 at x 130, 96 a sprint; 0 stories at y 690, 9 a story
px=lambda sp:X0+sp*XS; py=lambda n:Y0-n*YS
o='<rect width="1200" height="820" fill="#fff"/>'+f'<rect width="1200" height="84" fill="{B}"/>'
o+=allowed_text(600,57,'Release burnup',38,'#fff',True)
o+=''.join(f'<path d="M{px(k)} {py(60)} V{Y0}" stroke="#dae0e4" stroke-width="2"/>' for k in range(1,11))
o+=''.join(f'<path d="M{X0} {py(n)} H{px(10)}" stroke="#dae0e4" stroke-width="2"/>' for n in (12,24,36,48,60))
o+=f'<path d="M{X0} {py(60)-12} V{Y0} H{px(10)+14}" {st(7,B)}/>'
o+=''.join(allowed_text(X0-16,py(n)+9,str(n),27,B,anchor="end") for n in (0,20,40,60))
o+=''.join(allowed_text(px(k),735,str(k),26,B) for k in range(1,11))
o+=allowed_text(610,778,'Sprint',27,B)
o+=f'<g transform="rotate(-90 36 420)">'+allowed_text(36,429,'Stories',27,B)+'</g>'
SC=[(0,40),(3,40),(3,48),(6,48),(6,52),(10.03,52)]
o+=f'<path d="M'+' L'.join(f'{px(a):.0f} {py(n):.0f}' for a,n in SC)+f'" {st(7,B)}/>'
DONE=[0,5,10,16,21,27,32,38]
o+=f'<path d="M{px(7)} {py(38)} L{px(9.6):.0f} {py(52)}" {st(6,G)} stroke-dasharray="16 12"/>'
o+=f'<path d="M'+' L'.join(f'{px(k)} {py(n)}' for k,n in enumerate(DONE))+f'" {st(7,G)}/>'
o+=''.join(f'<circle cx="{px(k)}" cy="{py(n)}" r="8" fill="#fff" stroke="{G}" stroke-width="4"/>' for k,n in enumerate(DONE))
def callout(cx,cy,label):
    return f'<rect x="{cx-85}" y="{cy-24}" width="170" height="48" rx="9" fill="#fff" stroke="{R}" stroke-width="3"/>'+allowed_text(cx,cy+10,label,27,R,True)
o+=callout(433,218,'+8 stories')+callout(721,182,'+4 stories')
o+=f'<rect x="790" y="500" width="290" height="149" rx="9" fill="#fff" stroke="#dae0e4" stroke-width="3"/>'
for k,(c,label,dash) in enumerate(((B,'Scope',None),(G,'Done',None),(G,'Forecast','14 10'))):
    y=538+k*42
    o+=f'<path d="M813 {y} H893" {st(6,c)}'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'+allowed_text(910,y+10,label,28,B,anchor="start")
o+=flag_pole(1051.5,218.5,120,G,G)
panel('burnup-chart-example',o,1200,820,white=False)
