import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
NC=[Y,PK,BL,G,OR]
def kanban(x,y,w,h,s=1):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{8*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'
    cw=w/3
    for c in range(3):
        if c: o+=f'<path d="M{x+cw*c:.0f} {y+10*s:.0f} V{y+h-10*s:.0f}" stroke="#d5dde6" stroke-width="{4*s:.0f}"/>'
        for j in range([4,2,3][c]):
            nw=cw*.6
            o+=note(x+cw*c+cw*.2,y+14*s+j*(nw+10*s),nw,nw,NC[(c*2+j)%5],[-3,4,-2,3][j%4],0)
    return o
def mon(x,y,w,h,s=1):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{10*s:.0f}" fill="{B}" filter="url(#sh)"/>'
    gw=(w-30*s)/4; gh=(h-30*s)/3
    for i in range(4):
        for j in range(3):
            o+=f'<rect x="{x+15*s+i*gw+3*s:.0f}" y="{y+15*s+j*gh+3*s:.0f}" width="{gw-6*s:.0f}" height="{gh-6*s:.0f}" rx="{3*s:.0f}" fill="{G if (i,j)!=(2,1) else R}"/>'
    return o+f'<rect x="{x+w/2-8*s:.0f}" y="{y+h:.0f}" width="{16*s:.0f}" height="{30*s:.0f}" fill="{B}"/>'
def burn(x,y,w,h,s=1):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{8*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'
            f'<path d="M{x+20*s:.0f} {y+20*s:.0f} V{y+h-20*s:.0f} H{x+w-20*s:.0f}" {st(4*s,B)}/>'
            f'<path d="M{x+24*s:.0f} {y+30*s:.0f} L{x+w-26*s:.0f} {y+h-24*s:.0f}" stroke="#9aa7b5" stroke-width="{4*s:.0f}" stroke-dasharray="{8*s:.0f} {6*s:.0f}"/>'
            f'<path d="M{x+24*s:.0f} {y+30*s:.0f} L{x+w*.35:.0f} {y+h*.4:.0f} L{x+w*.5:.0f} {y+h*.42:.0f} L{x+w*.7:.0f} {y+h*.62:.0f}" {st(6*s,R)}/>')
def wall(ox,oy,s=1):
    o=f'<rect x="{ox}" y="{oy}" width="{760*s:.0f}" height="{420*s:.0f}" rx="{12*s:.0f}" fill="#f4f1ea"/>'
    o+=kanban(ox+30*s,oy+30*s,250*s,360*s,s)+mon(ox+310*s,oy+40*s,230*s,160*s,s)+burn(ox+570*s,oy+40*s,160*s,160*s,s)
    o+=''.join(note(ox+(320+k*70)*s,oy+260*s,56*s,56*s,NC[k%5],[-5,3,-2,6,-4,2][k],0) for k in range(6))
    return o
H=wall(420,180,1.0)+person(560,690,1.2,SKIN[1])+person(1040,700,1.1,SKIN[2])
H+=f'<path d="M590 640 L630 610" stroke="#9aa7b5" stroke-width="5" stroke-dasharray="10 8"/>'
header('visualisation-of-work-illustration',H)
P_=wall(220,60,1.0)+person(380,640,1.4,SKIN[0])+person(820,650,1.3,SKIN[3])+speech(500,520,1.2)+speech(700,530,1.2,"#fff",B) if False else wall(220,60,1.0)+person(400,650,1.4,SKIN[0])+person(820,660,1.3,SKIN[3])+speech(560,560,1.1)
panel('visualisation-of-work-walking-the-walls',P_)
fitstage('visualisation-of-work-line-of-sight',person(120,170,1.2,SKIN[1])+f'<path d="M150 120 L250 90" stroke="#9aa7b5" stroke-width="6" stroke-dasharray="12 8"/>'+kanban(250,40,110,150,.5))
stage('visualisation-of-work-colour-code',''.join(note(90+k*80,70+(k%2)*20,64,64,c,[-5,3,-3,5][k],0) for k,c in enumerate((Y,Y,PK,PK)))+''.join(note(90+k*80,160+(k%2)*10,64,64,BL,[4,-3,5,-4][k],0) for k in range(4)) if False else ''.join(note(80+k*64,50+j*80,54,54,[Y,PK,BL][j],[-5,3,-3,5,2][k],0) for k in range(4) for j in range(2)))
stage('visualisation-of-work-introduce',kanban(90,40,130,170,.55)+person(290,170,1.1,SKIN[2])+speech(300,60,.8))
stage('visualisation-of-work-keep-current',f'<path d="M200 60 A70 70 0 1 1 132 116" {st(12,B)}/><path d="M112 96 L132 122 L156 100" {st(12,B)}/>'+burn(165,100,70,60,.4))
print('ok')
