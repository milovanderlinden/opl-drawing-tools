import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def rows(x,y,w,vals,rh=70,s=1,best=True):
    o=''
    mx=max(vals); bi=vals.index(min(vals))
    for k,v in enumerate(vals):
        yy=y+k*rh
        o+=f'<rect x="{x}" y="{yy}" width="{w*.28:.0f}" height="{rh*.7:.0f}" rx="{8*s:.0f}" fill="{[Y,PK,LG,BL,OR][k%5]}"/>'+''.join(f'<rect x="{x+w*.04:.0f}" y="{yy+rh*(.18+j*.22):.0f}" width="{w*[.18,.13][j]:.0f}" height="{rh*.1:.0f}" rx="3" fill="#fff" opacity=".8"/>' for j in range(2))
        bw=w*.6*v/mx
        o+=f'<rect x="{x+w*.33:.0f}" y="{yy+rh*.12:.0f}" width="{bw:.0f}" height="{rh*.46:.0f}" rx="{6*s:.0f}" fill="{G if (k==bi and best) else "#c7d3df"}"/>'
        if k==bi and best: o+=ok(x+w*.33+bw+30*s,yy+rh*.35,int(20*s))
    return o
# header
o=f'<rect x="440" y="200" width="720" height="420" rx="18" fill="#fff" filter="url(#sh)"/>'+rows(480,230,660,[9,6,5,2,7],78,1.2)
o+=person(560,690,1.1,SKIN[0])+person(700,710,1.0,SKIN[2])+person(840,700,1.05,SKIN[3])+person(980,710,1.0,SKIN[1])+person(1110,690,1.1,SKIN[0])
header('systemic-consensing-illustration',safe(o,0.92,800,500))
# stages
stage('systemic-consensing-question',person(140,90,1.2,SKIN[2])+speech(270,90,1.4,"#fff",B)+qmark(270,92,.7,R))
stage('systemic-consensing-collect',''.join(note(70+(k%3)*95,40+(k//3)*95,80,70,[Y,PK,LG,BL,OR,"#c7d3df"][k],[-3,2,4,-2,3,-4][k],2) for k in range(6)))
def hand(x,y,lv,s,c):  # quick vote gesture 0,1,2
    o=person(x,y,s,c)
    if lv>=1: o+=f'<path d="M{x+24*s:.0f} {y+44*s:.0f} L{x+40*s:.0f} {y-26*s:.0f}" {st(13*s,c)}/>'
    if lv>=2: o+=f'<path d="M{x-24*s:.0f} {y+44*s:.0f} L{x-40*s:.0f} {y-26*s:.0f}" {st(13*s,c)}/>'
    return o
stage('systemic-consensing-assess',hand(100,110,0,.9,SKIN[0])+hand(205,110,1,.9,SKIN[2])+hand(310,110,2,.9,SKIN[3]))
stage('systemic-consensing-sum',rows(70,40,280,[8,5,2],60,.8))
stage('systemic-consensing-iterate',rows(70,40,200,[6,4,2],60,.7,False)+f'<path d="M300 60 A70 70 0 1 1 290 200" {st(8,G)}/><path d="M276 186 L292 202 L272 218" {st(8,G)}/>')
# panel: quick vote gestures
o=''
for k,(lv,c) in enumerate(((0,G),(1,Y),(2,R))):
    x=220+k*380
    o+=f'<rect x="{x-150}" y="150" width="300" height="480" rx="20" fill="#fff" filter="url(#sh)"/><rect x="{x-150}" y="150" width="300" height="22" rx="11" fill="{c}"/>'+hand(x,330,lv,2.0,SKIN[k+1])
    o+=''.join(f'<circle cx="{x-30+j*30}" cy="560" r="12" fill="{c if j<lv else "#dde4ec"}"/>' for j in range(3)) if False else ''.join(f'<rect x="{x-70+j*50}" y="540" width="40" height="40" rx="8" fill="{c if j<lv else "#dde4ec"}"/>' for j in range(3))
panel('systemic-consensing-quick-vote',o)
print('ok')
