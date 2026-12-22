import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"
def heart(x,y,s=1,c=PK): return f'<path d="M{x} {y+14*s:.0f} C{x-26*s:.0f} {y-4*s:.0f} {x-16*s:.0f} {y-24*s:.0f} {x} {y-10*s:.0f} C{x+16*s:.0f} {y-24*s:.0f} {x+26*s:.0f} {y-4*s:.0f} {x} {y+14*s:.0f}Z" fill="{c}"/>'
def phones(x,y,s=1): return f'<path d="M{x-22*s:.0f} {y+6*s:.0f} A{22*s:.0f} {22*s:.0f} 0 0 1 {x+22*s:.0f} {y+6*s:.0f}" {st(6*s,D)}/><rect x="{x-30*s:.0f}" y="{y:.0f}" width="{14*s:.0f}" height="{22*s:.0f}" rx="{5*s:.0f}" fill="{B}"/><rect x="{x+16*s:.0f}" y="{y:.0f}" width="{14*s:.0f}" height="{22*s:.0f}" rx="{5*s:.0f}" fill="{B}"/>'
def star(x,y,r,c=Y):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
SEC=[lambda x,y,s:phones(x,y-6*s,s), lambda x,y,s:speech(x,y,.45*s,"#fff",B), lambda x,y,s:thumb(x,y,True,.5*s,G), lambda x,y,s:star(x,y,20*s,OR), lambda x,y,s:heart(x,y,1.1*s)]
def manual(x,y,w,h,s=1,n=5):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{10*s:.0f}" fill="#fff"/></g><rect x="{x}" y="{y}" width="{w*.06:.0f}" height="{h}" rx="{6*s:.0f}" fill="{B}"/>'
    o+=f'<circle cx="{x+w*.3:.0f}" cy="{y+h*.15:.0f}" r="{h*.09:.0f}" fill="#e6eef6"/>'+person(round(x+w*.3),round(y+h*.12),h/900*s if False else h/900,SKIN[1])
    o+=f'<rect x="{x+w*.48:.0f}" y="{y+h*.11:.0f}" width="{w*.4:.0f}" height="{h*.035:.0f}" rx="{h*.017:.0f}" fill="{D}"/>'
    for k in range(n):
        yy=y+h*(.33+k*.135)
        o+=SEC[k](round(x+w*.22),round(yy),h/560)+''.join(f'<rect x="{x+w*.38:.0f}" y="{yy-h*.03+j*h*.04:.0f}" width="{w*(.5-j*.12):.0f}" height="{h*.022:.0f}" rx="{h*.011:.0f}" fill="#c7d3df"/>' for j in range(2))
    return o
o=manual(780,190,340,560,1.0)+person(560,520,2.2,SKIN[3])+f'<path d="M640 620 L770 560" {st(18,SKIN[3])}/>'
header('personal-user-manuals-illustration',safe(o,1.0,820,500))
panel('personal-user-manuals-sections',manual(300,40,600,720,1.0))
stage('personal-user-manuals-template', manual(140,20,120,220,.4))
stage('personal-user-manuals-write', ptimer(130,130,50,.08,OR)+marker(260,140,1.2))
stage('personal-user-manuals-ask', person(150,100,1.0,SKIN[1])+person(290,100,1.0,SKIN[2])+speech(230,40,.6,"#fff",G))
stage('personal-user-manuals-share', group(130,100,SKIN[0],1.2)+manual(240,40,110,180,.35))
stage('personal-user-manuals-update', manual(140,20,120,220,.4)+f'<path d="M330 130 A44 44 0 1 1 312 94" {st(7,B)}/><path d="M298 82 L314 96 L298 108" {st(7,B)}/>')
print('ok')
