import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
RED="#d9483b"; DK="#13314f"; GLOW="#7fe0c4"
def radar(x,y,r,s=1,blips=(),sweep=True):
    o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{DK}"/>'
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="{r*f:.0f}" fill="none" stroke="{GLOW}" stroke-opacity=".35" stroke-width="{3*s:.0f}"/>' for f in (.33,.66,.98))
    o+=f'<path d="M{x-r} {y} H{x+r} M{x} {y-r} V{y+r}" stroke="{GLOW}" stroke-opacity=".25" stroke-width="{2*s:.0f}"/>'
    if sweep:
        a1,a2=math.radians(-90),math.radians(-30)
        o+=f'<path d="M{x} {y} L{x+r*math.cos(a1):.0f} {y+r*math.sin(a1):.0f} A{r} {r} 0 0 1 {x+r*math.cos(a2):.0f} {y+r*math.sin(a2):.0f}Z" fill="{GLOW}" opacity=".35"/>'
        o+=f'<path d="M{x} {y} L{x+r*math.cos(a2):.0f} {y+r*math.sin(a2):.0f}" stroke="{GLOW}" stroke-width="{4*s:.0f}"/>'
    for (bx,by,c,br) in blips: o+=f'<circle cx="{x+bx*r:.0f}" cy="{y+by*r:.0f}" r="{br*s:.0f}" fill="{c}"/><circle cx="{x+bx*r:.0f}" cy="{y+by*r:.0f}" r="{br*1.8*s:.0f}" fill="none" stroke="{c}" stroke-width="{2*s:.0f}" opacity=".6"/>'
    return o
BL_=[(.35,-.5,RED,14),(-.5,.2,Y,11),(.2,.45,Y,9),(-.25,-.3,OR,12),(.6,.2,G,8)]
o=radar(800,490,300,1.3,BL_)+group(1110,730,SKIN[2],1.0)+group(490,730,SKIN[0],1.0)
header('risk-radar-illustration',safe(o,1.0,800,490))
# burn-down stacked area chart
def burndown(x,y,w,h,s=1,new=True):
    n=8; xs=[x+w*k/(n-1) for k in range(n)]
    layers=[[.30,.29,.26,.22,.2,.15,.1,.06],[.25,.22,.2,.16,.12,.08,.05,.02],[.2,.18,.14,.12,.08,.06,.04,.02]]
    if new: layers.append([0,0,0,.12,.1,.06,.03,0])
    cols=[RED,OR,Y,"#c3a6e8"]
    base=[0]*n; o=''
    for L,c in zip(layers,cols):
        top=[b+v for b,v in zip(base,L)]
        pts=' '.join(f'{xx:.0f},{y+h-t*h/0.8:.0f}' for xx,t in zip(xs,top))+' '+' '.join(f'{xx:.0f},{y+h-b*h/0.8:.0f}' for xx,b in reversed(list(zip(xs,base))))
        o+=f'<polygon points="{pts}" fill="{c}" opacity=".85"/>'
        base=top
    o+=f'<path d="M{x} {y-10*s:.0f} V{y+h} H{x+w+20*s:.0f}" {st(6*s,B)}/>'
    o+=''.join(f'<path d="M{xx:.0f} {y+h} v{12*s:.0f}" {st(4*s,B)}/>' for xx in xs)
    return o
panel('risk-radar-burn-down',burndown(140,120,920,560,1.4)+f'<path d="M560 230 L590 200" {st(0)}/>'+excl(600,190,30,P))
# stages
stage('risk-radar-watch',radar(200,130,105,.5,BL_[:3]))
stage('risk-radar-new',radar(150,130,100,.5,[(.3,-.3,RED,14)],False)+f'<path d="M300 200 V70" {st(8,RED)}/><path d="M280 92 L300 66 L320 92" {st(8,RED)}/>')
stage('risk-radar-burn',burndown(80,40,260,170,.5,False))
stage('risk-radar-review',note(70,70,90,80,Y,-3)+note(170,90,90,80,OR,3)+mag(300,110,44,B))
stage('risk-radar-update',f'<rect x="70" y="30" width="180" height="200" rx="10" fill="#fff"/>'+''.join(f'<rect x="90" y="{50+k*36}" width="140" height="26" rx="5" fill="{c}"/>' for k,c in enumerate((RED,OR,Y,LG,"#c7d3df")))+f'<path d="M290 190 Q330 120 280 60" {st(6,G)}/><path d="M276 82 L278 58 L300 66" {st(6,G)}/>')
print('ok')
