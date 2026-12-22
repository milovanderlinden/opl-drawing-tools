import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#1f2d3d"; CUR="#6b7a8c"; PKC="#ee8fbb"; SKY="#c8ecfa"
def face(x,y,r,mood):
    # mood -1..1: frown..smile
    o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{Y}" stroke="#d9a400" stroke-width="{max(2,r*.08):.0f}"/>'
    o+=f'<circle cx="{x-r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.11:.0f}" fill="{D}"/><circle cx="{x+r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.11:.0f}" fill="{D}"/>'
    my=y+r*.35; c=my+mood*r*.35
    o+=f'<path d="M{x-r*.42:.0f} {my-mood*r*.05:.0f} Q{x} {c:.0f} {x+r*.42:.0f} {my-mood*r*.05:.0f}" {st(max(3,r*.1),D)}/>'
    return o
def smooth(pts):
    d=f'M{pts[0][0]} {pts[0][1]}'
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        mx=(x0+x1)/2; d+=f' C{mx:.0f} {y0} {mx:.0f} {y1} {x1} {y1}'
    return d
def yn(x,y,s=1): return f'<g filter="url(#sh)"><rect x="{x-22*s:.0f}" y="{y-22*s:.0f}" width="{44*s:.0f}" height="{44*s:.0f}" rx="3" fill="#fff6a8"/></g>'
def lock(x,y,s=1): return f'<rect x="{x-24*s:.0f}" y="{y-6*s:.0f}" width="{48*s:.0f}" height="{40*s:.0f}" rx="{6*s:.0f}" fill="{D}"/><path d="M{x-14*s:.0f} {y-6*s:.0f} V{y-18*s:.0f} A{14*s:.0f} {14*s:.0f} 0 0 1 {x+14*s:.0f} {y-18*s:.0f} V{y-6*s:.0f}" fill="none" stroke="{D}" stroke-width="{7*s:.0f}"/>'
def film(x,y,s=1): return f'<rect x="{x-32*s:.0f}" y="{y-24*s:.0f}" width="{64*s:.0f}" height="{48*s:.0f}" rx="{6*s:.0f}" fill="{D}"/>'+''.join(f'<rect x="{x+dx*s-4*s:.0f}" y="{y+dy*s-4*s:.0f}" width="{8*s:.0f}" height="{8*s:.0f}" fill="#fff"/>' for dx in (-22,-8,8,22) for dy in (-16,16))+f'<path d="M{x-8*s:.0f} {y-8*s:.0f} L{x+10*s:.0f} {y} L{x-8*s:.0f} {y+8*s:.0f}Z" fill="#fff"/>'
def cardi(x,y,s=1): return f'<rect x="{x-34*s:.0f}" y="{y-22*s:.0f}" width="{68*s:.0f}" height="{44*s:.0f}" rx="{6*s:.0f}" fill="{D}"/><rect x="{x-34*s:.0f}" y="{y-10*s:.0f}" width="{68*s:.0f}" height="{8*s:.0f}" fill="#fff"/><rect x="{x-24*s:.0f}" y="{y+8*s:.0f}" width="{20*s:.0f}" height="{6*s:.0f}" fill="#fff"/>'
def phonet(x,y,s=1): return f'<rect x="{x-20*s:.0f}" y="{y-34*s:.0f}" width="{40*s:.0f}" height="{68*s:.0f}" rx="{7*s:.0f}" fill="{D}"/><rect x="{x-13*s:.0f}" y="{y-24*s:.0f}" width="{26*s:.0f}" height="{40*s:.0f}" rx="3" fill="#fff"/>'+''.join(f'<rect x="{x-9*s+k*5*s:.0f}" y="{y-14*s:.0f}" width="{3*s:.0f}" height="{20*s:.0f}" fill="{D}"/>' for k in range(4))
ICONS=(lock,film,cardi,phonet)

