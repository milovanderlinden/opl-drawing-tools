import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def wmap(x,y,w,h,s=1,bands=False):
    o=''
    if bands:
        for k,c in enumerate(('#fde2d8','#fdf0c8','#dff0d0','#d8ecf8')):
            o+=f'<rect x="{x+w*k/4:.0f}" y="{y}" width="{w/4:.0f}" height="{h}" fill="{c}"/>'
    o+=f'<path d="M{x} {y-10*s:.0f} V{y+h} H{x+w+10*s:.0f}" {st(6*s,B)}/>'
    o+=f'<path d="M{x-12*s:.0f} {y+4*s:.0f} L{x} {y-16*s:.0f} L{x+12*s:.0f} {y+4*s:.0f}" {st(6*s,B)}/><path d="M{x+w-4*s:.0f} {y+h-12*s:.0f} L{x+w+16*s:.0f} {y+h} L{x+w-4*s:.0f} {y+h+12*s:.0f}" {st(6*s,B)}/>'
    for k in (1,2,3): o+=f'<path d="M{x+w*k/4:.0f} {y} V{y+h}" stroke="#9aa7b5" stroke-width="{3*s:.0f}" stroke-dasharray="{10*s:.0f} {8*s:.0f}"/>'
    # nodes (fx,fy) in 0..1
    N={'u':(.45,.0),'n1':(.35,.22),'n2':(.62,.25),'c1':(.18,.48),'c2':(.5,.52),'c3':(.78,.5),'c4':(.4,.78),'c5':(.88,.82)}
    E=[('u','n1'),('u','n2'),('n1','c1'),('n1','c2'),('n2','c2'),('n2','c3'),('c2','c4'),('c3','c5'),('c4','c5'),('c1','c4')]
    P=lambda k:(x+N[k][0]*w, y+30*s+N[k][1]*(h-60*s))
    for a,b in E:
        (x1,y1),(x2,y2)=P(a),P(b); o+=f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" {st(4*s,B)}/>'
    cx,cy=P('c1'); o+=f'<path d="M{cx+20*s:.0f} {cy:.0f} H{cx+w*.22:.0f}" stroke="{R}" stroke-width="{5*s:.0f}" stroke-dasharray="{12*s:.0f} {8*s:.0f}"/><path d="M{cx+w*.22:.0f} {cy-12*s:.0f} L{cx+w*.22+18*s:.0f} {cy:.0f} L{cx+w*.22:.0f} {cy+12*s:.0f}Z" fill="{R}"/>'
    for k in N:
        px,py=P(k)
        if k=='u': o+=f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{34*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}"/>'+person(px,py-4*s,.55*s,SKIN[1])
        else: o+=f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{16*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}"/>'
    return o
header('wardley-mapping-illustration',wmap(450,220,700,580,1.0,True))
panel('wardley-mapping-map',wmap(120,90,960,620,1.2,True))
stage('wardley-mapping-users',person(160,150,1.1,SKIN[1])+person(240,160,1.0,SKIN[2]))
stage('wardley-mapping-needs',person(130,160,1.0,SKIN[0])+f'<g transform="translate(250 90)">'+speech(0,0,1.3)+'</g>'+f'<path d="M232 92 L268 92 M250 74 V110" {st(0,B)}/>')
stage('wardley-mapping-capabilities',gear(170,130,60,B,9)+gear(260,90,38,BL,8)+f'<path d="M210 200 L260 140" {st(0,B)}/>')
ev=''.join(f'<rect x="{60+k*70}" y="60" width="70" height="140" fill="{c}"/>' for k,c in enumerate(('#fde2d8','#fdf0c8','#dff0d0','#d8ecf8')))
ev+=f'<path d="M60 200 H350" {st(6,B)}/><path d="M340 190 L356 200 L340 210" {st(6,B)}/><circle cx="110" cy="130" r="16" fill="#fff" stroke="{B}" stroke-width="5"/><path d="M130 130 H230" stroke="{R}" stroke-width="5" stroke-dasharray="12 8"/><path d="M230 118 L250 130 L230 142Z" fill="{R}"/>'
stage('wardley-mapping-evolution',ev)
print('ok')
