import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def table(x,y,w,s): return f'<rect x="{x}" y="{y}" width="{w}" height="{14*s:.0f}" rx="{5*s:.0f}" fill="#b07d4f"/>'
def thought(x,y,s): return f'<circle cx="{x}" cy="{y}" r="{30*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{4*s:.0f}"/><circle cx="{x-30*s:.0f}" cy="{y+36*s:.0f}" r="{8*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{3*s:.0f}"/>'+qmark(x,y,.5*s,B) if False else f'<circle cx="{x}" cy="{y}" r="{30*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{4*s:.0f}"/><circle cx="{x-30*s:.0f}" cy="{y+36*s:.0f}" r="{8*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{3*s:.0f}"/><circle cx="{x-12*s:.0f}" cy="{y}" r="{5*s:.0f}" fill="{B}"/><circle cx="{x}" cy="{y}" r="{5*s:.0f}" fill="{B}"/><circle cx="{x+12*s:.0f}" cy="{y}" r="{5*s:.0f}" fill="{B}"/>'
def session(ox,oy,s):
    o=f'<rect x="{ox}" y="{oy}" width="{340*s:.0f}" height="{300*s:.0f}" rx="{12*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{6*s:.0f}"/>'

    o+=person(ox+90*s,oy+150*s,1.0*s,SKIN[1])+person(ox+250*s,oy+160*s,.9*s,P)+table(ox+30*s,oy+225*s,280*s,s)
    o+=f'<rect x="{ox+120*s:.0f}" y="{oy+170*s:.0f}" width="{90*s:.0f}" height="{55*s:.0f}" rx="{5*s:.0f}" fill="{B}"/><rect x="{ox+128*s:.0f}" y="{oy+178*s:.0f}" width="{74*s:.0f}" height="{39*s:.0f}" fill="{BL}"/>'
    o+=thought(ox+70*s,oy+60*s,s)
    return o
o=session(430,260,1.0)
o+=f'<rect x="830" y="260" width="340" height="300" rx="12" fill="#fff" stroke="{B}" stroke-width="6"/>'
o+=f'<rect x="880" y="290" width="240" height="140" rx="8" fill="{B}"/><rect x="892" y="302" width="216" height="116" fill="{BL}"/>'+person(960,350,.6,SKIN[1])+f'<rect x="1000" y="370" width="60" height="40" rx="3" fill="#fff"/>'
o+=group(1000,480,SKIN[3],1.1)+arrow(780,420,820,420,G,7) if False else o+group(1000,480,SKIN[3],1.1)
o+=f'<path d="M790 300 V520" stroke="#9aa7b5" stroke-width="5" stroke-dasharray="10 8"/>'
header('usability-testing-illustration',safe(o,1.0,800,430))
def col(x,y,w,h,sym,c,n):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#fff" stroke="{B}" stroke-width="5"/>'
    o+=f'<circle cx="{x+w/2}" cy="{y+60}" r="38" fill="{c}"/>'
    if sym=='+': o+=f'<path d="M{x+w/2-20} {y+60} H{x+w/2+20} M{x+w/2} {y+40} V{y+80}" {st(9,"#fff")}/>'
    elif sym=='-': o+=f'<path d="M{x+w/2-20} {y+60} H{x+w/2+20}" {st(9,"#fff")}/>'
    else: o+=qmark(int(x+w/2),int(y+60),.9,"#fff")
    for k in range(n): o+=note(x+30+(k%2)*(w/2-20),y+130+(k//2)*110,w/2-50,90,[Y,PK,LG][k%3],(-3,2,-2,3)[k%4],0)
    return o
pz=col(110,80,300,620,'+',G,6)+col(450,80,300,620,'-',R,5)+col(790,80,300,620,'?',B,3)
panel('usability-testing-board',pz)
def stg(n,b): stage('usability-testing-'+n,b)
stg('plan',f'<rect x="130" y="30" width="140" height="190" rx="10" fill="#fff" stroke="{B}" stroke-width="5"/>'+''.join(check(160,70+k*40,.6,G,5)+f'<rect x="185" y="{64+k*40}" width="65" height="10" rx="5" fill="#9aa7b5"/>' for k in range(4)))
stg('recruit',''.join(person(110+k*90,110,.9,SKIN[k]) for k in range(3))+ok(340,70,24))
stg('test',session(70,15,.7))
fitstage('usability-testing-observe',f'<rect x="80" y="30" width="240" height="140" rx="8" fill="{B}"/><rect x="92" y="42" width="216" height="116" fill="{BL}"/>'+person(170,80,.6,SKIN[1])+group(200,200,SKIN[3],.9))
stg('synthesize',col(40,20,100,220,'+',G,0)+col(150,20,100,220,'-',R,0)+col(260,20,100,220,'?',B,0)+note(60,110,60,50,Y,-3,0)+note(170,120,60,50,PK,3,0)+note(280,110,60,50,LG,-2,0))
print('ok')
