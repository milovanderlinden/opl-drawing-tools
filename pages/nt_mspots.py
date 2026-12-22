import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; RD="#d6334a"
TC=("#7c4dff","#1f6fd1","#2f9e44","#9aa7b5","#ec6624")
def star(x,y,r,c=Y): import math; return '<path d="M'+' L'.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f} {y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))+f'Z" fill="{c}"/>'
def target(x,y,r,c=RD): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r*f:.0f}" fill="{c if k%2==0 else "#fff"}"/>' for k,f in enumerate((1,.7,.4)))
# header: five tiers cascading down, each wider than the one above
def tiers(cx,y0,w0,dw,h,gap,s=1):
    o=''
    for k in range(5):
        w=w0+k*dw; y=y0+k*(h+gap); x=cx-w/2
        o+=f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="{10*s:.0f}" fill="{TC[k]}"/>'
        cy=y+h/2
        if k==0: o+=star(cx,cy,h*.36,"#fff")
        elif k==1: o+=arrow(cx-h*.6,cy,cx+h*.6,cy,"#fff",max(4,h*.09))
        elif k==2: o+=''.join(f'<rect x="{cx-w*.41+j*w*.17:.0f}" y="{cy-h*.25:.0f}" width="{w*.13:.0f}" height="{h*.5:.0f}" rx="5" fill="#fff"/>' for j in range(5))
        elif k==3: o+=''.join(f'<rect x="{cx-w*.3+j*w*.22:.0f}" y="{cy-h*.25:.0f}" width="{w*.16:.0f}" height="{h*.5:.0f}" rx="5" fill="#fff" opacity=".6"/>'+cross(cx-w*.3+j*w*.22+w*.08,cy,h*.018,RD,max(3,h*.06)) for j in range(3))
        else: o+=''.join(f'<circle cx="{cx-w*.3+j*w*.2:.0f}" cy="{cy:.0f}" r="{h*.3:.0f}" fill="#fff"/><circle cx="{cx-w*.3+j*w*.2:.0f}" cy="{cy:.0f}" r="{h*.19:.0f}" fill="{TC[4]}"/><circle cx="{cx-w*.3+j*w*.2:.0f}" cy="{cy:.0f}" r="{h*.08:.0f}" fill="#fff"/>' for j in range(4))
        if k<4: o+=f'<path d="M{cx-14*s:.0f} {y+h+gap*.2:.0f} L{cx} {y+h+gap*.8:.0f} L{cx+14*s:.0f} {y+h+gap*.2:.0f}Z" fill="#9aa7b5"/>'
    return o
header('mspots-illustration',safe(tiers(800,250,240,110,82,24),1.0,800,500))
# panel: the MSPOT table, with plays, targets and stretch targets, and omissions
o=f'<g filter="url(#sh)"><rect x="100" y="70" width="1000" height="660" rx="16" fill="#fff"/></g>'
o+=f'<rect x="130" y="100" width="940" height="70" rx="8" fill="{TC[0]}"/>'+star(600,135,26,"#fff")
o+=f'<rect x="130" y="185" width="940" height="70" rx="8" fill="{TC[1]}"/>'+arrow(570,220,630,220,"#fff",7)
o+=f'<rect x="130" y="270" width="520" height="50" rx="8" fill="#dff3d8"/><rect x="665" y="270" width="190" height="50" rx="8" fill="#ffe3d0"/><rect x="870" y="270" width="200" height="50" rx="8" fill="#ffe3d0"/>'
o+=f'<rect x="360" y="282" width="60" height="26" rx="5" fill="{TC[2]}"/>'+target(760,295,18,TC[4])+target(970,295,18,TC[4])+f'<path d="M995 310 L1010 280" {st(5,TC[4])}/>'
for j in range(4):
    y=335+j*60
    o+=f'<rect x="130" y="{y}" width="520" height="50" rx="6" fill="#f4f7fa"/><rect x="150" y="{y+18}" width="{300-j*40}" height="14" rx="7" fill="#c7d3df"/><rect x="665" y="{y}" width="190" height="50" rx="6" fill="#f4f7fa"/><rect x="870" y="{y}" width="200" height="50" rx="6" fill="#f4f7fa"/><rect x="690" y="{y+18}" width="100" height="14" rx="7" fill="#c7d3df"/><rect x="895" y="{y+18}" width="120" height="14" rx="7" fill="#c7d3df"/>'
o+=f'<rect x="130" y="580" width="940" height="50" rx="8" fill="#eef2f6"/>'+cross(600,605,1.0,TC[3],6)
for j in range(5): o+=f'<rect x="{130+j*190}" y="645" width="180" height="60" rx="6" fill="#f4f7fa"/>'+cross(220+j*190,675,.8,RD,5)
panel('mspots-framework',o)
# stages
stage('mspots-mission', star(200,130,70,TC[0]))
stage('mspots-strategy', arrow(90,130,310,130,TC[1],14)+star(330,130,24,TC[0]))
stage('mspots-plays', ''.join(f'<rect x="{80+j*52}" y="90" width="40" height="80" rx="6" fill="{TC[2]}"/>' for j in range(5)))
stage('mspots-omissions', ''.join(f'<rect x="{100+j*80}" y="90" width="60" height="80" rx="6" fill="#c7d3df"/>'+cross(130+j*80,130,1.0,RD,6) for j in range(3)))
stage('mspots-targets', target(200,130,70,TC[4])+arrow(330,40,215,122,D,7))
print('ok')
