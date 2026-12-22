import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def lines(x,y,w,n,s,c="#c7d3df"): return ''.join(f'<rect x="{x}" y="{y+k*18*s:.0f}" width="{w*[.9,.7,.8,.6,.75][k%5]:.0f}" height="{8*s:.0f}" rx="{4*s:.0f}" fill="{c}"/>' for k in range(n))
def card(x,y,w,h,s,skin,accent=R,sections=True):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{14*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'
    pw=w*.34
    o+=f'<rect x="{x+12*s:.0f}" y="{y+12*s:.0f}" width="{pw:.0f}" height="{h*.5:.0f}" rx="{8*s:.0f}" fill="{BL}"/>'+person(x+12*s+pw/2,y+12*s+h*.16,min(pw/150,(h*.5-h*.16-4*s)/80),skin)
    o+=f'<rect x="{x+12*s:.0f}" y="{y+h*.56:.0f}" width="{pw*.6:.0f}" height="{16*s:.0f}" fill="{accent}"/>'+lines(x+12*s,y+h*.56+28*s,pw,4,s,"#9aa7b5")
    o+=''.join(f'<rect x="{x+12*s+pw*k/3:.0f}" y="{y+h*.9:.0f}" width="{pw/3-6*s:.0f}" height="{10*s:.0f}" rx="{3*s:.0f}" fill="{G if k<2 else "#e3e9f0"}"/>' for k in range(3))
    if sections:
        cx=x+pw+30*s; cw=(w-pw-50*s)/2
        for c in range(2):
            for r in range(2):
                sx=cx+c*(cw+10*s); sy=y+20*s+r*h*.47
                o+=f'<rect x="{sx:.0f}" y="{sy:.0f}" width="{cw*.45:.0f}" height="{12*s:.0f}" rx="{4*s:.0f}" fill="{B}"/>'+lines(sx,sy+26*s,cw,4,s)
    return o
o=card(440,250,720,400,1.0,SKIN[1],R)
header('user-persona-illustration',safe(o,1.0,800,450))
panel('user-persona-card',card(100,120,1000,560,1.4,SKIN[2],R))
def stg(n,b): stage('user-persona-'+n,b)
stg('research',person(110,120,1.0,SKIN[1])+speech(200,60,.8,"#fff",B)+f'<rect x="250" y="80" width="100" height="130" rx="8" fill="#fff" stroke="{B}" stroke-width="4"/>'+lines(265,100,70,5,1.0))
stg('groups',''.join(f'<circle cx="{c[0]}" cy="{c[1]}" r="60" fill="{c[2]}" opacity=".35"/>' for c in ((130,130,BL),(270,130,LG)))+''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{B}"/>' for x,y in ((110,110),(140,150),(100,150),(260,110),(290,150),(250,150),(280,120))))
stg('define',card(60,40,280,180,.4,SKIN[1],R))
stg('scenario',card(40,60,170,120,.25,SKIN[3],R,False)+arrow(220,120,250,120,G,6)+f'<rect x="260" y="70" width="100" height="100" rx="10" fill="{B}"/><rect x="270" y="80" width="80" height="80" fill="{BL}"/>')
stg('share',card(130,50,160,110,.25,SKIN[2],R,False)+group(200,190,SKIN[1],.9))
stg('update',f'<path d="M260 60 A80 80 0 1 1 140 60" {st(10,G)}/><path d="M246 36 L266 62 L236 72" {st(10,G)}/>'+card(150,100,100,70,.15,SKIN[1],R,False))
print('ok')
