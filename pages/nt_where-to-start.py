# Where to Start: the author's five boards and the diagram, redrawn in vector with their words (allowed_text,
# fit_sticky) on our sticky notes (2026-12-28): how is your operation, the group session prioritisation, what is your
# strategy, value and pain, and the diagram of four overlapping circles.
# Run from the website root. An SVG that already exists in svg/ is kept: delete it to draw it again.
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
TB="#2a8fd0"; LY="#fff3a6"; RD="#f07f8f"
def title(x0,y0,x1,y1,s,fs): return f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{TB}"/>'+allowed_text((x0+x1)/2,(y0+y1)/2+fs*.36,s,fs,"#fff")
def sheet(w,h): return card(4,4,w-8,h-8,rx=4)
def note(x,y,c,s,w,fs): return fit_sticky(x,y,c,s,w,fs,0,B)
LN='stroke="#9aabbd" stroke-width="1.2" fill="none"'
# How is your operation?
o=sheet(800,709)+title(12,12,330,64,"How is your operation?",24)
o+=f'<path d="M145 268 H680" {LN}/><path d="M206 290 V438 M408 290 V438 M607 290 Q575 360 573 438 M607 290 Q640 360 641 438" {LN}/>'
for k,x in enumerate((112,314,508,707)): o+=note(x,265,Y,f"System {k+1}",66,15)+note(x,358,BL,"What is it used for?",66,13)
for x in (206,408,607): o+=note(x,265,LY,"Process",56,11)
for x in (206,408,573,641): o+=note(x,466,OR,"User Areas",56,16)
panel('where-to-start-operation-board',f'<g transform="scale(2)">{o}</g>',1600,1418)
# Group session prioritisation.
o=sheet(800,462)+title(8,6,232,40,"Group session prioritization?",16)
for (x,n,bx,by) in ((188,3,232,265),(338,1,382,265),(480,5,520,270),(620,1,662,270)):
    o+=note(x,222,Y,f"System {(188,338,480,620).index(x)+1}",100,22)+f'<circle cx="{bx}" cy="{by}" r="23" fill="{B}" stroke="#fff" stroke-width="2"/>'+allowed_text(bx,by+7,str(n),19,"#fff",True)
panel('where-to-start-prioritisation-board',f'<g transform="scale(2)">{o}</g>',1600,924)
# What is your strategy?
o=sheet(800,570)+title(10,10,262,52,"What is your strategy?",21)
o+=f'<path d="M30 296 H756" stroke="{B}" stroke-width="1.4" stroke-dasharray="4 4" {HEAD}/>'
o+=''.join(allowed_text(x,y,l,21,B,True) for x,y,l in ((100,166,"3 Months"),(511,166,"12 Months"),(295,452,"6 Months"),(738,452,"18 Months")))
o+=''.join(note(x,y,BL,"Improvement Desires",44,7) for x,y in ((234,266),(563,266),(48,334),(367,334),(750,334)))
panel('where-to-start-strategy-timeline',f'<g transform="scale(2)">{o}</g>',1600,1139)
# What is the value of a system or process? What is your pain?
o=sheet(800,567)+title(8,8,408,48,"What is the value of a system or process?",19)+title(538,10,788,52,"What is your pain?",19)
for k,(sx,sy,x0,ys) in enumerate(((78,185,165,(148,198,252)),(517,190,609,(138,188,240)),(78,433,165,(395,445,497)),(517,438,609,(385,435,488)))):
    o+=note(sx,sy,Y,f"System {k+1}",106,28)
    for i in range(4):
        x=x0+i*44
        o+=note(x,ys[0],LG,"System / Process Value",41,7.5)+note(x,ys[1],RD,"Pain Points",41,11)
        o+=note(x,ys[2],BL,("Improvement Desires" if i==0 else "Desire") if k==0 else "Desires",41,10)
panel('where-to-start-value-pain-board',f'<g transform="scale(2)">{o}</g>',1600,1133)
# The diagram.
o=allowed_text(330,130,"WHERE TO START?",40,B,True)
for cx,cy,r,c in ((337,350,175,"#ffcf5c"),(205,480,170,"#8cc152"),(465,480,165,"#4fb3a5"),(337,600,175,"#d9474f")):
    o+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" opacity=".8" stroke="#fff" stroke-width="3"/>'
o+=allowed_lines(337,258,["HOW IS YOUR","OPERATION?"],12.5,B,True)+allowed_lines(118,472,["WHAT IS YOUR","STRATEGY?"],12.5,"#fff",True)
o+=allowed_lines(553,472,["WHAT IS THE","VALUE OF SYSTEM","OR PROCESS?"],12.5,"#fff",True)+allowed_lines(332,690,["WHAT IS YOUR","PAIN?"],12.5,"#fff",True)
o+=allowed_text(334,474,"TRANSFORMATION",14.5,"#fff",True)
for x,y,rot,ls in ((222,372,45,["DESIGN","THINKING"]),(418,380,-45,["CULTURE"]),(240,585,-45,["DEVOPS"]),(425,585,45,["TECHNOLOGY"])):
    o+=f'<g transform="rotate({rot} {x} {y})">'+allowed_lines(x,y,ls,12,"#fff",True)+'</g>'
panel('where-to-start-venn-diagram',f'<g transform="scale(1.5) translate(0 -36)">{o}</g>',1000,1150)
