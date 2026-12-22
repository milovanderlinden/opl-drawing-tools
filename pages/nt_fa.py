import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
D="#2b3a4a"; GR="#c7d3df"
def cart(x,y,s=1,c=B): return f'<path d="M{x-50*s:.0f} {y-40*s:.0f} H{x-34*s:.0f} L{x-20*s:.0f} {y+20*s:.0f} H{x+40*s:.0f} L{x+50*s:.0f} {y-24*s:.0f} H{x-30*s:.0f}" {st(8*s,c)}/><circle cx="{x-14*s:.0f}" cy="{y+38*s:.0f}" r="{8*s:.0f}" fill="{c}"/><circle cx="{x+34*s:.0f}" cy="{y+38*s:.0f}" r="{8*s:.0f}" fill="{c}"/>'
def eye(x,y,s=1,c=B): return f'<path d="M{x-50*s:.0f} {y} Q{x} {y-44*s:.0f} {x+50*s:.0f} {y} Q{x} {y+44*s:.0f} {x-50*s:.0f} {y}Z" fill="#fff" stroke="{c}" stroke-width="{7*s:.1f}"/><circle cx="{x}" cy="{y}" r="{14*s:.0f}" fill="{c}"/>'
def ccard(x,y,s=1,c=B): return f'<rect x="{x-48*s:.0f}" y="{y-32*s:.0f}" width="{96*s:.0f}" height="{64*s:.0f}" rx="{8*s:.0f}" fill="{c}"/><rect x="{x-48*s:.0f}" y="{y-16*s:.0f}" width="{96*s:.0f}" height="{12*s:.0f}" fill="{D}"/><rect x="{x-36*s:.0f}" y="{y+10*s:.0f}" width="{30*s:.0f}" height="{8*s:.0f}" rx="3" fill="#fff"/>'
random.seed(2)
# header funnel
o=f'<path d="M470 230 H1130 L880 560 V760 H720 V560Z" fill="{BL}" opacity=".35"/><path d="M470 230 H1130 L880 560 V760 H720 V560Z" fill="none" stroke="{B}" stroke-width="10" stroke-linejoin="round"/>'
for k in range(26):
    y=260+k*19; half=330-(y-230)*250/330 if y<560 else 80
    x=800+(random.random()*2-1)*(half-30)
    if y<760: o+=f'<circle cx="{x:.0f}" cy="{y}" r="14" fill="{G if y>560 else B}"/>'
for (x,y) in ((450,330),(1160,400),(430,480),(1180,280),(1120,520)): o+=f'<circle cx="{x}" cy="{y}" r="14" fill="{GR}"/>'
o+=ok(940,760,40)
header('funnel-analysis-illustration',o)
# steps bars panel
steps=[(1.0,'eye'),(.5,'gear'),(.3,'cart'),(.1,'card'),(.08,'ok')]
o=''
for k,(f,ic) in enumerate(steps):
    x=110+k*240; h=560*f+20
    o+=f'<g filter="url(#sh)"><circle cx="{x+60}" cy="130" r="62" fill="#fff"/></g>'
    if ic=='eye': o+=eye(x+60,130,.9)
    if ic=='gear': o+=gear(x+60,130,40,B)
    if ic=='cart': o+=cart(x+60,128,.9)
    if ic=='card': o+=ccard(x+60,130,.9)
    if ic=='ok': o+=ok(x+60,130,40)
    o+=f'<rect x="{x}" y="{760-h:.0f}" width="120" height="{h:.0f}" rx="10" fill="{G if k==4 else B}"/>'
    if k<4:
        nf=steps[k+1][0]; nh=560*nf+20
        o+=f'<rect x="{x+240}" y="{760-h:.0f}" width="120" height="{h-nh:.0f}" rx="10" fill="{P}" opacity=".18"/>'
panel('funnel-analysis-steps',o)
# before / after
def funnel(x0,vals,hl=None):
    o=''
    for k,v in enumerate(vals):
        w=360*v; o+=f'<rect x="{x0+200-w/2:.0f}" y="{200+k*110}" width="{w:.0f}" height="80" rx="10" fill="{G if k==hl else B}"/>'
    return o
o=card(60,120,500,600)+card(640,120,500,600)+funnel(110,[1,.5,.3,.1,.08])+funnel(690,[1,.5,.45,.18,.15],2)+arrow(565,420,635,420,R,9)
panel('funnel-analysis-compare',o)
# stages
stage('funnel-analysis-goal', flag(200,130,.9,G))
stage('funnel-analysis-collect', dbase(150,130,1.1,B)+spark(220,90,120,80,[.2,.5,.4,.8],R))
stage('funnel-analysis-dropoff', ''.join(f'<rect x="{90+k*60}" y="{200-hh}" width="44" height="{hh}" rx="5" fill="{B}"/>' for k,hh in enumerate((150,90,60,25,20))))
stage('funnel-analysis-experiment', f'<rect x="100" y="60" width="90" height="140" rx="12" fill="{B}"/><rect x="210" y="60" width="90" height="140" rx="12" fill="{R}"/>'+check(255,130,1.4,"#fff",10))
stage('funnel-analysis-decide', group(140,100,SKIN[1],1.0)+ok(280,120,40))
print('ok')
