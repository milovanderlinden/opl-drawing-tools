import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def ext(x,y,s): return f'<rect x="{x-50*s:.0f}" y="{y-40*s:.0f}" width="{100*s:.0f}" height="{80*s:.0f}" rx="{4*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}"/>'+person(x,y-16*s,.45*s,SKIN[1])
def proc(x,y,s): return f'<circle cx="{x}" cy="{y}" r="{56*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}"/>'+gear(int(x),int(y),int(28*s),G,8,'#fff')
def store(x,y,s): return f'<path d="M{x-60*s:.0f} {y-30*s:.0f} H{x+60*s:.0f} M{x-60*s:.0f} {y+30*s:.0f} H{x+60*s:.0f}" {st(5*s,B)}/>'+dbase(x,y,.55*s,B)
def boundary(x,y,w,h,s): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{8*s:.0f}" fill="none" stroke="{R}" stroke-width="{5*s:.0f}" stroke-dasharray="{14*s:.0f} {10*s:.0f}"/>'
def curve(x1,y1,x2,y2,bend,s):
    import math
    mx=(x1+x2)/2; my=(y1+y2)/2-bend
    a=math.atan2(y2-my,x2-mx); L=18*s
    return f'<path d="M{x1:.0f} {y1:.0f} Q{mx:.0f} {my:.0f} {x2:.0f} {y2:.0f}" {st(5*s,"#5b6b7b")}/><path d="M{x2-L*math.cos(a-.5):.0f} {y2-L*math.sin(a-.5):.0f} L{x2:.0f} {y2:.0f} L{x2-L*math.cos(a+.5):.0f} {y2-L*math.sin(a+.5):.0f}" {st(5*s,"#5b6b7b")}/>'
def dfd(ox,oy,s,threats=True):
    X=lambda v: ox+v*s; Yy=lambda v: oy+v*s
    o=boundary(X(0),Yy(0),X(200)-X(0),Yy(160)-Yy(0),s)+ext(X(100),Yy(80),s)
    o+=proc(X(360),Yy(250),s)
    o+=boundary(X(520),Yy(10),X(780)-X(520),Yy(150)-Yy(10),s)+store(X(650),Yy(80),s)
    o+=boundary(X(240),Yy(400),X(480)-X(240),Yy(540)-Yy(400),s)+store(X(360),Yy(470),s)
    o+=proc(X(700),Yy(330),s)
    o+=curve(X(155),Yy(80),X(320),Yy(205),-30*s,s)+curve(X(310),Yy(215),X(120),Yy(125),20*s,s)
    o+=curve(X(410),Yy(220),X(585),Yy(80),40*s,s)+curve(X(650),Yy(115),X(680),Yy(275),-20*s,s)
    o+=curve(X(360),Yy(310),X(350),Yy(430),0,s)+curve(X(650),Yy(360),X(425),Yy(470),-30*s,s)
    if threats:
        for tx,ty in ((210,105),(500,90),(300,390)):
            o+=f'<circle cx="{X(tx):.0f}" cy="{Yy(ty):.0f}" r="{24*s:.0f}" fill="{R}"/>'+excl(int(X(tx)),int(Yy(ty)),int(18*s),"#fff") if False else f'<path d="M{X(tx):.0f} {Yy(ty)-26*s:.0f} L{X(tx)+26*s:.0f} {Yy(ty)+20*s:.0f} H{X(tx)-26*s:.0f}Z" fill="{Y}" stroke="{B}" stroke-width="{3*s:.0f}" stroke-linejoin="round"/><path d="M{X(tx):.0f} {Yy(ty)-12*s:.0f} V{Yy(ty)+4*s:.0f}" {st(4*s,B)}/><circle cx="{X(tx):.0f}" cy="{Yy(ty)+12*s:.0f}" r="{2.5*s:.1f}" fill="{B}"/>'
    return o
header('threat-modeling-illustration',safe(dfd(420,200,.95,True),1.0,800,470))
panel('threat-modeling-data-flow',dfd(210,130,.95,False))
def stg(n,b): stage('threat-modeling-'+n,b)
stg('working',dfd(70,30,.33,False))
stg('wrong',dfd(70,30,.33,True))
stg('do',shield(200,130,2.0,G))
stg('review',f'<rect x="130" y="30" width="140" height="190" rx="10" fill="#fff" stroke="{B}" stroke-width="5"/>'+''.join(check(160,70+k*40,.6,G,5)+f'<rect x="185" y="{64+k*40}" width="65" height="10" rx="5" fill="#9aa7b5"/>' for k in range(4))+mag(280,190,26,B))
# legend-like panel of elements without text
pz=''
items=[(200,ext),(470,proc),(740,store)]
for x,f in items: pz+=f'<circle cx="{x}" cy="400" r="120" fill="{BL}" opacity=".3"/>'+f(x,400,1.3)
pz+=f'<circle cx="1000" cy="400" r="120" fill="{BL}" opacity=".3"/>'+boundary(930,340,140,120,1.0)
pz+=curve(400,640,800,640,0,1.4) if False else ''
panel('threat-modeling-elements',pz)
print('ok')
