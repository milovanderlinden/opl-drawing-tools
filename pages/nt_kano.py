import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; MUST="#4b5563"; PERF="#1f6fd1"; DEL="#2f9e44"; REV="#d9342b"; IND="#9aa7b5"
def face(x,y,r,happy,c):
    m=f'M{x-r*.45:.0f} {y+r*.2:.0f} Q{x} {y+r*.65:.0f} {x+r*.45:.0f} {y+r*.2:.0f}' if happy else f'M{x-r*.45:.0f} {y+r*.5:.0f} Q{x} {y+r*.05:.0f} {x+r*.45:.0f} {y+r*.5:.0f}'
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x-r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.12:.0f}" fill="{D}"/><circle cx="{x+r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.12:.0f}" fill="{D}"/><path d="{m}" {st(max(3,r*.12),D)}/>'
def kano(cx,cy,w,h,curves,sw=10,faces=True,ax=6):
    o=f'<path d="M{cx-w} {cy} H{cx+w}" {st(ax,D)}/><path d="M{cx+w-4} {cy-14} L{cx+w+18} {cy} L{cx+w-4} {cy+14}z" fill="{D}"/>'
    o+=f'<path d="M{cx} {cy+h} V{cy-h}" {st(ax,D)}/><path d="M{cx-14} {cy-h+4} L{cx} {cy-h-18} L{cx+14} {cy-h+4}z" fill="{D}"/>'
    for k in curves:
        if k=='must': d=f'M{cx-w*.85:.0f} {cy+h*.95:.0f} Q{cx-w*.1:.0f} {cy+h*.15:.0f} {cx+w*.85:.0f} {cy+h*.05:.0f}'; c=MUST
        if k=='perf': d=f'M{cx-w*.85:.0f} {cy+h*.75:.0f} L{cx+w*.85:.0f} {cy-h*.75:.0f}'; c=PERF
        if k=='del': d=f'M{cx-w*.85:.0f} {cy-h*.08:.0f} Q{cx+w*.1:.0f} {cy-h*.15:.0f} {cx+w*.85:.0f} {cy-h*.95:.0f}'; c=DEL
        if k=='rev': d=f'M{cx-w*.7:.0f} {cy-h*.8:.0f} L{cx+w*.7:.0f} {cy+h*.8:.0f}'; c=REV
        if k=='ind': d=f'M{cx-w*.85:.0f} {cy-h*.02:.0f} H{cx+w*.85:.0f}'; c=IND
        o+=f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
    return o
# header
o=f'<g filter="url(#sh)"><rect x="440" y="200" width="720" height="600" rx="20" fill="#fff"/></g>'
o+=kano(820,500,290,250,('must','perf','del'),14)
o+=face(520,270,38,True,"#ffd166")+face(520,730,38,False,"#f4a3a3")
header('kano-model-illustration',o)
# five category stages
cat=[('must','must'),('performance','perf'),('attractive','del'),('indifferent','ind'),('reverse','rev')]
for n,k in cat:
    stage('kano-model-'+n, kano(200,130,130,95,(k,),12,ax=4))
# what-to-build panel: three boxes: musts (all, full), performance (some), delighter (one star)
def star(x,y,r,c=Y):
    import math
    pts=' '.join(f'{x+math.cos(math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.45)*-1:.0f},{y-math.sin(math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.45):.0f}' for i in range(10))
    return f'<polygon points="{pts}" fill="{c}" stroke="#d99a00" stroke-width="5" stroke-linejoin="round"/>'
o=''
# basket / release box
o+=f'<path d="M180 330 H1020 L960 700 H240Z" fill="#e7edf4" stroke="{D}" stroke-width="8" stroke-linejoin="round"/>'
for i in range(4): o+=f'<rect x="{250+i*95}" y="390" width="80" height="80" rx="10" fill="{MUST}"/>'+check(290+i*95,430,1.4,"#fff",8)
for i in range(3): o+=f'<rect x="{250+i*95}" y="{520}" width="80" height="80" rx="10" fill="{PERF}"/>'
o+=f'<rect x="535" y="520" width="80" height="80" rx="10" fill="none" stroke="{PERF}" stroke-width="6" stroke-dasharray="14 10"/>'
o+=star(820,480,95)

panel('kano-model-what-to-build',o)
print('ok')
