import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def target(x,y,r,c=R): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="{r*.16:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.58:.0f}" fill="none" stroke="{c}" stroke-width="{r*.16:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.2:.0f}" fill="{c}"/>'
def rules(x,y,s=1): return ok(x-26*s,y-22*s,int(20*s))+bad(x-26*s,y+26*s,int(20*s))+f'<path d="M{x+2*s:.0f} {y-22*s:.0f} H{x+44*s:.0f} M{x+2*s:.0f} {y+26*s:.0f} H{x+44*s:.0f}" {st(8*s,"#9aa9b8")}/>'
ICONS=[('purpose',lambda x,y,s: target(x,y,int(44*s))),
       ('principles',lambda x,y,s: rules(x,y,s)),
       ('participants',lambda x,y,s: group(x,y-30*s,SKIN[2],1.1*s)),
       ('structure',lambda x,y,s: network(x,y,1.1*s,B)),
       ('practices',lambda x,y,s: gear(x,y,int(40*s),G))]
COL=[R,B,OR,BL,G]
def cycle(cx,cy,R0,r,s):
    o=''
    pts=[(cx+R0*math.cos(math.radians(-90+k*72)),cy+R0*math.sin(math.radians(-90+k*72))) for k in range(5)]
    for k in range(5):
        x1,y1=pts[k]; x2,y2=pts[(k+1)%5]
        a1=math.atan2(y2-y1,x2-x1); 
        sx,sy=x1+(r+14)*math.cos(a1),y1+(r+14)*math.sin(a1); ex,ey=x2-(r+20)*math.cos(a1),y2-(r+20)*math.sin(a1)
        o+=f'<path d="M{sx:.0f} {sy:.0f} L{ex:.0f} {ey:.0f}" {st(7,"#9aa9b8")}/>'
        hx,hy=ex,ey; L=18
        o+=f'<path d="M{hx-L*math.cos(a1-0.5):.0f} {hy-L*math.sin(a1-0.5):.0f} L{hx:.0f} {hy:.0f} L{hx-L*math.cos(a1+0.5):.0f} {hy-L*math.sin(a1+0.5):.0f}" {st(7,"#9aa9b8")}/>'
    for k,(x,y) in enumerate(pts):
        o+=f'<g filter="url(#sh)"><circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" stroke="{COL[k]}" stroke-width="8"/></g>'+ICONS[k][1](x,y,s)
    return o
o=cycle(800,500,260,95,1.25)
o+=ok(800,500,46)
header('purpose-to-practice-illustration',safe(o,1.0,800,510))
for k,(n,f) in enumerate(ICONS):
    stage('purpose-to-practice-'+n,f'<circle cx="200" cy="130" r="95" fill="#fff" stroke="{COL[k]}" stroke-width="8"/>'+f(200,130 if n!='participants' else 140,1.5 if n!='participants' else 1.05))
# panel 1-2-4-All
o=''
xs=[170,420,720,1020]
o+=person(xs[0],330,1.2,SKIN[2])
o+=person(xs[1]-50,330,1.2,SKIN[2])+person(xs[1]+50,330,1.2,R)
o+=''.join(person(xs[2]-60+(k%2)*120,250+(k//2)*150,1.0,[SKIN[2],R,SKIN[0],OR][k]) for k in range(4))
o+=group(xs[3],300,SKIN[0],1.8)+group(xs[3],440,SKIN[1],1.5)
for x in xs[:3]: o+=f'<path d="M{x+120 if x!=420 else x+140} 400 H{x+(170 if x==170 else 180) }" {st(0)}/>'
for a,b in ((260,300),(530,580),(830,880)): o+=f'<path d="M{a} 420 H{b}" {st(8,B)}/><path d="M{b-18} 402 L{b} 420 L{b-18} 438" {st(8,B)}/>'
o+=''.join(note(xs[0]-30,520,60,60,Y))+note(xs[1]-70,520,60,60,Y)+note(xs[1]+10,520,60,60,Y)+note(xs[2]-30,560,60,60,Y)+note(xs[3]-30,600,70,70,Y)
panel('purpose-to-practice-1-2-4-all',o)
print('ok')
