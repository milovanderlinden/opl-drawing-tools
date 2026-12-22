import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
def story(x,y,w,h,s=1):
    o=f'<g filter="url(#sh)"><path d="M{x-w/2:.0f} {y-h/2:.0f} H{x+w/2:.0f} V{y+h/2:.0f} H{x+20*s:.0f} L{x-10*s:.0f} {y+h/2+34*s:.0f} L{x-6*s:.0f} {y+h/2:.0f} H{x-w/2:.0f}Z" fill="#fff" stroke="{B}" stroke-width="{6*s:.0f}" stroke-linejoin="round"/></g>'
    n=3; 
    for k in range(n):
        yy=y-h/2+h*(k+1)/(n+1); ww=w*(.78 if k<n-1 else .5)
        o+=f'<path d="M{x-w*.39:.0f} {yy:.0f} q{ww/6:.0f} {-10*s:.0f} {ww/3:.0f} 0 t{ww/3:.0f} 0 t{ww/3:.0f} 0" {st(6*s,"#7a8ba0")}/>'
    return o
def target(x,y,r,c=R,hit=True):
    o=''.join(f'<circle cx="{x}" cy="{y}" r="{r*f:.0f}" fill="{cc}"/>' for f,cc in ((1,c),(.7,"#fff"),(.42,c),(.16,"#fff")))
    if hit: o+=f'<path d="M{x+r*1.1:.0f} {y-r*1.1:.0f} L{x+3} {y-3}" {st(max(4,r*.1),D)}/><path d="M{x+r*1.1:.0f} {y-r*1.1:.0f} l{r*.3:.0f} {-r*.05:.0f} M{x+r*1.1:.0f} {y-r*1.1:.0f} l{r*.05:.0f} {-r*.3:.0f}" {st(max(4,r*.1),Y)}/>'
    return o
def cal(x,y,s=1):
    return f'<g filter="url(#sh)"><rect x="{x-30*s:.0f}" y="{y-26*s:.0f}" width="{60*s:.0f}" height="{56*s:.0f}" rx="{6*s:.0f}" fill="#fff"/></g><rect x="{x-30*s:.0f}" y="{y-26*s:.0f}" width="{60*s:.0f}" height="{16*s:.0f}" rx="{6*s:.0f}" fill="{P}"/>'+''.join(f'<circle cx="{x+(dx-1)*16*s:.0f}" cy="{y+(4+dy*13)*s:.0f}" r="{3.5*s:.1f}" fill="{"#c7d3df" if (dx,dy)!=(2,1) else P}"/>' for dx in range(3) for dy in range(2))
# header: narrative -> 3 commitments -> tasks
o=story(800,250,360,150)
xs=(560,800,1040)
for i,x in enumerate(xs):
    o+=f'<path d="M800 360 Q800 400 {x} 420 V450" {st(6,"#c7d3df")}/>'
    o+=target(x,520,62,(R,G,P)[i])+cal(x+78,575,.8)
    for j in range(2):
        o+=f'<path d="M{x} 600 V640" {st(5,"#c7d3df")}/>'
        o+=note(x-80+j*84,650+ (j%2)*12,74,74,(Y,PK,LG)[(i+j)%3],(-4,5)[j])
header('ncts-illustration',safe(o,.86,800,480))
# panel: the three layers, side by side with what changes
o=story(600,130,520,140,1.2)
for i,x in enumerate((260,600,940)):
    o+=f'<path d="M600 250 Q600 290 {x} 300 V330" {st(7,"#c7d3df")}/>'+target(x,400,70,(R,G,P)[i])+cal(x+92,460,.9)
    for j in range(3):
        xx=x-120+j*84; o+=note(xx,560+(j%2)*14,74,74,(Y,PK,LG)[(i+j)%3],(-5,4,-2)[j])
    o+=f'<path d="M{x+22} 700 A28 28 0 1 1 {x-22} 700" {st(7,B)}/><path d="M{x-36} 690 L{x-22} 702 L{x-8} 688" {st(7,B)}/>'
panel('ncts-layers',o)
# stages
stage('ncts-narrative', story(200,120,240,120,.8))
stage('ncts-commitments', ''.join(target(110+k*90,130,38,(R,G,P)[k]) for k in range(3))+cal(330,170,.7))
stage('ncts-tasks', ''.join(note(70+k*92,95+(k%2)*10,80,80,(Y,PK,LG,Y)[k],(-5,4,-3,5)[k]) for k in range(3)))
print('ok')
