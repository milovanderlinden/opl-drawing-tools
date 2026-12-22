import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def books(x,y,s):
    return ''.join(f'<rect x="{x-50*s+k*26*s:.0f}" y="{y-40*s-(k%2)*8*s:.0f}" width="{22*s:.0f}" height="{80*s+(k%2)*8*s:.0f}" rx="{3*s:.0f}" fill="{[R,BL,G,Y][k]}" stroke="{B}" stroke-width="{3*s:.0f}"/>' for k in range(4))+f'<rect x="{x-58*s:.0f}" y="{y+40*s:.0f}" width="{116*s:.0f}" height="{8*s:.0f}" fill="{B}"/>'
def home(x,y,s,c=R):
    return f'<path d="M{x-50*s:.0f} {y+40*s:.0f} V{y-6*s:.0f} L{x} {y-50*s:.0f} L{x+50*s:.0f} {y-6*s:.0f} V{y+40*s:.0f}Z" fill="{c}" stroke="{B}" stroke-width="{4*s:.0f}" stroke-linejoin="round"/><rect x="{x-12*s:.0f}" y="{y+8*s:.0f}" width="{24*s:.0f}" height="{32*s:.0f}" fill="#fff"/>'
def cat(k,x,y,s):
    if k==0: return books(x,y,s*.9)
    if k==1: return pbox(x-40*s,y-30*s,70*s,70*s,22*s,OR,"#e8945c","#ffd2b3",False,False)
    if k==2: return gear(int(x),int(y),int(42*s),G,9,'#fff')
    return group(x,y-20*s,SKIN[1],1.1*s)
def mindmap(cx,cy,R0,s,leaves=True):
    import math
    o=''
    angs=[-140,-40,40,140]
    for k,a in enumerate(angs):
        x=cx+R0*1.25*math.cos(math.radians(a)); y=cy+R0*math.sin(math.radians(a))
        o+=f'<path d="M{cx} {cy} Q{(cx+x)/2:.0f} {y:.0f} {x:.0f} {y:.0f}" {st(8*s,"#9aa7b5")}/>'
        if leaves:
            for j in range(3):
                lx=x+(1 if math.cos(math.radians(a))>0 else -1)*R0*.55; ly=y+(j-1)*R0*.32
                o+=f'<path d="M{x:.0f} {y:.0f} Q{(x+lx)/2:.0f} {ly:.0f} {lx:.0f} {ly:.0f}" {st(4*s,"#c7d3df")}/><rect x="{lx-26*s:.0f}" y="{ly-12*s:.0f}" width="{52*s:.0f}" height="{24*s:.0f}" rx="{6*s:.0f}" fill="{LG}" stroke="{B}" stroke-width="{2*s:.0f}"/>'
    for k,a in enumerate(angs):
        x=cx+R0*1.25*math.cos(math.radians(a)); y=cy+R0*math.sin(math.radians(a))
        o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{62*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'+cat(k,x,y,.8*s)
    o+=f'<circle cx="{cx}" cy="{cy}" r="{70*s:.0f}" fill="{Y}" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'+home(cx,cy+4*s,.85*s,R)
    return o
header('organum-illustration',safe(mindmap(800,470,190,1.0,True),1.0,800,470))
panel('organum-categories',mindmap(600,400,240,1.25,False))
stage('organum-repository',books(200,130,1.4))
stage('organum-products',pbox(150,80,100,100,32,OR,"#e8945c","#ffd2b3",True,False))
stage('organum-operations',gear(170,130,60,G,9,'#e9eef4')+gear(270,90,36,B,8,'#e9eef4'))
stage('organum-organisation',group(200,100,SKIN[2],1.5)+ptimer(320,60,28,.3))
print('ok')
