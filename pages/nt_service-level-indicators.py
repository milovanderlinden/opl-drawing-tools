import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
RED="#d9483b"
def gauge(x,y,r,frac=.8,s=1):
    o=f'<path d="M{x-r} {y} A{r} {r} 0 0 1 {x+r} {y}" fill="none" stroke="#c7d3df" stroke-width="{r*.22:.0f}"/>'
    a=math.pi*(1-frac)
    o+=f'<path d="M{x-r} {y} A{r} {r} 0 0 1 {x+r*math.cos(a):.0f} {y-r*math.sin(a):.0f}" fill="none" stroke="{G}" stroke-width="{r*.22:.0f}"/>'
    o+=f'<path d="M{x} {y} L{x+r*.75*math.cos(a):.0f} {y-r*.75*math.sin(a):.0f}" {st(r*.08,B)}/><circle cx="{x}" cy="{y}" r="{r*.1:.0f}" fill="{B}"/>'
    return o
def chart(x,y,w,h,s=1,vals=None,thr=.7,c=G):
    vals=vals or [.92,.95,.9,.94,.96,.6,.93,.95,.97,.94,.96,.95]
    o=card(x,y,w,h)
    px=lambda k: x+30*s+k*(w-60*s)/(len(vals)-1); py=lambda v: y+h-30*s-v*(h-60*s)
    o+=f'<path d="M{x+30*s:.0f} {py(thr):.0f} H{x+w-30*s:.0f}" stroke="{RED}" stroke-width="{3*s:.0f}" stroke-dasharray="{10*s:.0f} {8*s:.0f}"/>'
    o+=f'<path d="M'+' L'.join(f'{px(k):.0f} {py(v):.0f}' for k,v in enumerate(vals))+f'" {st(5*s,c)}/>'
    return o
o=chart(430,260,520,360,1.2)+gauge(1060,520,110,.85)+person(560,720,.9,SKIN[2])+f'<path d="M610 740 H700" {st(6,B)}/><path d="M684 726 L702 740 L684 754" {st(6,B)}/>'+f'<rect x="720" y="700" width="90" height="70" rx="10" fill="{B}"/>'+f'<path d="M820 740 H900" {st(6,B)} stroke-dasharray="10 8"/>'+f'<circle cx="920" cy="740" r="18" fill="{G}"/>'
header('service-level-indicators-illustration',safe(o,1.0,800,500))
# stages
def box(x,y,w=60,h=44,c=B): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/>'
def arr(x1,y,x2,c=B): return f'<path d="M{x1} {y} H{x2}" {st(5,c)}/><path d="M{x2-12} {y-10} L{x2+2} {y} L{x2-12} {y+10}" {st(5,c)}/>'
stage('service-level-indicators-journey',person(70,100,.8,SKIN[2])+''.join(f'<circle cx="{160+k*80}" cy="130" r="22" fill="{[BL,LG,Y][k]}"/>' for k in range(3))+arr(110,130,132)+arr(184,130,212)+arr(264,130,292)+check(320,130,.8,G,6))
stage('service-level-indicators-components',box(50,60)+box(170,40)+box(170,140)+box(290,90)+f'<path d="M110 82 L170 62 M110 82 L170 162 M230 62 L290 112 M230 162 L290 112" {st(4,"#9aa9b8")}/>')
stage('service-level-indicators-define',gauge(200,170,110,.75))
stage('service-level-indicators-data',person(70,100,.8,SKIN[2])+arr(110,130,170)+box(180,100,90,64)+f'<circle cx="150" cy="130" r="16" fill="none" stroke="{OR}" stroke-width="5"/><path d="M150 114 V60 H300" {st(4,OR)} stroke-dasharray="8 6"/>'+f'<rect x="300" y="40" width="60" height="40" rx="6" fill="#fff"/>')
stage('service-level-indicators-baseline',chart(50,30,300,200,.6,[.8,.82,.78,.85,.83,.84,.81,.86],.7,B))
stage('service-level-indicators-iterate',chart(50,30,230,200,.5)+f'<path d="M320 190 Q370 120 320 60" {st(6,G)}/><path d="M314 82 L318 58 L340 68" {st(6,G)}/>')
# example panel
o=person(100,250,1.2,SKIN[2])+arr(160,300,230)
for k,c in enumerate((BL,LG,Y)):
    x=260+k*200
    o+=card(x,200,150,200)+f'<rect x="{x}" y="200" width="150" height="34" rx="14" fill="{B}"/>'
    if k==0: o+=lock(x+75,320,1.0)
    if k==1: o+=''.join(f'<rect x="{x+20}" y="{260+j*36}" width="110" height="20" rx="6" fill="#e3ebf2"/>' for j in range(3))
    if k==2: o+=f'<rect x="{x+20}" y="260" width="110" height="20" rx="6" fill="#e3ebf2"/><rect x="{x+40}" y="330" width="70" height="30" rx="8" fill="{G}"/>'
    if k<2: o+=arr(x+160,300,x+190)
o+=chart(140,470,480,280,1.0)+chart(660,470,480,280,1.0,[.4,.42,.38,.45,.41,.9,.43,.39,.4,.42,.41,.4],.6,BL)+ptimer(1110,520,30,.15)
panel('service-level-indicators-example',o)
print('ok')
