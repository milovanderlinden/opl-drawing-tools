import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def board(x,y,w,h,s=1,notes=True):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{12*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'
    cw=w/3; hh=h*.24
    for i,c in enumerate((G,Y,BL)):
        cx=x+cw*i
        o+=f'<rect x="{cx+8*s:.0f}" y="{y+8*s:.0f}" width="{cw-16*s:.0f}" height="{hh-8*s:.0f}" rx="{8*s:.0f}" fill="{c}" opacity=".35"/>'
        mx=cx+cw/2; my=y+8*s+(hh-8*s)/2
        if i==0: o+=check(mx-18*s,my,1.1*s,G,9*s)
        if i==1: o+=speech(mx,my+6*s,.7*s,"#fff",B)
        if i==2: o+=chart(mx-30*s,my-24*s,60*s,48*s) if False else ''.join(f'<rect x="{mx-30*s+k*22*s:.0f}" y="{my+22*s-(14+k*14)*s:.0f}" width="{14*s:.0f}" height="{(14+k*14)*s:.0f}" fill="{B}"/>' for k in range(3))
        if i: o+=f'<path d="M{cx:.0f} {y+12*s:.0f} V{y+h-12*s:.0f}" stroke="{B}" stroke-width="{3*s:.0f}"/>'
        if notes:
            for r in range(3):
                o+=note(cx+cw*.2,y+hh+20*s+r*(h-hh-40*s)/3,cw*.6,(h-hh-40*s)/3-14*s,(LG,Y,BL)[i],(-2,2,-1)[r],0)
    return o
def leader(x,y,s): return person(x,y,s,P)
o=board(500,220,600,380,1.1)+person(560,650,1.1,P)+group(800,665,SKIN[1],1.4)+group(1040,655,SKIN[3],1.2)
header('team-empowerment-agreement-illustration',safe(o,.95,800,480))
stage('team-empowerment-agreement-context',person(120,120,1.1,P)+speech(210,60,.9,"#fff",B)+group(290,150,SKIN[2],1.0))
fitstage('team-empowerment-agreement-cocreate',board(70,30,260,170,.5,False)+group(140,215,SKIN[1],.8)+group(270,215,SKIN[3],.8)+note(210,110,40,34,Y,-4,0))
stage('team-empowerment-agreement-capture',board(70,40,260,180,.5))
stage('team-empowerment-agreement-review',board(60,50,220,160,.45)+f'<path d="M310 60 A60 60 0 1 1 300 190" {st(7,G)}/><path d="M286 176 L302 192 L282 208" {st(7,G)}/>')
# panel: decision lanes - leader and team, three zones with arrows
pz=''
for i,(c,ic) in enumerate(((G,'ok'),(Y,'talk'),(BL,'chart'))):
    x=120+i*340
    pz+=f'<rect x="{x}" y="120" width="300" height="560" rx="20" fill="{c}" opacity=".3"/>'
pz+=group(270,560,SKIN[1],1.6)+check(220,300,2.2,G,16)
pz+=person(520,560,1.2,P)+group(700,570,SKIN[2],1.0)+speech(530,300,1.1,"#fff",B)+speech(700,360,1.0,"#fff",B)
pz+=''.join(f'<rect x="{850+k*70}" y="{420-k*90}" width="50" height="{100+k*90}" rx="6" fill="{B}"/>' for k in range(3))+f'<path d="M850 340 L1000 210" {st(9,G)}/><path d="M960 205 L1004 206 L996 248" {st(9,G)}/>'
panel('team-empowerment-agreement-zones',pz)
print('ok')
