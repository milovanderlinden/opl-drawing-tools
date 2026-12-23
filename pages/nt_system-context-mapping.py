import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
def sysbox(x,y,s,c=BL): return f'<rect x="{x-50*s:.0f}" y="{y-34*s:.0f}" width="{100*s:.0f}" height="{68*s:.0f}" rx="{10*s:.0f}" fill="#fff" stroke="{c}" stroke-width="{6*s:.0f}" filter="url(#sh)"/><rect x="{x-34*s:.0f}" y="{y-14*s:.0f}" width="{68*s:.0f}" height="{8*s:.0f}" rx="4" fill="#c7d3df"/><rect x="{x-34*s:.0f}" y="{y+4*s:.0f}" width="{48*s:.0f}" height="{8*s:.0f}" rx="4" fill="#c7d3df"/>'
def ctx(cx,cy,R0,s,n_people=2,n_sys=5,flows=False,start=0):
    o=''
    items=[]
    n=n_people+n_sys; ang=[-150+k*360/n for k in range(n)]
    for k,a in enumerate(ang):
        x=cx+R0*math.cos(math.radians(a)); y=cy+R0*math.sin(math.radians(a))
        items.append((x,y,k<n_people))
        x2=cx+R0*.42*math.cos(math.radians(a)); y2=cy+R0*.42*math.sin(math.radians(a))
        x3=cx+R0*.8*math.cos(math.radians(a)); y3=cy+R0*.8*math.sin(math.radians(a))
        o+=f'<path d="M{x2:.0f} {y2:.0f} L{x3:.0f} {y3:.0f}" {st(6*s,B)}/>'
        if flows and k%2==0:
            mx=(x2+x3)/2; my=(y2+y3)/2
            o+=f'<circle cx="{mx:.0f}" cy="{my:.0f}" r="{11*s:.0f}" fill="{Y}" stroke="{B}" stroke-width="{3*s:.0f}"/>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="{R0*.4:.0f}" fill="{B}" filter="url(#sh)"/><circle cx="{cx}" cy="{cy}" r="{R0*.4-14*s:.0f}" fill="none" stroke="#fff" stroke-width="{4*s:.0f}" stroke-dasharray="10 8"/>'
    for x,y,p in items:
        o+=(person(x,y-22*s,.8*s,SKIN[2]) if p else sysbox(x,y,.9*s))
    return o
o=ctx(800,500,330,1.25,2,5,True)
header('system-context-mapping-illustration',safe(o,0.85,800,480))
stage('system-context-mapping-system',f'<circle cx="200" cy="130" r="70" fill="{B}"/><circle cx="200" cy="130" r="56" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="10 8"/>')
stage('system-context-mapping-surroundings',f'<circle cx="200" cy="130" r="44" fill="{B}"/>'+person(80,70,.6,SKIN[2])+person(80,180,.6,SKIN[1])+sysbox(320,70,.7)+sysbox(320,190,.7)+sysbox(200,30,.6) if False else f'<circle cx="200" cy="130" r="44" fill="{B}"/>'+person(80,60,.6,SKIN[2])+person(80,170,.6,SKIN[1])+sysbox(320,70,.7)+sysbox(320,190,.7))
fitstage('system-context-mapping-connect',ctx(200,130,120,.45,2,4))
fitstage('system-context-mapping-flows',ctx(200,130,120,.45,2,4,True))
stage('system-context-mapping-compare',f'<g transform="rotate(-8 130 130)"><rect x="50" y="50" width="150" height="160" rx="8" fill="#fff" filter="url(#sh)"/></g><g transform="rotate(6 270 130)"><rect x="200" y="50" width="150" height="160" rx="8" fill="#fff" filter="url(#sh)"/></g><g transform="translate(-75,0)">'+''+'</g>'+f'<circle cx="125" cy="130" r="26" fill="{B}"/><circle cx="275" cy="130" r="26" fill="{B}"/>'+''.join(f'<path d="M{cx+30*math.cos(math.radians(a)):.0f} {130+30*math.sin(math.radians(a)):.0f} L{cx+56*math.cos(math.radians(a)):.0f} {130+56*math.sin(math.radians(a)):.0f}" {st(4,B)}/>' for cx,angs in ((125,(-120,0,120,200)),(275,(-90,30,150,250,330))) for a in angs)+f'<path d="M170 30 Q200 10 230 30" {st(5,R)}/><path d="M220 20 L232 32 L216 36" {st(5,R)}/>')
stage('system-context-mapping-table',f'<rect x="80" y="40" width="240" height="180" rx="10" fill="#fff" filter="url(#sh)"/><rect x="80" y="40" width="240" height="34" rx="10" fill="{B}"/><rect x="80" y="60" width="240" height="14" fill="{B}"/>'+''.join(f'<path d="M80 {74+k*36} H320" stroke="#c7d3df" stroke-width="3"/>' for k in range(1,4))+'<path d="M140 74 V220 M230 74 V220" stroke="#c7d3df" stroke-width="3"/>'+''.join(f'<rect x="{x}" y="{88+k*36}" width="{w}" height="10" rx="5" fill="#9aa7b5"/>' for k in range(4) for x,w in ((96,28),(152,60),(242,60))))
print('ok')
