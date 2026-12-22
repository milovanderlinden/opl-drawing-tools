import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
LANES=[("evidence","#ffe9a8"),("people",BL),("front","#cfe5b8"),("back","#f9d9c0"),("support","#e6dcf3")]
def icon(kind,x,y,s=1):
    if kind=='evidence': return phone(x,y,.45*s,B)
    if kind=='people': return person(x,y-18*s,.5*s,SKIN[2])
    if kind=='front': return f'<rect x="{x-24*s:.0f}" y="{y-18*s:.0f}" width="{48*s:.0f}" height="{32*s:.0f}" rx="{4*s:.0f}" fill="{B}"/><rect x="{x-6*s:.0f}" y="{y+14*s:.0f}" width="{12*s:.0f}" height="{8*s:.0f}" fill="{B}"/>'
    if kind=='back': return dbase(x,y,.6*s,B)
    if kind=='support': return f'<circle cx="{x}" cy="{y}" r="{20*s:.0f}" fill="none" stroke="{B}" stroke-width="{6*s:.0f}"/><path d="M{x-20*s:.0f} {y} v{12*s:.0f} M{x+20*s:.0f} {y} v{12*s:.0f}" {st(8*s,B)}/>'
def blueprint(x,y,w,lh,cols,s=1,icons=True,seed=3,hl=None):
    import random; random.seed(seed)
    o=''; lx=x+(70*s if icons else 0); cw=(x+w-lx)/cols
    for i,(k,c) in enumerate(LANES):
        yy=y+i*lh
        o+=f'<rect x="{x}" y="{yy:.0f}" width="{w}" height="{lh-6*s:.0f}" rx="{8*s:.0f}" fill="{c}" opacity=".7"/>'
        if icons: o+=icon(k,x+35*s,yy+lh/2-3*s,s)
    if hl is not None: o+=f'<rect x="{lx+hl*cw-4*s:.0f}" y="{y-8*s:.0f}" width="{cw:.0f}" height="{5*lh+10*s:.0f}" rx="{10*s:.0f}" fill="none" stroke="{R}" stroke-width="{5*s:.0f}"/>'
    # lines between lanes 1|2 (interaction solid), 2|3 visibility dashed, 3|4 internal dotted
    for i,dash in ((2,'none'),(3,f'{14*s:.0f} {10*s:.0f}'),(4,f'{3*s:.0f} {9*s:.0f}')):
        yy=y+i*lh-3*s
        o+=f'<path d="M{x} {yy:.0f} H{x+w}" stroke="{B}" stroke-width="{4*s:.0f}" stroke-dasharray="{dash}" stroke-linecap="round"/>'
    boxes={}
    for j in range(cols):
        for i in range(5):
            if i==1 or random.random()<.6:
                bx=lx+j*cw+cw*.15; by=y+i*lh+lh*.18
                o+=f'<rect x="{bx:.0f}" y="{by:.0f}" width="{cw*.7:.0f}" height="{lh*.5:.0f}" rx="{5*s:.0f}" fill="#fff"/>'
                boxes[(i,j)]=(bx+cw*.35,by+lh*.25)
    for (i,j),(cx,cy) in boxes.items():
        if (i+1,j) in boxes and random.random()<.7:
            o+=f'<path d="M{cx:.0f} {cy+lh*.25:.0f} V{y+(i+1)*lh+lh*.18:.0f}" {st(3*s,B)}/>'
        if i==1 and (1,j+1) in boxes:
            o+=f'<path d="M{cx+cw*.35:.0f} {cy:.0f} H{cx+cw*.65:.0f}" {st(3*s,B)}/>'
    return o
o=blueprint(430,220,740,112,5,1.0,True,5)
header('service-blueprint-illustration',safe(o,1.0,800,500))
panel('service-blueprint-anatomy',blueprint(60,80,1080,128,6,1.6,True,8))
# emotion & insights panel
def insights():
    o=blueprint(60,300,1080,88,6,1.1,True,8)
    pts=[(170,170),(320,110),(480,220),(640,250),(800,140),(960,120),(1110,90)]
    o+=f'<rect x="60" y="60" width="1080" height="220" rx="12" fill="#f4f7fa"/>'
    o+=f'<path d="M'+' L'.join(f'{x} {y}' for x,y in pts)+f'" {st(6,R)}/>'
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="10" fill="{R}"/>' for x,y in pts)
    o+=excl(640,210,22,P).replace('','')+f'<circle cx="960" cy="80" r="22" fill="{BL}"/>'+f'<path d="M952 80 h16 M960 72 v16" {st(4,"#fff")}/>'
    o+=f'<rect x="125" y="580" width="45" height="45" rx="6" fill="{PK}"/>' if False else ''
    return o
panel('service-blueprint-layers',insights())
# stages
stage('service-blueprint-tape',f'<rect x="60" y="20" width="280" height="220" rx="10" fill="#fff"/>'+''.join(f'<path d="M60 {50+k*42} H340" stroke="{OR}" stroke-width="{10 if k%2==0 else 4}" opacity=".8"/>' for k in range(5))+f'<circle cx="355" cy="200" r="26" fill="none" stroke="{OR}" stroke-width="12"/>')
def theater():
    o=f'<rect x="50" y="20" width="300" height="210" rx="10" fill="#7a2b3a"/><rect x="80" y="40" width="240" height="150" fill="#f6e7c8"/>'
    o+=f'<path d="M80 40 Q110 120 90 190 H80Z M320 40 Q290 120 310 190 H320Z" fill="#b83a4f"/>'
    o+=person(170,120,.55,SKIN[2])+phone(230,140,.25,B)+f'<rect x="60" y="190" width="280" height="20" fill="#5a1f2a"/>'
    return o
stage('service-blueprint-theater',theater())
stage('service-blueprint-slice',blueprint(40,20,320,44,4,.45,False,2,hl=1))
stage('service-blueprint-poster',f'<rect x="70" y="30" width="260" height="190" rx="8" fill="{B}"/>'+blueprint(85,45,230,32,4,.35,False,4)+f'<path d="M180 30 V10 H220 V30" {st(4,"#9aa9b8")}/>')
print('ok')
