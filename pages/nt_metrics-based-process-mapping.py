import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; LANE=("#9bd37a","#9ec5ff","#c9b6ff")
def sn(x,y,c,s=1,r=0): return f'<rect x="{x-30*s:.0f}" y="{y-24*s:.0f}" width="{60*s:.0f}" height="{48*s:.0f}" rx="{4*s:.0f}" fill="{c}" stroke="#00000022" stroke-width="2" transform="rotate({r} {x} {y})"/>'
def metrics(x,y,s=1): # small metric strip under a step: four coloured dots
    return ''.join(f'<rect x="{x-28*s+k*15*s:.0f}" y="{y:.0f}" width="{11*s:.0f}" height="{11*s:.0f}" rx="{2*s:.0f}" fill="{c}"/>' for k,c in enumerate((B,OR,P,G)))
def lanes(x0,y0,w,n,lh,steps,s=1,bad=None):
    o=''
    for i in range(n):
        y=y0+i*lh
        o+=f'<path d="M{x0} {y+lh} H{x0+w}" {st(4,"#c7d3df")}/><rect x="{x0}" y="{y+lh*.25:.0f}" width="{70*s:.0f}" height="{lh*.5:.0f}" rx="6" fill="{LANE[i%3]}"/>'
    pts=[]
    for k,(lane,col) in enumerate(steps):
        x=x0+110*s+k*95*s; y=y0+lane*lh+lh*.45
        pts.append((x,y))
        o+=sn(x,y,Y,s)+metrics(x,y+30*s,s)
        if bad==k: o+=excl(x+28*s,y-26*s,16*s,P)
    o=''.join(f'<path d="M{a[0]+30*s:.0f} {a[1]:.0f} L{b[0]-30*s:.0f} {b[1]:.0f}" {st(4*s,D)}/>' for a,b in zip(pts,pts[1:]))+o
    return o
# header: swimlanes with sticky-note steps, each with a strip of metrics; one bottleneck flagged
o=f'<g filter="url(#sh)"><rect x="430" y="300" width="740" height="400" rx="18" fill="#fff"/></g>'
o+=lanes(450,310,700,3,125,[(0,0),(1,0),(1,0),(2,0),(1,0),(0,0)],1.05,bad=3)
header('metrics-based-process-mapping-illustration',safe(o,1.0,800,500))
# panel: one step and its four metrics
o=sn(600,230,Y,4.2)+f'<path d="M520 200 H680 M520 240 H660 M520 280 H640" {st(8,"#00000030")}/>'
items=[(group(0,0,B,1.0),B),('',OR),('',P),('',G)]
xs=(195,465,735,1005)
for k,x in enumerate(xs):
    c=(B,OR,P,G)[k]
    o+=f'<path d="M600 340 L{x} 470" {st(5,"#c7d3df")}/><g filter="url(#sh)"><rect x="{x-115}" y="470" width="230" height="230" rx="22" fill="#fff"/></g><rect x="{x-115}" y="470" width="230" height="22" rx="10" fill="{c}"/>'
o+=group(195,610,B,1.3)
o+=ptimer(465,600,62,.3,OR)
o+=f'<path d="M705 535 H765 L705 665 H765 Z" fill="none" stroke="{P}" stroke-width="8" stroke-linejoin="round"/><path d="M735 600 L715 655 H755Z" fill="{P}"/>'
o+=f'<circle cx="1005" cy="600" r="62" fill="none" stroke="#dfe6ee" stroke-width="18"/><path d="M1005 538 A62 62 0 1 1 948 625" fill="none" stroke="{G}" stroke-width="18"/>'+check(1005,600,1.3,G,9)
panel('metrics-based-process-mapping-metrics',o)
# panel: current state and future state
o=f'<g filter="url(#sh)"><rect x="60" y="70" width="1080" height="310" rx="18" fill="#fff"/></g>'
o+=lanes(80,80,1040,3,95,[(0,0),(1,0),(2,0),(1,0),(2,0),(1,0),(0,0),(1,0),(2,0)],1.0,bad=4)
o+=f'<path d="M600 400 V450" {st(10,G)}/><path d="M572 440 L600 475 L628 440Z" fill="{G}"/>'
o+=f'<g filter="url(#sh)"><rect x="60" y="490" width="1080" height="310" rx="18" fill="#fff"/></g>'.replace('height="310"','height="300"')
o+=lanes(80,500,1040,3,95,[(0,0),(1,0),(1,0),(2,0),(0,0)],1.0)+ok(700,640,34)
panel('metrics-based-process-mapping-current-future',o,h=820)
# stages
stage('metrics-based-process-mapping-scope', flag(110,140,.9,G)+f'<path d="M130 140 H280" {st(8,D)} stroke-dasharray="14 10"/>'+flag(300,140,.9,P))
stage('metrics-based-process-mapping-materials', sn(110,100,Y,1.3,-6)+sn(180,110,PK,1.3,4)+sn(140,170,"#9ec5ff",1.3,-3)+marker(290,120,1.3))
stage('metrics-based-process-mapping-steps', lanes(40,25,320,2,105,[(0,0),(1,0),(1,0)],1.0))
stage('metrics-based-process-mapping-measure', sn(110,130,Y,2.0)+metrics(110,180,2.0)+ptimer(290,120,54,.3,OR))
stage('metrics-based-process-mapping-improve', lanes(30,25,300,2,105,[(0,0),(1,0),(1,0)],1.0,bad=1)+mag(320,170,40,B))
stage('metrics-based-process-mapping-future', lanes(30,25,260,2,105,[(0,0),(1,0)],1.0)+ok(320,130,34))
print('ok')
