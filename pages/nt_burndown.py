# Burndown: the header, a sprint burndown on a blank canvas: the work left (orange) follows the dashed target line
# down to zero, where the flag marks the end of the sprint, with sticky notes and the pencil (edit-pencil)
# next to it; the stages Draw the axes, Draw the target line, Burn it down and Talk about it (chat-bubble-question);
# and the four shapes. Bars stand in for the numbers and days. The example keeps its words (allowed_text); the photo is kept.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
from lib import _n

LEFT=[1,.93,.86,.86,.72,.6,.52,.38,.22,.1,0]      # the work left at the start of each day, and at the end
def pts(x0,y0,x1,y1,vals,n=10): return [(x0+(x1-x0)*k/n,y1-(y1-y0)*v) for k,v in enumerate(vals)]
DASH="#5b7fa6"

# Header: the canvas of Agile Agenda, the chart, two sticky notes and the pencil.
X0,Y0,X1,Y1=380,270,1080,750
o=card(280,170,1040,660,rx=20)+chart_area(X0,Y0,X1,Y1,w=8,ticks=True)
o+=chart_line([(X0,Y0),(X1,Y1)],DASH,5,dash="16 14")+chart_line(pts(X0,Y0,X1,Y1,LEFT),R,9)
o+=flag_pole(X1,Y1,120,B,G)
o+=sticky(1210,300,Y,-3,3,NOTE,NOTE)+sticky(1214,392,BL,3,2,NOTE,NOTE)
o+=pencil(1160,770,120)
header('burndown-illustration',o)

# The stages, on a small canvas.
SX0,SY0,SX1,SY1=72,46,340,200
def base(ticks=True): return card(22,16,356,228,rx=12)+chart_area(SX0,SY0,SX1,SY1,w=5,ticks=ticks)
TARGET=chart_line([(SX0,SY0),(SX1,SY1)],DASH,3.5,dash="10 9")
stage('burndown-axes',base())
stage('burndown-target',base()+TARGET)
p=pts(SX0,SY0,SX1,SY1,LEFT[:5])
stage('burndown-track',base()+TARGET+chart_line(p,R,5)+pencil(p[-1][0]+6,p[-1][1]+4,115,.32))
stage('burndown-discuss',base()+TARGET+chart_line(pts(SX0,SY0,SX1,SY1,LEFT[:7]),R,5)+icon('chat-bubble-question',308,92,76,B).replace('/>',' fill="#fff"/>',1))

# The shapes.
def badge(name,x,y,r=19,c=P): return f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/></g>'+part(name,x-r,y-r,2*r,2*r,c)
def disc(x,y,body,c=P,r=19): return f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/></g>'+body
def shape(name,vals,mark=''):
    stage('burndown-shape-'+name,base(False)+TARGET+chart_line(pts(SX0,SY0,SX1,SY1,vals),R,5,dots=False)+mark)
shape('on-track',[1,.9,.8,.7,.62,.52,.41,.3,.2,.1,0])
shape('late',[1,1,.98,.98,.95,.88,.74,.52,.32,.17,.1])
shape('scope',[1,.9,.8,.74,.94,.85,.76,.66,.54,.44,.34],badge('plus-circle-solid',162,70))
shape('flat',[1,.88,.76,.76,.76,.76,.76,.76,.54,.3,.08],disc(250,62,icon('pause-solid',250,62,24,'#fff')))

# The example, with its words (allowed_text): the task burndown of sprint 2, all in vector (2026-12-28): a green title
# bar, tasks left (0 to 30) against the days, the dashed target, the actual tasks left per half day, and the legend.
X0,XS,Y0,YS=130,104,690,16.6                        # x 130 at the start, 104 a half day; 0 tasks at y 690, 16.6 a task
px=lambda k:X0+k*XS; py=lambda n:Y0-n*YS
o='<rect width="1200" height="820" fill="#fff"/>'+f'<rect width="1200" height="84" fill="{G}"/>'
o+=allowed_text(600,57,'Sprint 2 task burndown',40,'#fff',True)
o+=''.join(f'<path d="M{px(k)} {py(30)-12} V{Y0}" stroke="#dae0e4" stroke-width="2"/>' for k in range(1,11))
o+=''.join(f'<path d="M{X0} {py(n)} H{px(10)}" stroke="#dae0e4" stroke-width="2"/>' for n in (5,10,15,20,25))
o+=f'<path d="M{X0} {py(31)-16} V{Y0} H{px(10)+14}" {st(8,B)}/>'
o+=''.join(allowed_text(X0-18,py(n)+10,str(n),30,B,anchor="end") for n in (0,10,20,30))
o+=''.join(allowed_text(px(k),740,d,30,B) for k,d in ((1,'Wed'),(3,'Thu'),(5,'Fri'),(7,'Mon'),(9,'Tue')))
o+=f'<g transform="rotate(-90 40 430)">'+allowed_text(40,440,'Tasks left',29,B)+'</g>'
o+=f'<path d="M{X0} {py(31)} L{px(10)} {Y0}" {st(5,"#5b7290")} stroke-dasharray="18 12"/>'
LEFT_=[31,29,27,26,20.5,17,14,10.5,7.5,4.5,3.5]
o+=f'<path d="M'+' L'.join(f'{px(k)} {py(n):.1f}' for k,n in enumerate(LEFT_))+f'" {st(9,R)}/>'
o+=''.join(f'<circle cx="{px(k)}" cy="{py(n):.1f}" r="10" fill="#fff" stroke="{R}" stroke-width="5"/>' for k,n in enumerate(LEFT_))
o+=f'<rect x="800" y="140" width="300" height="110" rx="12" fill="#fff" stroke="#dae0e4" stroke-width="3"/>'
for k,(c,label,dash) in enumerate((("#5b7290",'Target','16 10'),(R,'Actual',None))):
    y=178+k*42
    o+=f'<path d="M824 {y} H904" {st(6 if dash else 9,c)}'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'+allowed_text(922,y+10,label,30,B,anchor="start")
panel('burndown-example',o,1200,820,white=False)
