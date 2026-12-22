import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def grid(x,y,w,h,s=1):
    o=''
    for k,(qx,qy,c) in enumerate(((0,0,'#fdf0c8'),(1,0,'#dff0d0'),(0,1,'#e3f1fb'),(1,1,'#fde2d8'))):
        o+=f'<rect x="{x+qx*w/2:.0f}" y="{y+qy*h/2:.0f}" width="{w/2:.0f}" height="{h/2:.0f}" fill="{c}"/>'
    o+=f'<path d="M{x} {y-20*s:.0f} V{y+h} H{x+w+20*s:.0f}" {st(7*s,B)}/><path d="M{x-12*s:.0f} {y-4*s:.0f} L{x} {y-24*s:.0f} L{x+12*s:.0f} {y-4*s:.0f}" {st(7*s,B)}/><path d="M{x+w+4*s:.0f} {y+h-12*s:.0f} L{x+w+24*s:.0f} {y+h} L{x+w+4*s:.0f} {y+h+12*s:.0f}" {st(7*s,B)}/>'
    o+=f'<path d="M{x+w/2:.0f} {y} V{y+h} M{x} {y+h/2:.0f} H{x+w}" stroke="#9aa7b5" stroke-width="{4*s:.0f}" stroke-dasharray="{10*s:.0f} {8*s:.0f}"/>'
    return o
def crown(x,y,s=1): return f'<path d="M{x-22*s:.0f} {y+12*s:.0f} L{x-26*s:.0f} {y-14*s:.0f} L{x-10*s:.0f} {y} L{x} {y-18*s:.0f} L{x+10*s:.0f} {y} L{x+26*s:.0f} {y-14*s:.0f} L{x+22*s:.0f} {y+12*s:.0f}Z" fill="{Y}" stroke="{B}" stroke-width="{4*s:.0f}" stroke-linejoin="round"/>'
def gridpeople(x,y,w,h,s=1):
    o=grid(x,y,w,h,s)
    o+=person(x+w*.25,y+h*.3,1.0*s,SKIN[0])+person(x+w*.72,y+h*.3,1.1*s,SKIN[2])+crown(x+w*.72,y+h*.3-70*s,1.1*s)
    o+=person(x+w*.27,y+h*.8,.7*s,SKIN[1])+person(x+w*.75,y+h*.8,.8*s,SKIN[3])+person(x+w*.62,y+h*.82,.7*s,SKIN[0])
    return o
header('stakeholder-map-illustration',gridpeople(500,230,600,540,1.0))
stage('stakeholder-map-list',''.join(note(90+(k%4)*58,50+(k//4)*80,50,50,Y,[-5,3,-2,4,-3,5,2,-4][k],0) for k in range(8)))
stage('stakeholder-map-merge',''.join(note(90+(k%3)*60,70+(k//3)*60,50,50,Y,[-5,3,-2,4,-3,5][k],0) for k in range(6))+arrow(280,130,330,130,B,8))
stage('stakeholder-map-grid',gridpeople(110,40,180,170,.35))
stage('stakeholder-map-plan',f'<rect x="120" y="50" width="160" height="150" rx="12" fill="#fff" stroke="{B}" stroke-width="8"/><rect x="120" y="50" width="160" height="40" rx="12" fill="{R}"/><rect x="120" y="76" width="160" height="14" fill="{R}"/>'+''.join(f'<rect x="{140+k*36}" y="{108+j*30}" width="22" height="18" rx="3" fill="{BL if (k+j)%3 else G}"/>' for k in range(4) for j in range(3)))
print('ok')
