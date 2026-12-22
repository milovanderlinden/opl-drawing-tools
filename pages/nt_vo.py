import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def heart(x,y,s=1,c=R): return f'<path d="M{x} {y+30*s:.0f} C{x-60*s:.0f} {y-10*s:.0f} {x-40*s:.0f} {y-50*s:.0f} {x} {y-24*s:.0f} C{x+40*s:.0f} {y-50*s:.0f} {x+60*s:.0f} {y-10*s:.0f} {x} {y+30*s:.0f}Z" fill="{c}"/>'
def target(x,y,s=1): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r*s:.0f}" fill="{c}"/>' for r,c in ((46,R),(34,"#fff"),(22,R),(10,"#fff")))+f'<path d="M{x} {y} L{x+44*s:.0f} {y-44*s:.0f}" {st(6*s,B)}/>'
def bars(x,y,s=1): return ''.join(f'<rect x="{x-44*s+k*24*s:.0f}" y="{y+40*s-h*s:.0f}" width="{18*s:.0f}" height="{h*s:.0f}" rx="{3*s:.0f}" fill="{c}"/>' for k,(h,c) in enumerate(((30,BL),(50,BL),(42,BL),(76,G))))
def kanban(x,y,s=1):
    o=''
    for k in range(3):
        cx=x-40*s+k*40*s
        o+=f'<rect x="{cx-16*s:.0f}" y="{y-44*s:.0f}" width="{32*s:.0f}" height="{88*s:.0f}" rx="{4*s:.0f}" fill="#eef2f6"/>'
        for j in range(3-k):
            o+=f'<rect x="{cx-12*s:.0f}" y="{y-38*s+j*28*s:.0f}" width="{24*s:.0f}" height="{22*s:.0f}" rx="{3*s:.0f}" fill="{[Y,BL,G][k]}"/>'
    return o
def culture(x,y,s=1): return heart(x,y,s*.9,R)
IC=[target,bars,kanban,culture]
def obeya(x,y,w,h,s=1):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{16*s:.0f}" fill="{B}" filter="url(#sh)"/><rect x="{x+14*s:.0f}" y="{y+14*s:.0f}" width="{w-28*s:.0f}" height="{h-28*s:.0f}" rx="{8*s:.0f}" fill="#fff"/>'
    cw=(w-28*s)/2; ch=(h-28*s)/2
    for k in range(4):
        cx=x+14*s+cw*(k%2)+cw/2; cy=y+14*s+ch*(k//2)+ch/2
        o+=IC[k](cx,cy,min(cw,ch)/130)
    o+=f'<path d="M{x+w/2} {y+24*s:.0f} V{y+h-24*s:.0f} M{x+24*s:.0f} {y+h/2} H{x+w-24*s:.0f}" stroke="#d5dde6" stroke-width="{4*s:.0f}"/>'
    return o
H=obeya(470,180,660,420,1.2)
for k,x in enumerate((520,680,920,1080)):
    H+=f'<g transform="translate({x-60} 650)">'+laptop(0,0,[BL,G,P,Y][k])+'</g>'
    H+=f'<path d="M{x} 650 L{800+(x-800)*.3:.0f} 604" stroke="#9aa7b5" stroke-width="4" stroke-dasharray="8 8"/>'
header('virtual-obeya-design-studio-illustration',H)
for k,n in enumerate(('strategy','data','work','culture')): stage('virtual-obeya-design-studio-'+n,IC[k](200,130,1.6))
P_=obeya(330,90,540,360,1.0)
for k,(x,y) in enumerate(((150,510),(420,560),(660,560),(930,510))):
    P_+=f'<path d="M{x+60} {y} L{600+(x+60-600)*.4:.0f} 452" stroke="#9aa7b5" stroke-width="5" stroke-dasharray="10 10"/>'
    P_+=f'<g transform="translate({x} {y})">'+laptop(0,0,[BL,G,P,Y][k])+'</g>'+person(x+60,y+140,.8,SKIN[k])
panel('virtual-obeya-design-studio-remote',P_)
print('ok')
