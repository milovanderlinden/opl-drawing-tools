import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math,random
def star5(x,y,r,c=Y):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.1f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.1f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
def heart(x,y,s=1,c=R): return f'<path d="M{x} {y+30*s:.0f} C{x-60*s:.0f} {y-10*s:.0f} {x-40*s:.0f} {y-50*s:.0f} {x} {y-24*s:.0f} C{x+40*s:.0f} {y-50*s:.0f} {x+60*s:.0f} {y-10*s:.0f} {x} {y+30*s:.0f}Z" fill="{c}"/>'
def quote(x,y,w,c,rot,kind):
    o=note(x,y,w,w*.8,c,rot,0)
    cx=x+w/2; cy=y+w*.4
    if kind==0: o+=heart(cx,cy+2,w/160,R)
    elif kind==1: o+=star5(cx,cy,w*.22,"#fff")
    elif kind==2: o+=thumb(cx,cy,True,w/170,B)
    else: o+=''.join(f'<rect x="{x+w*.15:.0f}" y="{y+w*(.18+j*.16):.0f}" width="{w*[.7,.55,.6][j]:.0f}" height="{w*.06:.0f}" rx="2" fill="#7a8794"/>' for j in range(3))
    return o
def wall(x,y,w,h,s=1,n=12,seed=2,title=True):
    random.seed(seed)
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{10*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'
    if title:
        tw=w*.07
        for k in range(10):
            if k==6: continue
            o+=f'<rect x="{x+w*.14+k*(tw+4*s):.0f}" y="{y+h*.06:.0f}" width="{tw:.0f}" height="{tw*1.2:.0f}" fill="{OR}"/>'
        o+=f'<rect x="{x+w*.02:.0f}" y="{y+h*.05:.0f}" width="{w*.08:.0f}" height="{w*.08:.0f}" fill="{Y}"/>'+star5(x+w*.06,y+h*.05+w*.04,w*.03,B)
        o+=f'<rect x="{x+w*.9:.0f}" y="{y+h*.05:.0f}" width="{w*.08:.0f}" height="{w*.08:.0f}" fill="{Y}"/>'+star5(x+w*.94,y+h*.05+w*.04,w*.03,B)
    cols=[PK,Y,LG,OR,Y,PK]
    qw=w*.1
    for k in range(n):
        qx=x+w*.05+(k%6)*w*.155+random.uniform(-6,6)*s; qy=y+h*(.36 if title else .12)+(k//6)*qw*1.05+random.uniform(-6,6)*s
        o+=quote(qx,qy,qw,cols[(k*5)%6],random.choice([-5,-3,3,5]),k%4)
    return o
o=wall(440,200,720,430,1.0,18,2)+group(640,700,SKIN[1],1.1)+group(960,700,SKIN[3],1.1)
header('tribute-wall-illustration',safe(o,1.0,800,460))
def stg(n,b): stage('tribute-wall-'+n,b)
stg('setup',wall(40,30,320,200,.45,0,2,True))
stg('collect',f'<rect x="60" y="60" width="140" height="100" rx="8" fill="#fff" stroke="{B}" stroke-width="5"/><path d="M60 70 L130 120 L200 70" {st(5,B)}/>'+arrow(215,110,265,110,G,6)+quote(280,70,90,PK,-4,0))
stg('add',wall(40,30,320,200,.45,8,3,True)+person(330,190,.6,SKIN[2]))
stg('visitors',person(120,120,1.0,P)+quote(200,50,90,Y,4,2)+group(310,150,SKIN[1],.9))
print('ok')
