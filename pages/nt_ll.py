import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; C1="#2f7f7a"; C2="#1f6fd1"; C3="#e3a21a"; C4="#8a6d3b"
def compass(x,y,r,c=C1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="{r*.16:.0f}"/><path d="M{x} {y-r*.7:.0f} L{x+r*.22:.0f} {y} L{x} {y+r*.7:.0f} L{x-r*.22:.0f} {y}Z" fill="{c}"/><path d="M{x} {y-r*.7:.0f} L{x+r*.22:.0f} {y} L{x-r*.22:.0f} {y}Z" fill="#d9342b"/>'
def wrench(x,y,s=1,c=C3): return f'<g transform="translate({x},{y}) rotate(-45) scale({s})"><rect x="-9" y="-10" width="18" height="70" rx="8" fill="{c}"/><path d="M-26 -30 A28 28 0 1 0 26 -30 L12 -20 V-44 H-12 V-20Z" fill="{c}"/></g>'
def weeds(x,y,s=1,c=C4): return ''.join(f'<path d="M{x+dx*s:.0f} {y} Q{x+(dx+cx)*s:.0f} {y-h*s*.6:.0f} {x+(dx+ex)*s:.0f} {y-h*s:.0f}" fill="none" stroke="{c}" stroke-width="{8*s:.0f}" stroke-linecap="round"/>' for dx,cx,ex,h in ((-24,-6,-20,50),(-8,4,10,70),(8,-4,-6,60),(22,10,26,46)))
def tiers(x,y,s=1):
    cs=(D,C2,C1,C3); o=''
    for i,c in enumerate(cs):
        w=(60+i*50)*s; o+=f'<rect x="{x-w/2:.0f}" y="{y+i*34*s:.0f}" width="{w:.0f}" height="{28*s:.0f}" rx="5" fill="{c}"/>'
    return o
def calendar(x,y,s=1,c=C2):
    o=f'<rect x="{x-50*s:.0f}" y="{y-40*s:.0f}" width="{100*s:.0f}" height="{90*s:.0f}" rx="{8*s:.0f}" fill="#fff" stroke="{c}" stroke-width="{6*s:.0f}"/><rect x="{x-50*s:.0f}" y="{y-40*s:.0f}" width="{100*s:.0f}" height="{22*s:.0f}" fill="{c}"/>'
    for i in range(3):
        for j in range(2): o+=f'<rect x="{x-34*s+i*26*s:.0f}" y="{y-8*s+j*24*s:.0f}" width="{16*s:.0f}" height="{14*s:.0f}" rx="3" fill="{c if (i,j)==(1,1) else "#c7d3df"}"/>'
    return o
def heart(x,y,s=1,c="#e5484d"): return f'<path d="M{x} {y+40*s:.0f} C{x-70*s:.0f} {y-8*s:.0f} {x-40*s:.0f} {y-56*s:.0f} {x} {y-24*s:.0f} C{x+40*s:.0f} {y-56*s:.0f} {x+70*s:.0f} {y-8*s:.0f} {x} {y+40*s:.0f}Z" fill="{c}"/>'
# header: rocket launching from a group of leaders, with an upward trail
o=f'<path d="M800 640 Q790 520 800 420" fill="none" stroke="#f6b93b" stroke-width="30" stroke-linecap="round" opacity=".6"/>'
o+=rocket(800,330,2.6,"#ec6624")
o+=f'<circle cx="760" cy="640" r="36" fill="#f6b93b" opacity=".8"/><circle cx="840" cy="650" r="30" fill="#f6b93b" opacity=".8"/><circle cx="800" cy="670" r="40" fill="#f6b93b" opacity=".7"/>'
o+=group(560,660,B,1.6)+group(1040,660,B,1.6)
o+=''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>' for x,y,c in ((560,260,Y),(1040,300,Y),(640,200,BL),(980,210,BL)))
header('leadership-launch-illustration',safe(o,.88,800,540))
# lifting our eyes panel: two stacked bars ideal vs actual with icons
o=''
icons=[compass(150,210,50),gear(150,355,48,C2) if 'gear' in globals() else '',wrench(150,500,1.1),weeds(150,660,1.4)]
o+=''.join(icons)
ideal=(170,160,130,70); actual=(70,110,150,200)
y0=150
for col,(vals,x) in enumerate(((ideal,280),(actual,720))):
    y=y0
    for v,c in zip(vals,(C1,C2,C3,C4)):
        o+=f'<rect x="{x}" y="{y}" width="400" height="{v-6}" rx="8" fill="{c}"/>'; y+=v
o+=ok(480,90,34)+mag(905,78,26,D)
panel('leadership-launch-lifting-our-eyes',o)
# six activity stages
stage('leadership-launch-lift', compass(140,130,60)+arrow(240,190,240,60,G,12)+person(320,120,.9,SKIN[1]))
stage('leadership-launch-decide', tiers(200,70,1.3))
stage('leadership-launch-measure', f'<rect x="90" y="60" width="220" height="150" rx="10" fill="#fff" stroke="#c7d3df" stroke-width="5"/>'+chart(200,140,2.0,C2)+shield(320,180,.5) if 'shield' in globals() else '')
stage('leadership-launch-scarf', ''.join(f'<rect x="{90+i*48}" y="{210-h}" width="36" height="{h}" rx="5" fill="{c}"/>' for i,(h,c) in enumerate(((140,C2),(110,C1),(90,C3),(70,"#e5484d"),(50,P)))))
stage('leadership-launch-behave', heart(140,130,1.3)+group(290,150,B,.8))
stage('leadership-launch-communicate', speech(140,110,1.3,"#fff",G)+calendar(290,130,1.1))
print('ok')
