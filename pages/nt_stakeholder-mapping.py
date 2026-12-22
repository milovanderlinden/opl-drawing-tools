import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
RC=["#f3d9a6","#d8ecc4","#d6e8f5"]
def rings(cx,cy,R0,n=3):
    o=''
    for k in range(n,0,-1):
        o+=f'<circle cx="{cx}" cy="{cy}" r="{R0*k/n:.0f}" fill="{RC[k-1]}" stroke="#fff" stroke-width="6"/>'
    return o
def pol(cx,cy,r,a): return cx+r*math.cos(math.radians(a)), cy+r*math.sin(math.radians(a))
def line(a,b,c=B,w=5): return f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" {st(w,c)}/>'
def token(x,y,s,c,body=''):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{34*s:.0f}" fill="#fff" stroke="{c}" stroke-width="{6*s:.0f}" filter="url(#sh)"/>'+(body or person(x,y-14*s,.5*s,c))
# header
cx,cy,R0=800,500,330
o=rings(cx,cy,R0)
sec=[pol(cx,cy,R0*.5,a) for a in (200,300,40)]
oth=[pol(cx,cy,R0*.84,a) for a in (170,235,285,330,15,80)]
links=[(0,0),(0,1),(1,2),(1,3),(2,4),(2,5)]
for i,j in links: o+=line(sec[i],oth[j])
for p in sec: o+=line((cx,cy),p,B,6)
o+=f'<ellipse cx="{(cx+sec[0][0])/2:.0f}" cy="{(cy+sec[0][1])/2:.0f}" rx="150" ry="70" transform="rotate(20 {(cx+sec[0][0])/2:.0f} {(cy+sec[0][1])/2:.0f})" fill="none" stroke="{R}" stroke-width="8"/>'
for p in oth: o+=token(*p,.9,SKIN[3])
for p in sec: o+=token(*p,1.05,SKIN[1])
o+=token(cx,cy,1.4,SKIN[2])
header('stakeholder-mapping-illustration',safe(o,1.0,800,500))
# stages
def mini(cx,cy,R0,lv):
    o=rings(cx,cy,R0)
    s2=[pol(cx,cy,R0*.5,a) for a in (200,320,60)]
    s3=[pol(cx,cy,R0*.84,a) for a in (180,250,300,20,100)]
    if lv>=3:
        for i,j in ((0,0),(1,1),(1,2),(1,3),(2,4)): o+=line(s2[i],s3[j],B,3)
    if lv>=2:
        for p in s2: o+=line((cx,cy),p,B,4)
    if lv>=4: o+=f'<ellipse cx="{(cx+s2[1][0])/2:.0f}" cy="{(cy+s2[1][1])/2:.0f}" rx="40" ry="20" transform="rotate(-40 {(cx+s2[1][0])/2:.0f} {(cy+s2[1][1])/2:.0f})" fill="none" stroke="{R}" stroke-width="5"/>'
    if lv>=3:
        for p in s3: o+=f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="10" fill="{SKIN[3]}"/>'
    if lv>=2:
        for p in s2: o+=f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="12" fill="{SKIN[1]}"/>'
    if lv>=1: o+=f'<circle cx="{cx}" cy="{cy}" r="16" fill="{SKIN[2]}"/>'
    return o
st0=rings(200,130,110)
st1=mini(200,130,110,1)
st2=mini(200,130,110,2)
st3=mini(200,130,110,3)
st4=mini(200,130,110,4)
st5=f'<rect x="40" y="215" width="320" height="14" fill="#c7d3df"/>'+mini(200,110,85,4)+person(60,140,.7,SKIN[0])+person(340,140,.7,SKIN[3])
for n,b in (('circles',st0),('primary',st1),('secondary',st2),('others',st3),('focus',st4),('display',st5)): stage('stakeholder-mapping-'+n,b)
# panel: insurance example
cx,cy,R0=600,410,370
o=rings(cx,cy,R0)
sec={'svc':pol(cx,cy,R0*.5,200),'chat':pol(cx,cy,R0*.5,140),'agency':pol(cx,cy,R0*.5,85),'social':pol(cx,cy,R0*.5,350)}
oth={'claims':pol(cx,cy,R0*.84,195),'sales':pol(cx,cy,R0*.84,145),'policy':pol(cx,cy,R0*.84,90),'mkt':pol(cx,cy,R0*.84,355)}
for a,b in (('svc','claims'),('chat','sales'),('agency','policy'),('social','mkt')): o+=line(sec[a],oth[b])
for p in sec.values(): o+=line((cx,cy),p,B,6)
m=((cx+sec['svc'][0])/2,(cy+sec['svc'][1])/2)
o+=f'<ellipse cx="{m[0]:.0f}" cy="{m[1]:.0f}" rx="150" ry="70" transform="rotate(20 {m[0]:.0f} {m[1]:.0f})" fill="none" stroke="{R}" stroke-width="8"/>'
ic={'svc':phone(sec['svc'][0],sec['svc'][1],.45,B),'chat':speech(sec['chat'][0]-26,sec['chat'][1]-22,.55,"#fff",B),'agency':building(sec['agency'][0],sec['agency'][1]+20,.45,B),'social':network(sec['social'][0],sec['social'][1],.5,B),
    'claims':doc(oth['claims'][0]-22,oth['claims'][1]-28,.46),'sales':chart(oth['sales'][0],oth['sales'][1],.5,B),'policy':doc(oth['policy'][0]-22,oth['policy'][1]-28,.46),'mkt':bell(oth['mkt'][0],oth['mkt'][1],.6,R)}
for k,p in list(sec.items())+list(oth.items()):
    o+=f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="44" fill="#fff" filter="url(#sh)"/>'+ic[k]
o+=f'<circle cx="{cx}" cy="{cy}" r="56" fill="#fff" filter="url(#sh)"/>'+person(cx,cy-22,.75,SKIN[2])+f'<rect x="{cx+14}" y="{cy+6}" width="30" height="24" rx="4" fill="{OR}"/>'
panel('stakeholder-mapping-example',o)
print('ok')
