import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def heart(x,y,s=1,c=R): return f'<path d="M{x} {y+30*s:.0f} C{x-60*s:.0f} {y-10*s:.0f} {x-40*s:.0f} {y-50*s:.0f} {x} {y-24*s:.0f} C{x+40*s:.0f} {y-50*s:.0f} {x+60*s:.0f} {y-10*s:.0f} {x} {y+30*s:.0f}Z" fill="{c}"/>'
def eye(x,y,s): return f'<path d="M{x-40*s:.0f} {y} Q{x} {y-34*s:.0f} {x+40*s:.0f} {y} Q{x} {y+34*s:.0f} {x-40*s:.0f} {y}Z" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}"/><circle cx="{x}" cy="{y}" r="{13*s:.0f}" fill="{B}"/>'
def steps(x,y,s): return ''.join(f'<rect x="{x-40*s+k*27*s:.0f}" y="{y+20*s-k*20*s:.0f}" width="{27*s:.0f}" height="{20*s+k*20*s:.0f}" fill="{G}" stroke="#fff" stroke-width="{2*s:.0f}"/>' for k in range(3))+f'<path d="M{x-34*s:.0f} {y+6*s:.0f} L{x+30*s:.0f} {y-40*s:.0f}" {st(5*s,B)}/><path d="M{x+14*s:.0f} {y-40*s:.0f} L{x+32*s:.0f} {y-42*s:.0f} L{x+28*s:.0f} {y-24*s:.0f}" {st(5*s,B)}/>'
def rock(x,y,s): return f'<path d="M{x-44*s:.0f} {y+26*s:.0f} L{x-30*s:.0f} {y-14*s:.0f} L{x-6*s:.0f} {y-30*s:.0f} L{x+24*s:.0f} {y-20*s:.0f} L{x+44*s:.0f} {y+26*s:.0f}Z" fill="#8e9aa6" stroke="{B}" stroke-width="{4*s:.0f}" stroke-linejoin="round"/>'
def gauge(x,y,s):
    import math
    a=math.radians(-35)
    return f'<path d="M{x-40*s:.0f} {y+14*s:.0f} A{40*s:.0f} {40*s:.0f} 0 0 1 {x+40*s:.0f} {y+14*s:.0f}" {st(12*s,"#e3e9f0")}/><path d="M{x-40*s:.0f} {y+14*s:.0f} A{40*s:.0f} {40*s:.0f} 0 0 1 {x+28*s:.0f} {y-14*s:.0f}" {st(12*s,BL)}/><path d="M{x} {y+14*s:.0f} L{x+30*s*math.cos(a):.0f} {y+14*s+30*s*math.sin(a):.0f}" {st(5*s,B)}/><circle cx="{x}" cy="{y+14*s:.0f}" r="{6*s:.0f}" fill="{B}"/>'
IC=[eye,lambda x,y,s:heart(x,y+4*s,.9*s,R),steps,rock,gauge]
def v2doc(x,y,w,h,s,lines_=True):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{12*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'
    rh=h/5
    for k in range(5):
        ry=y+rh*(k+.5)
        o+=IC[k](x+rh*.55+6*s,ry,rh/110)
        if lines_: o+=''.join(f'<rect x="{x+rh*1.2:.0f}" y="{ry-rh*.15+j*rh*.22:.0f}" width="{(w-rh*1.4)*[.8,.55][j]:.0f}" height="{rh*.1:.0f}" rx="{3*s:.0f}" fill="#c7d3df"/>' for j in range(2))
        if k<4: o+=f'<path d="M{x+10*s:.0f} {y+rh*(k+1):.0f} H{x+w-10*s:.0f}" stroke="#e3e9f0" stroke-width="{2*s:.0f}"/>'
    return o
o=v2doc(650,180,300,440,1.0)
for k,x in enumerate((470,800,1130)): o+=v2doc(x-60,700,120,170,.4,False) if False else ''
o+=v2doc(450,560,150,220,.5,False)+v2doc(725,640,150,220,.5,False) if False else ''
header('v2moms-illustration',safe(v2doc(560,190,480,600,1.2),1.0,800,490))
# cascade panel
pz=v2doc(510,60,180,260,.6,True)
for k,x in enumerate((180,510,840)):
    pz+=f'<path d="M600 320 C600 400 {x+90} 380 {x+90} 440" {st(6,"#9aa7b5")}/>'
    pz+=v2doc(x,450,180,260,.6,True)
panel('v2moms-cascade',pz)
names=['vision','values','methods','obstacles','measures']
for k,n in enumerate(names): stage('v2moms-'+n,IC[k](200,130,1.8))
print('ok')