def journey(x,y,w,h,s=1,notes=True):
    # actions row + emotion band with curve
    cw=(w-120*s)/4; o=''
    ah=110*s
    o+=f'<rect x="{x}" y="{y}" width="{110*s:.0f}" height="{ah:.0f}" rx="{8*s:.0f}" fill="{PKC}"/>'
    o+=f'<rect x="{x}" y="{y+ah+16*s:.0f}" width="{110*s:.0f}" height="{h-ah-16*s:.0f}" rx="{8*s:.0f}" fill="#7fd3f2"/>'
    bt=y+ah+16*s; bh=h-ah-16*s
    o+=face(x+55*s,bt+bh*.2,26*s,1)+face(x+55*s,bt+bh*.8,26*s,-1)
    for k in range(4):
        cx=x+120*s+k*cw
        o+=f'<rect x="{cx:.0f}" y="{y}" width="{cw-10*s:.0f}" height="{ah:.0f}" rx="{8*s:.0f}" fill="{PKC}"/><rect x="{cx+12*s:.0f}" y="{y+12*s:.0f}" width="{cw-34*s:.0f}" height="{ah-24*s:.0f}" rx="{5*s:.0f}" fill="#fbd3e6"/>'
        o+=ICONS[k](cx+(cw-10*s)/2,y+ah/2,1.0*s)
        o+=f'<rect x="{cx:.0f}" y="{bt:.0f}" width="{cw-10*s:.0f}" height="{bh:.0f}" rx="{8*s:.0f}" fill="{SKY}"/>'
    o+=f'<path d="M{x+120*s:.0f} {bt+bh/2:.0f} H{x+w:.0f}" stroke="#fff" stroke-width="{5*s:.0f}" stroke-dasharray="{18*s:.0f} {14*s:.0f}"/>'
    lv=[.15,.55,.75,.3,.85,.45]  # 0 top (happy) .. 1 bottom (sad)
    xs=[x+120*s+cw*f for f in (.35,1.1,1.6,2.45,2.95,3.6)]
    pts=[(round(px),round(bt+bh*.1+bh*.8*l)) for px,l in zip(xs,lv)]
    o+=f'<path d="{smooth(pts)}" fill="none" stroke="{CUR}" stroke-width="{9*s:.0f}" stroke-linecap="round"/>'
    if notes:
        for (px,py),l in zip(pts,lv): o+=yn(px,py,s*.9)+face(px,py-38*s,15*s,1-2*l)
    return o

# header: the curve with faces, bold
o=f'<g filter="url(#sh)"><rect x="430" y="250" width="740" height="500" rx="18" fill="{SKY}"/></g>'
o+=f'<path d="M450 500 H1150" stroke="#fff" stroke-width="8" stroke-dasharray="26 20"/>'
lv=[.15,.6,.8,.25,.85,.4]; xs=[490,610,730,850,970,1110]
pts=[(x,round(290+420*l)) for x,l in zip(xs,lv)]
o+=f'<path d="{smooth(pts)}" fill="none" stroke="{CUR}" stroke-width="14" stroke-linecap="round"/>'
for (px,py),l in zip(pts,lv): o+=face(px,py,34,1-2*l)
header('emotional-journey-illustration',o)

# panel: actions + emotional curve (the cinema example)
panel('emotional-journey-cinema', journey(40,140,1120,560,1.0))

# panel: full user journey map
o=''
# persona, scenario, goal
o+=face(90,120,42,1)+f'<rect x="40" y="190" width="100" height="70" rx="4" fill="#7fd6c8"/><rect x="40" y="290" width="100" height="70" rx="4" fill="#7fd6c8"/>'
rows=(("#7fd6c8",None),(PKC,None),(None,None),("#f17d8f",None),(G,None))
y0=40; rh=135
for r,(c,_) in enumerate(rows):
    yy=y0+r*(rh+20)
    if r==2:
        o+=journey(180,yy-140,990,rh+160,.0001,False) if False else ''
        o+=f'<rect x="180" y="{yy}" width="150" height="{rh}" rx="8" fill="#7fd3f2"/>'
        for k in range(4): o+=f'<rect x="{345+k*207}" y="{yy}" width="197" height="{rh}" rx="8" fill="{SKY}"/>'
        lv=[.2,.6,.8,.3,.85,.45]; xs=[400,560,640,800,880,1080]
        pts=[(x,round(yy+15+(rh-30)*l)) for x,l in zip(xs,lv)]
        o+=f'<path d="{smooth(pts)}" fill="none" stroke="{CUR}" stroke-width="8" stroke-linecap="round"/>'
        for (px,py),l in zip(pts,lv): o+=face(px,py,13,1-2*l)
        o+=face(255,yy+35,22,1)+face(255,yy+rh-35,22,-1)
        continue
    o+=f'<rect x="180" y="{yy}" width="150" height="{rh}" rx="8" fill="{c}"/>'
    for k in range(4):
        empty=(r==3 and k in (0,3)) or (r==4 and k==0)
        o+=f'<rect x="{345+k*207}" y="{yy}" width="197" height="{rh}" rx="8" fill="{c}"/>'
        o+=f'<rect x="{360+k*207}" y="{yy+15}" width="167" height="{rh-30}" rx="5" fill="#fff" opacity="{1 if r==0 or empty else .55}"/>'
        if r==0: o+=f'<rect x="{385+k*207}" y="{yy+32}" width="117" height="{rh-64}" rx="4" fill="none" stroke="#c7d3df" stroke-width="5"/>'
        if r==1: o+=ICONS[k](443+k*207,yy+rh/2,1.0)
        if r==3 and not empty: o+=f'<path d="M{443+k*207-18} {yy+rh/2-18} L{443+k*207+18} {yy+rh/2+18} M{443+k*207+18} {yy+rh/2-18} L{443+k*207-18} {yy+rh/2+18}" {st(9,"#c2410c")}/>'
        if r==4 and not empty: o+=circ_idea('bulb',443+k*207,yy+rh/2,30,"#3d7a12",6) if False else f'<circle cx="{443+k*207}" cy="{yy+rh/2-6}" r="24" fill="{Y}" stroke="{D}" stroke-width="5"/><rect x="{443+k*207-11}" y="{yy+rh/2+16}" width="22" height="14" rx="3" fill="{D}"/>'
