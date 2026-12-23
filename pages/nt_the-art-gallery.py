import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
def doodle(k,x,y,s):
    w=f'stroke="{B}" stroke-width="{4*s:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if k==0: return f'<circle cx="{x}" cy="{y}" r="{14*s:.0f}" {w}/>'+''.join(f'<path d="M{x+20*s*math.cos(a):.0f} {y+20*s*math.sin(a):.0f} L{x+28*s*math.cos(a):.0f} {y+28*s*math.sin(a):.0f}" {w}/>' for a in [i*math.pi/4 for i in range(8)])
    if k==1: return f'<path d="M{x-22*s:.0f} {y+20*s:.0f} V{y-4*s:.0f} L{x} {y-24*s:.0f} L{x+22*s:.0f} {y-4*s:.0f} V{y+20*s:.0f}Z M{x-6*s:.0f} {y+20*s:.0f} V{y+6*s:.0f} H{x+6*s:.0f} V{y+20*s:.0f}" {w}/>'
    if k==2: return f'<circle cx="{x}" cy="{y+2*s:.0f}" r="{20*s:.0f}" {w}/><path d="M{x-18*s:.0f} {y-10*s:.0f} L{x-14*s:.0f} {y-28*s:.0f} L{x-4*s:.0f} {y-18*s:.0f} M{x+18*s:.0f} {y-10*s:.0f} L{x+14*s:.0f} {y-28*s:.0f} L{x+4*s:.0f} {y-18*s:.0f}" {w}/><circle cx="{x-7*s:.0f}" cy="{y}" r="{2.5*s:.1f}" fill="{B}"/><circle cx="{x+7*s:.0f}" cy="{y}" r="{2.5*s:.1f}" fill="{B}"/><path d="M{x-5*s:.0f} {y+9*s:.0f} Q{x} {y+13*s:.0f} {x+5*s:.0f} {y+9*s:.0f}" {w}/>'
    if k==3: return f'<path d="M{x-26*s:.0f} {y+6*s:.0f} Q{x-16*s:.0f} {y-22*s:.0f} {x-4*s:.0f} {y+2*s:.0f} T{x+20*s:.0f} {y-4*s:.0f} M{x-24*s:.0f} {y+20*s:.0f} Q{x} {y+8*s:.0f} {x+24*s:.0f} {y+20*s:.0f}" {w}/>'
    if k==4: return f'<path d="M{x-24*s:.0f} {y+14*s:.0f} Q{x-24*s:.0f} {y-18*s:.0f} {x} {y-6*s:.0f} Q{x+24*s:.0f} {y-18*s:.0f} {x+24*s:.0f} {y+14*s:.0f} M{x-16*s:.0f} {y+14*s:.0f} V{y+24*s:.0f} M{x+16*s:.0f} {y+14*s:.0f} V{y+24*s:.0f}" {w}/><circle cx="{x-28*s:.0f}" cy="{y-10*s:.0f}" r="{8*s:.0f}" {w}/>'
    return f'<path d="M{x-20*s:.0f} {y+20*s:.0f} L{x-20*s:.0f} {y-6*s:.0f} Q{x-20*s:.0f} {y-24*s:.0f} {x} {y-24*s:.0f} Q{x+20*s:.0f} {y-24*s:.0f} {x+20*s:.0f} {y-6*s:.0f} V{y+20*s:.0f} L{x+10*s:.0f} {y+12*s:.0f} L{x} {y+20*s:.0f} L{x-10*s:.0f} {y+12*s:.0f}Z" {w}/><circle cx="{x-7*s:.0f}" cy="{y-6*s:.0f}" r="{3*s:.0f}" fill="{B}"/><circle cx="{x+7*s:.0f}" cy="{y-6*s:.0f}" r="{3*s:.0f}" fill="{B}"/>'
def framed(k,x,y,sz,c):
    f=sz*.14
    return f'<rect x="{x-sz/2-f:.0f}" y="{y-sz/2-f:.0f}" width="{sz+2*f:.0f}" height="{sz+2*f:.0f}" rx="4" fill="#b07d4f" filter="url(#sh)"/><rect x="{x-sz/2:.0f}" y="{y-sz/2:.0f}" width="{sz:.0f}" height="{sz:.0f}" fill="{c}"/>'+doodle(k,x,y,sz/80)
cols=[Y,PK,LG,BL,OR,Y]
o=f'<rect x="400" y="560" width="800" height="12" rx="6" fill="#c7d3df"/>'
pos=[(520,300,130),(700,260,110),(880,310,140),(1060,270,120),(600,450,100),(980,460,110)]
for k,(x,y,s) in enumerate(pos): o+=framed(k,x,y,s,cols[k])
o+=person(760,600,1.3,SKIN[1])+person(860,620,1.1,SKIN[3])
header('the-art-gallery-illustration',safe(o,1.0,800,450))
pz=f'<rect x="80" y="40" width="1040" height="560" rx="16" fill="#fff" stroke="{B}" stroke-width="6" filter="url(#sh)"/>'
for k in range(12):
    x=200+(k%6)*160; y=190+(k//6)*230
    pz+=note(x-55,y-55,110,110,[Y,PK,LG,BL,OR,Y][k%6],(-4,3,-2,4,-3,2)[k%6],0)+doodle(k%6,x,y,1.3)
pz+=group(400,665,SKIN[1],1.2)+group(800,665,SKIN[3],1.2)
panel('the-art-gallery-wall',pz)
def stg(n,b): stage('the-art-gallery-'+n,b)
stg('doodle',note(150,60,120,120,Y,-3,0)+doodle(2,210,120,1.3)+marker(300,90,1.0) if 'marker' in dir() else note(140,60,120,120,Y,-3,0)+doodle(2,200,120,1.3))
stg('stick',f'<rect x="60" y="40" width="280" height="180" rx="10" fill="#fff" stroke="{B}" stroke-width="4"/>'+note(100,70,70,70,PK,3,0)+doodle(0,135,105,.9)+note(200,90,70,70,LG,-3,0)+doodle(1,235,125,.9)+f'<path d="M320 60 Q340 120 290 140" {st(5,B)} stroke-dasharray="8 8"/>')
fitstage('the-art-gallery-admire',framed(5,200,90,90,BL)+group(200,190,SKIN[2],1.0))
print('ok')
