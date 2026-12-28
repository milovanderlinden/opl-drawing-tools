import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
PC=["#c3a6e8","#8fc6f0","#b8e08a","#f29a9a","#ffe27a","#ffc48a"]
def wedge(x,y,r,a0,a1,c,op=.9):
    a0,a1=math.radians(a0-90),math.radians(a1-90)
    return f'<path d="M{x} {y} L{x+r*math.cos(a0):.1f} {y+r*math.sin(a0):.1f} A{r} {r} 0 0 1 {x+r*math.cos(a1):.1f} {y+r*math.sin(a1):.1f}Z" fill="{c}" opacity="{op}"/>'
def rose(x,y,R,levels,s=1,grid=True):
    o=''
    if grid:
        o+=''.join(f'<circle cx="{x}" cy="{y}" r="{R*k/4:.0f}" fill="none" stroke="#c7d3df" stroke-width="{2*s:.1f}"/>' for k in (1,2,3,4))
        o+=''.join(f'<path d="M{x} {y} L{x+R*math.cos(math.radians(k*60-90)):.0f} {y+R*math.sin(math.radians(k*60-90)):.0f}" stroke="#c7d3df" stroke-width="{2*s:.1f}"/>' for k in range(6))
    for k,l in enumerate(levels):
        if l: o+=wedge(x,y,R*l/4,k*60,(k+1)*60,PC[k])
    return o
def goal(x,y,R,l,c,s=1):
    o=''.join(f'<path d="M{x} {y} L{x} {y-R*k/4:.0f} A{R*k/4:.0f} {R*k/4:.0f} 0 0 1 {x+R*k/4*math.sin(math.radians(60)):.0f} {y-R*k/4*math.cos(math.radians(60)):.0f}Z" fill="none" stroke="#c7d3df" stroke-width="{2*s:.1f}"/>' for k in (4,3,2,1))
    return wedge(x,y,R+6*s,-4,64,'#fff',1)+o+wedge(x,y,R*l/4,0,60,c)
LV=[2,1,3,4,2,1]
o=f'<circle cx="720" cy="500" r="300" fill="#fff"/>'+rose(720,500,280,LV,1.4)
o+=goal(1030,440,190,3,"#9b6fc0",1.2)+goal(1030,720,190,2,"#6b7cf0",1.2)
header('rose-chart-illustration',safe(o,1.0,800,490))
o=rose(420,420,320,LV,1.6)+goal(880,330,220,3,"#9b6fc0",1.4)+goal(880,700,220,2,"#6b7cf0",1.4)
o+=person(1080,560,1.0,SKIN[2])+f'<path d="M1040 430 Q1010 380 990 330" {st(5,B)} stroke-dasharray="10 8"/>'
panel('rose-chart-example',o)
stage('rose-chart-categories',rose(200,130,110,[0]*6,.6)+''.join(f'<circle cx="{200+125*math.cos(math.radians(k*60-60)):.0f}" cy="{130+125*math.sin(math.radians(k*60-60)):.0f}" r="10" fill="{PC[k]}"/>' for k in range(6)))
stage('rose-chart-assess',rose(200,130,110,LV,.6)+marker(330,180,.8))
stage('rose-chart-goals',rose(130,140,95,LV,.5)+goal(270,120,100,3,"#9b6fc0",.6)+goal(270,230,100,1,"#6b7cf0",.6))
stage('rose-chart-share',rose(200,100,80,LV,.5)+person(80,150,.8,SKIN[2])+person(320,150,.8,R)+f'<path d="M110 220 Q200 260 290 220" {st(5,B)} stroke-dasharray="8 6"/>')
stage('rose-chart-grow',rose(120,130,90,[1,1,2,3,1,1],.5)+f'<path d="M190 130 H230" {st(7,G)}/><path d="M218 116 L234 130 L218 144" {st(7,G)}/>'+rose(300,130,90,[3,2,3,4,3,2],.5))
print('ok')

# The rose chart template: a wheel of six categories with four rings, two single wedges, and the legend of the four
# levels (allowed_text), in vector (2026-12-28).
LN="#c7d3df"; IT_='font-family="DejaVu Sans" font-style="italic"'
def wedge(ax,ay,r,fill=None,rings=()):
    a0,a1=math.radians(-90),math.radians(-150)
    p=lambda rr,a:(ax+rr*math.cos(a),ay+rr*math.sin(a))
    o=f'<path d="M{ax} {ay} L{p(r,a0)[0]:.1f} {p(r,a0)[1]:.1f} A{r} {r} 0 0 0 {p(r,a1)[0]:.1f} {p(r,a1)[1]:.1f}Z" fill="{fill or "none"}" stroke="{fill or LN}" stroke-width="2"/>'
    return o+''.join(f'<path d="M{p(rr,a0)[0]:.1f} {p(rr,a0)[1]:.1f} A{rr} {rr} 0 0 0 {p(rr,a1)[0]:.1f} {p(rr,a1)[1]:.1f}" fill="none" stroke="{LN}" stroke-width="2"/>' for rr in rings)
o=allowed_text(26,50,"EXERCISE:",22,B,True,"start")+allowed_text(26+text_width("EXERCISE: ",22,True),50,"Rose Chart for Aligning Knowledge Gaps to Learning Goals",22,B,False,"start",IT_)
x=930
for k,l in enumerate(("Limited Experience","Competent","Confidently Proficient","Can Mentor")):
    s=10+k*7; o+=wedge(x+s*.9,46,s,"#8fc6f0")+allowed_text(x+s+8,48,l,14,"#5b7290",False,"start",IT_); x+=s+30+text_width(l,14)
o+=f'<path d="M20 82 H1580" stroke="{LN}" stroke-width="2" stroke-dasharray="3 5"/>'
cx,cy=540,524
o+=''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LN}" stroke-width="2.5"/>' for r in (92,180,266,344))
o+=''.join(f'<path d="M{cx} {cy} L{cx+344*math.cos(math.radians(a)):.1f} {cy+344*math.sin(math.radians(a)):.1f}" stroke="{LN}" stroke-width="2.5"/>' for a in (30,90,150,210,270,330))
for a in (0,60,120,180,240,300):
    lx,ly=cx+372*math.cos(math.radians(a)),cy+372*math.sin(math.radians(a))
    rot=a+90 if a in (240,300,0) else (a-90 if a in (60,120,180) else 0)
    o+=f'<g transform="rotate({rot} {lx:.1f} {ly:.1f})">'+allowed_text(lx,ly+7,"Category",22,"#5b7290")+'</g>'
for ay in (430,790):
    o+=wedge(1542,ay,240,None,(60,120,180))+allowed_text(1486,ay+40,"Category",22,"#5b7290")
panel('rose-chart-template',o,1600,955)