panel('emotional-journey-map',o)

# panel: service blueprint with three actors
o=f'<rect x="60" y="120" width="1080" height="560" rx="18" fill="{SKY}"/>'
for yy in (200,400,600): o+=f'<path d="M200 {yy} H1110" stroke="#fff" stroke-width="10" stroke-dasharray="40 30"/>'
o+=face(130,200,40,1)+face(130,600,40,-1)
lines=((PKC,[230,380,470,330]),("#f7a35c",[360,450,320,220]),("#9b97cc",[480,330,300,560]))
for c,ys in lines:
    pts=list(zip((280,560,840,1060),ys))
    o+=f'<polyline points="{" ".join(f"{a},{b}" for a,b in pts)}" fill="none" stroke="{c}" stroke-width="12" stroke-linejoin="round"/>'
    for a,b in pts: o+=f'<circle cx="{a}" cy="{b}" r="18" fill="#fff" stroke="{c}" stroke-width="9"/>'
o+=speech(560,520,1.2,"#f7a35c","#f7a35c")+speech(860,220,1.2,"#9b97cc","#9b97cc")
for k,c in enumerate((PKC,"#f7a35c","#9b97cc")): o+=person(300+k*300,730,.0001,c) if False else f'<rect x="{240+k*260}" y="710" width="220" height="40" rx="20" fill="{c}"/>'
panel('emotional-journey-blueprint',o)

# stages
stage('emotional-journey-define', f'<circle cx="200" cy="130" r="80" fill="#fff" stroke="{B}" stroke-width="12"/><circle cx="200" cy="130" r="46" fill="none" stroke="{B}" stroke-width="12"/><circle cx="200" cy="130" r="14" fill="{R}"/>')
stage('emotional-journey-research', f'<g filter="url(#sh)"><rect x="110" y="40" width="180" height="180" rx="10" fill="#fff"/></g>'+face(200,105,40,1)+f'<rect x="145" y="165" width="110" height="12" rx="6" fill="#9aa7b5"/><rect x="160" y="187" width="80" height="10" rx="5" fill="#c7d3df"/>')
stage('emotional-journey-personas', ''.join(f'<g filter="url(#sh)"><rect x="{70+k*140}" y="50" width="120" height="160" rx="10" fill="#fff"/></g>'+face(130+k*140,110,32,1 if k==0 else .3)+f'<path d="M{100+k*140} 185 Q{130+k*140} {150 if k==0 else 200} {160+k*140} 185" {st(6,[PKC,"#9b97cc"][k])}/>' for k in range(2)))
stage('emotional-journey-actions', ''.join(f'<rect x="{45+k*80}" y="80" width="70" height="70" rx="6" fill="{PKC}"/>'+ICONS[k](80+k*80,115,.7) for k in range(4))+arrow(45,190,355,190,R,7))
stage('emotional-journey-curve', f'<path d="{smooth([(60,70),(150,160),(240,90),(340,190)])}" fill="none" stroke="{CUR}" stroke-width="10" stroke-linecap="round"/>'+face(60,70,22,1)+face(150,160,22,-.6)+face(240,90,22,.8)+face(340,190,22,-1))
stage('emotional-journey-analyse', f'<path d="{smooth([(60,70),(160,180),(260,90),(350,120)])}" fill="none" stroke="{CUR}" stroke-width="10" stroke-linecap="round"/>'+mag(180,165,34,B)+f'<circle cx="160" cy="180" r="10" fill="{R}"/>')
print('ok')
