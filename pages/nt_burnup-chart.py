# Burnup Chart: the header, a release burnup on a blank canvas: the work done (green) rises towards the scope
# (blue), which steps up twice; a dashed forecast meets the scope at the Iconoir flag; sticky notes and the pencil
# (Iconoir edit-pencil) next to it, one note with a plus (Iconoir plus-circle-solid) for the work added; and the
# stages Draw the scope, Track the work done, Move the scope and Forecast. The example keeps its text: the earlier image
# is the base (svg/raster/burnup-chart-example-base.webp), and only its flag is drawn again, as the Iconoir flag.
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

# Header: the canvas of Agile Agenda, the chart, two sticky notes and the pencil.
X0,Y0,X1,Y1=380,270,1080,750
o=card(280,170,1040,660,rx=20)+chart_area(X0,Y0,X1,Y1,w=8,ticks=True)
f,end=forecast(X0,Y0,X1,Y1,9)
o+=scope(X0,Y0,X1,Y1)+f+done(X0,Y0,X1,Y1,w=9)+flag_pole(end[0],end[1],120,B,G)
o+=sticky(1210,300,LG,-3,3,NOTE,NOTE)+sticky(1214,392,Y,3,0,NOTE,NOTE)+part('plus-circle-solid',1214-22,392-22,44,44,P)
o+=pencil(1160,770,120)
header('burnup-chart-illustration',o)

# The stages, on a small canvas.
SX0,SY0,SX1,SY1=72,46,340,200
def base(): return card(22,16,356,228,rx=12)+chart_area(SX0,SY0,SX1,SY1,w=5)
FLAT=[(0,.66),(10,.66)]
stage('burnup-chart-scope',base()+scope(SX0,SY0,SX1,SY1,FLAT,5))
p=xy(SX0,SY0,SX1,SY1,4,DONE[4])
stage('burnup-chart-done',base()+scope(SX0,SY0,SX1,SY1,FLAT,5)+done(SX0,SY0,SX1,SY1,5,5)+pencil(p[0]+6,p[1]+4,115,.32))
stage('burnup-chart-change',base()+scope(SX0,SY0,SX1,SY1,SCOPE[:4]+[(10,.8)],5)+done(SX0,SY0,SX1,SY1,6,5)+f'<g filter="url(#sh)"><circle cx="{SX0+(SX1-SX0)*.3:.0f}" cy="49" r="19" fill="#fff"/></g>'+part('plus-circle-solid',SX0+(SX1-SX0)*.3-19,30,38,38,P))
f,end=forecast(SX0,SY0,SX1,SY1,5)
stage('burnup-chart-forecast',base()+scope(SX0,SY0,SX1,SY1,w=5)+f+done(SX0,SY0,SX1,SY1,w=5)+flag_pole(end[0],end[1],60,B,G))

# The release burnup example: the old flag covered in white (with the grid line behind it drawn again), and the
# Iconoir flag in its place, its pole on the end of the scope line.
o='<image href="raster/burnup-chart-example-base.webp" x="0" y="0" width="1200" height="820"/>'
o+='<rect x="1044" y="118" width="62" height="93" fill="#fff"/><path d="M1089.5 150 V211" stroke="#dae0e4" stroke-width="2"/>'
o+=flag_pole(1051.5,218.5,120,B,G)
panel('burnup-chart-example',o,1200,820,white=False)
