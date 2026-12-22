import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
def heart(x,y,s=1,c=R): return f'<path d="M{x} {y+30*s:.0f} C{x-60*s:.0f} {y-10*s:.0f} {x-40*s:.0f} {y-50*s:.0f} {x} {y-24*s:.0f} C{x+40*s:.0f} {y-50*s:.0f} {x+60*s:.0f} {y-10*s:.0f} {x} {y+30*s:.0f}Z" fill="{c}"/>'
def target(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{R}" stroke-width="{r*.16:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.55:.0f}" fill="none" stroke="{R}" stroke-width="{r*.16:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.2:.0f}" fill="{R}"/>'
def diamond_(x,y,r): return f'<path d="M{x-r} {y-r*.3:.0f} L{x-r*.5:.0f} {y-r*.8:.0f} H{x+r*.5:.0f} L{x+r} {y-r*.3:.0f} L{x} {y+r*.9:.0f}Z" fill="{BL}" stroke="{B}" stroke-width="{r*.1:.0f}" stroke-linejoin="round"/>'
def clist(x,y,s): return f'<rect x="{x-24*s:.0f}" y="{y-30*s:.0f}" width="{48*s:.0f}" height="{60*s:.0f}" rx="{5*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{4*s:.0f}"/>'+''.join(check(x-10*s,y-14*s+k*16*s,.4*s,G,4*s)+f'<rect x="{x:.0f}" y="{y-18*s+k*16*s:.0f}" width="{14*s:.0f}" height="{5*s:.0f}" rx="2" fill="#9aa7b5"/>' for k in range(3))
def upa(x,y,s): return f'<path d="M{x} {y-30*s:.0f} L{x+26*s:.0f} {y} H{x+10*s:.0f} V{y+28*s:.0f} H{x-10*s:.0f} V{y} H{x-26*s:.0f}Z" fill="{G}"/>'
# canvas layout: 4 columns x 3 rows-ish like the team canvas
def canvas(x,y,w,h,s=1,icons=True,notes=False):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{12*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'
    c1,c2,c3=x+w*.25,x+w*.5,x+w*.75; r1,r2=y+h*.36,y+h*.68
    o+=f'<path d="M{c1:.0f} {y} V{r2:.0f} M{c3:.0f} {y} V{r2:.0f} M{x} {r2:.0f} H{x+w} M{c2:.0f} {r2:.0f} V{y+h} M{c1:.0f} {r1:.0f} H{c3:.0f} M{c2:.0f} {y} V{r2:.0f}" stroke="{B}" stroke-width="{3*s:.0f}"/>'
    o+=f'<circle cx="{c2:.0f}" cy="{r1:.0f}" r="{h*.13:.0f}" fill="#fff" stroke="{B}" stroke-width="{3*s:.0f}"/>'+heart(c2,r1+4*s,h/700,R)
    if icons:
        k=h/400
        cells=[((x+c1)/2,y+h*.1,'people'),((c1+c2)/2,y+h*.1,'goal'),((c2+c3)/2,y+h*.1,'values'),((c3+x+w)/2,y+h*.1,'rules'),
               ((c1+c2)/2,r1+h*.08,'personal'),((c2+c3)/2,r1+h*.08,'needs'),((x+c2)/2,r2+h*.08,'strengths'),((c2+x+w)/2,r2+h*.08,'weak')]
        for cx,cy,t in cells:
            if t=='people': o+=person(cx,cy-10*k,.5*k,B)
            if t=='goal': o+=target(cx,cy,int(18*k))
            if t=='values': o+=diamond_(cx,cy,int(18*k))
            if t=='rules': o+=clist(cx,cy,.6*k)
            if t=='personal': o+=flag(cx-8*k,cy+6*k,.35*k,G)
            if t=='needs': o+=speech(cx,cy,.45*k,"#fff",B)
            if t=='strengths': o+=upa(cx,cy,.7*k)
            if t=='weak': o+=excl(cx,cy,int(18*k),P)
    if notes:
        import random; random.seed(3)
        for t in range(26):
            nx=x+random.uniform(.04,.86)*w; ny=y+random.uniform(.18,.88)*h
            if abs(nx-c2)<h*.15 and abs(ny-r1)<h*.15: continue
            o+=note(nx,ny,w*.07,h*.1,random.choice([Y,PK,LG,BL,OR]),random.choice([-4,-2,2,4]),0)
    return o
o=canvas(470,200,660,420,1.2,True,True)+group(480,640,SKIN[1],1.4)+group(1120,640,SKIN[3],1.4)
header('team-canvas-illustration',safe(o,0.95,800,470))
stage('team-canvas-prepare',canvas(80,40,240,170,.5))
stage('team-canvas-fill',canvas(80,40,240,170,.5,False,True))
stage('team-canvas-discuss',group(200,110,SKIN[1],1.5)+speech(110,60,.8,"#fff",B)+speech(290,60,.8,"#fff",B))
stage('team-canvas-review',canvas(80,40,240,170,.5,False,True)+ok(320,50,28))
stage('team-canvas-revisit',canvas(60,50,220,160,.45,False,True)+f'<path d="M310 60 A60 60 0 1 1 300 190" {st(7,G)}/><path d="M286 176 L302 192 L282 208" {st(7,G)}/>')
panel('team-canvas-sections',canvas(90,110,1020,600,1.6,True,False))
print('ok')
