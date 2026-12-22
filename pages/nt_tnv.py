import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
def gauge(x,y,r,frac,s=1):
    o=''
    segs=[(0,.2,'#8a5a1a'),(.2,.4,'#f5c98a'),(.4,.6,'#e8ecf0'),(.6,.8,'#a7b4dd'),(.8,1,'#1c2448')]
    for a0,a1,c in segs:
        t0=math.pi*(1-a0); t1=math.pi*(1-a1)
        o+=f'<path d="M{x+r*math.cos(t0):.0f} {y-r*math.sin(t0):.0f} A{r} {r} 0 0 1 {x+r*math.cos(t1):.0f} {y-r*math.sin(t1):.0f}" stroke="{c}" stroke-width="{40*s:.0f}" fill="none"/>'
    t=math.pi*(1-frac)
    o+=f'<path d="M{x} {y} L{x+(r-10*s)*math.cos(t):.0f} {y-(r-10*s)*math.sin(t):.0f}" {st(10*s,B)}/><circle cx="{x}" cy="{y}" r="{18*s:.0f}" fill="{B}"/>'
    return o
def bars(x,y,vals,cols,w,s=1,hmax=200):
    return ''.join(f'<rect x="{x+k*(w+16*s):.0f}" y="{y-v*hmax:.0f}" width="{w:.0f}" height="{v*hmax:.0f}" rx="{6*s:.0f}" fill="{c}"/>' for k,(v,c) in enumerate(zip(vals,cols)))
IPO=['#7f93d6','#4f64b8','#1c2448']
H=gauge(800,560,300,.6,1.0)
H+=bars(640,780,[.7,.7,.66],IPO,90,1.0,170) if False else ''
H+=f'<rect x="520" y="620" width="560" height="26" rx="13" fill="#e8ecf0"/><rect x="520" y="620" width="{560*.68:.0f}" height="26" rx="13" fill="{G}"/><rect x="{520+560*.60:.0f}" y="620" width="{560*.08:.0f}" height="26" fill="{R}"/>'
header('team-net-value-illustration',H)
# formula panel: three bars -> value bar -> friction tax -> TNV bar
P_=bars(120,600,[.7,.7,.65],IPO,90,1.0,400)
P_+=arrow(460,420,540,420,B,8)
P_+=f'<rect x="580" y="{600-.68*400:.0f}" width="120" height="{.68*400:.0f}" rx="8" fill="{G}"/>'
P_+=f'<rect x="580" y="{600-.68*400:.0f}" width="120" height="{.08*400:.0f}" rx="8" fill="{R}"/>'
P_+=f'<path d="M730 {600-.64*400:.0f} q40 0 60 30" {st(6,R)}/>'
P_+=arrow(760,420,840,420,B,8)
P_+=f'<rect x="880" y="{600-.6*400:.0f}" width="140" height="{.6*400:.0f}" rx="8" fill="#1c2448"/>'
P_+=f'<path d="M100 610 H1080" {st(5,"#9aa7b5")}/>'
panel('team-net-value-calculation',P_)
# consensus matrix panel: x = average score, y = agreement
def cmatrix(x,y,w,h,s=1,dots=True):
    o=''
    for qx,qy,c in ((0,0,'#fde2d8'),(1,0,'#dff0d0'),(0,1,'#eef0f3'),(1,1,'#fdf0c8')):
        o+=f'<rect x="{x+qx*w/2:.0f}" y="{y+qy*h/2:.0f}" width="{w/2:.0f}" height="{h/2:.0f}" fill="{c}"/>'
    o+=f'<path d="M{x} {y-10*s:.0f} V{y+h} H{x+w+10*s:.0f}" {st(6*s,B)}/>'
    if dots:
        import random; random.seed(5)
        for k in range(18):
            px=x+(.1+.8*random.random())*w; py=y+(.1+.8*random.random())*h
            o+=f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{12*s:.0f}" fill="{IPO[k%3] if k!=17 else R}" stroke="#fff" stroke-width="{3*s:.0f}"/>'
    return o
P2=cmatrix(200,80,800,620,1.0)+ok(860,180,34)+excl(860,560,1.0,R) if 'excl' in globals() else cmatrix(200,80,800,620,1.0)
panel('team-net-value-consensus-matrix',P2)
stage('team-net-value-survey',f'<rect x="130" y="30" width="140" height="190" rx="10" fill="#fff" stroke="{B}" stroke-width="6"/>'+''.join(f'<circle cx="{160+j*22}" cy="{70+r*40}" r="7" fill="{IPO[0] if j==(r*2)%5 else "#d5dde6"}"/>' for r in range(4) for j in range(5)))
stage('team-net-value-score',gauge(200,190,130,.6,.5))
stage('team-net-value-consensus',cmatrix(110,40,180,170,.3))
stage('team-net-value-one-thing',''.join(f'<circle cx="200" cy="130" r="{r}" fill="{c}"/>' for r,c in ((95,'#1c2448'),(70,'#fff'),(45,'#1c2448'),(20,R))))
print('ok')
