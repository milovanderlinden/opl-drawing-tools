import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; ID=PK
def card_(x,y,w,h): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff"/></g>'
def metrics(x,y,w,h,hi=None):
    o=card_(x,y,w,h); pts=[.55,.5,.6,.45,.5,.2,.55,.5]; n=len(pts)
    P=' '.join(f'{x+w*.1+k*(w*.8/(n-1)):.0f},{y+h*.15+pts[k]*h*.7:.0f}' for k in range(n))
    o+=f'<polyline points="{P}" {st(max(4,w/60),B)}/>'
    if hi: o+=f'<circle cx="{x+w*.1+5*(w*.8/(n-1)):.0f}" cy="{y+h*.15+.2*h*.7:.0f}" r="{w/22:.0f}" fill="{ID}"/>'
    return o
def logs(x,y,w,h,hi=None):
    o=card_(x,y,w,h); n=6
    for k in range(n):
        yy=y+h*.12+k*h*.8/n
        o+=f'<rect x="{x+w*.08:.0f}" y="{yy:.0f}" width="{w*.14:.0f}" height="{h*.06:.0f}" rx="3" fill="#c7d3df"/><rect x="{x+w*.27:.0f}" y="{yy:.0f}" width="{w*(.6-(k%3)*.12):.0f}" height="{h*.06:.0f}" rx="3" fill="{ID if (hi and k==3) else "#9aa7b5"}"/>'
    return o
def traces(x,y,w,h,hi=None):
    o=card_(x,y,w,h); bars=[(0,1,B),(.05,.4,G),(.45,.5,OR),(.5,.3,P if hi else OR),(.82,.12,G)]
    for k,(a,l,c) in enumerate(bars):
        yy=y+h*.12+k*h*.8/len(bars)
        o+=f'<rect x="{x+w*.08+a*w*.84:.0f}" y="{yy:.0f}" width="{l*w*.84:.0f}" height="{h*.1:.0f}" rx="4" fill="{c}"/>'
    return o
def system(cx,cy,s=1):
    nodes=[(cx-120*s,cy-60*s),(cx+120*s,cy-60*s),(cx,cy+60*s),(cx-120*s,cy+90*s),(cx+130*s,cy+100*s)]
    o=''.join(f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" {st(6*s,"#9aa7b5")}/>' for a,b in ((nodes[0],nodes[1]),(nodes[0],nodes[2]),(nodes[1],nodes[2]),(nodes[2],nodes[3]),(nodes[2],nodes[4])))
    o+=''.join(f'<rect x="{x-38*s:.0f}" y="{y-30*s:.0f}" width="{76*s:.0f}" height="{60*s:.0f}" rx="{10*s:.0f}" fill="{D}"/>'+''.join(f'<circle cx="{x-20*s+j*20*s:.0f}" cy="{y:.0f}" r="{5*s:.0f}" fill="{(G,G,Y)[(j+i)%3]}"/>' for j in range(3)) for i,(x,y) in enumerate(nodes))
    return o
o=system(590,440,.85)+f'<circle cx="590" cy="450" r="185" fill="#fff" fill-opacity=".18" stroke="{B}" stroke-width="26"/><path d="M724 584 L810 670" {st(42,B)}/>'
o+=metrics(860,210,300,170,1)+logs(860,410,300,170,1)+traces(860,610,300,170,1)
o+=''.join(f'<path d="M790 {450} C830 450 830 {y} 860 {y}" {st(5,"#c7d3df")}/>' for y in (295,495,695))
header('observability-illustration',safe(o,.96,785,480))
# panel: three signals, linked by one request id
o=metrics(60,140,340,260,1)+logs(430,140,340,260,1)+traces(800,140,340,260,1)
o+=f'<path d="M220 300 C260 520 520 520 600 300" {st(6,ID)} stroke-dasharray="14 10"/><path d="M600 300 C680 520 900 520 960 290" {st(6,ID)} stroke-dasharray="14 10"/>'
o+=person(600,560,1.3,SKIN[1])+f'<circle cx="680" cy="560" r="28" fill="{ID}"/>'+qmark(520,540,1.0,B)
panel('observability-signals',o)
stage('observability-questions', qmark(160,130,1.6,B)+qmark(250,110,1.1,G)+qmark(310,160,.8,OR))
stage('observability-instrument', system(200,120,.6)+gear(320,190,26,OR,8,"#e6eef6"))
stage('observability-collect', metrics(40,70,100,90)+logs(150,70,100,90)+traces(260,70,100,90))
stage('observability-correlate', metrics(40,70,100,90,1)+logs(150,70,100,90,1)+traces(260,70,100,90,1)+f'<path d="M100 190 Q200 240 310 190" {st(5,ID)} stroke-dasharray="8 6"/>')
stage('observability-answer', mag(180,120,60,B)+ok(280,170,34))
print('ok')
