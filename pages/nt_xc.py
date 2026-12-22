import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; GR="#c7d3df"
def ic(kind,x,y,s=1):
    if kind=='scientists': return group(x,y-14*s,SKIN[1],1.0*s)+flask(x+52*s,y-8*s,.38*s,G)
    if kind=='problem': return excl(x,y,34*s,P)
    if kind=='outcome': return acc(x,y,.55*s)
    if kind=='hypothesis': return ''.join(f'<rect x="{x-40*s:.0f}" y="{y-40*s+k*22*s:.0f}" width="{80*s:.0f}" height="{16*s:.0f}" rx="{4*s:.0f}" fill="{c}"/>' for k,c in enumerate((Y,BL,LG,PK)))
    if kind=='results': return ok(x-30*s,y,26*s)+bad(x+30*s,y,26*s)
    if kind=='people': return group(x,y-14*s,SKIN[0],1.0*s)
    if kind=='litmus': return ''.join(f'<g transform="rotate({-15+k*15} {x} {y+40*s:.0f})"><rect x="{x-9*s:.0f}" y="{y-40*s:.0f}" width="{18*s:.0f}" height="{80*s:.0f}" rx="{4*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{4*s:.1f}"/><rect x="{x-9*s:.0f}" y="{y-40*s:.0f}" width="{18*s:.0f}" height="{28*s:.0f}" rx="{4*s:.0f}" fill="{[R,G,PK][k]}"/></g>' for k in range(3))
    if kind=='trials': return f'<rect x="{x-38*s:.0f}" y="{y-32*s:.0f}" width="{76*s:.0f}" height="{66*s:.0f}" rx="{6*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.1f}"/><rect x="{x-38*s:.0f}" y="{y-32*s:.0f}" width="{76*s:.0f}" height="{16*s:.0f}" fill="{B}"/>'+''.join(f'<rect x="{x-28*s+(k%4)*16*s:.0f}" y="{y-8*s+(k//4)*16*s:.0f}" width="{10*s:.0f}" height="{10*s:.0f}" fill="{R if k==5 else GR}"/>' for k in range(8))
    return ''
grid=[['scientists','problem','outcome'],['hypothesis',None,'results'],['people','litmus','trials']]
def canvas(x0,y0,w,h,notes=False,s=1):
    cw,chh=w/3,h/3
    o=f'<g filter="url(#sh)"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{D}" stroke-width="{4*s:.1f}"/></g>'
    o+=f'<path d="M{x0+cw:.0f} {y0} V{y0+h} M{x0+2*cw:.0f} {y0} V{y0+h} M{x0} {y0+chh:.0f} H{x0+w} M{x0} {y0+2*chh:.0f} H{x0+w}" {st(3*s,D)}/>'
    for r,row in enumerate(grid):
        for c,k in enumerate(row):
            if k: o+=ic(k,x0+cw*c+cw*.5,y0+chh*r+chh*(.62 if r==2 and c==1 else .36),s)
            if k and notes and c!=1: o+=''.join(f'<rect x="{x0+cw*c+cw*.2+j*cw*.22:.0f}" y="{y0+chh*r+chh*.68:.0f}" width="{cw*.17:.0f}" height="{chh*.2:.0f}" rx="3" fill="{Y}"/>' for j in range(2 if (r+c)%2 else 3))
    o+=f'<rect x="{x0+cw*.82:.0f}" y="{y0+chh*.9:.0f}" width="{cw*1.36:.0f}" height="{chh*1.2:.0f}" rx="{40*s:.0f}" fill="#eef3f8" stroke="{D}" stroke-width="{4*s:.1f}"/>'
    o+=flask(x0+w/2,y0+h/2-44*s,.62*s,"#8a63c8")+f'<rect x="{x0+w/2-cw*.45:.0f}" y="{y0+h/2+34*s:.0f}" width="{cw*.9:.0f}" height="{24*s:.0f}" rx="{6*s:.0f}" fill="#fff" stroke="{D}" stroke-width="{3*s:.1f}"/>'
    return o
header('experiment-canvas-illustration', canvas(440,190,720,620,False,1.1))
panel('experiment-canvas-canvas', canvas(60,40,1080,720,True,1.3))
# hypothesis panel
o=''
for k,(c,kind) in enumerate(((Y,'target'),(BL,'gear'),(LG,'chart'),(PK,'heart'))):
    y=110+k*165
    o+=f'<g filter="url(#sh)"><rect x="260" y="{y}" width="680" height="130" rx="10" fill="{c}"/></g>'
    x=350; yc=y+65
    if kind=='target': o+=''.join(f'<circle cx="{x}" cy="{yc}" r="{r}" fill="{cc}"/>' for r,cc in ((48,P),(34,"#fff"),(20,P),(8,"#fff")))
    if kind=='gear': o+=gear(x,yc,44,B)
    if kind=='chart': o+=f'<path d="M{x-44} {yc+36} L{x-14} {yc} L{x+8} {yc+18} L{x+44} {yc-32}" {st(10,G)}/><path d="M{x+22} {yc-34} H{x+46} V{yc-10}" {st(10,G)}/>'
    if kind=='heart': o+=f'<path d="M{x} {yc+40} C{x-60} {yc} {x-36} {yc-50} {x} {yc-20} C{x+36} {yc-50} {x+60} {yc} {x} {yc+40}Z" fill="{R}"/>'
    o+=''.join(f'<rect x="{440}" y="{yc-30+j*36}" width="{[400,300][j]}" height="18" rx="9" fill="#ffffff99"/>' for j in range(2))
panel('experiment-canvas-hypothesis',o)
# decide panel
o=card(40,140,340,520)+card(430,140,340,520)+card(820,140,340,520)
o+=ok(210,300,70)+''.join(group(130+k*80,520,SKIN[k],0.9) for k in range(3))
o+=f'<path d="M600 250 A100 100 0 1 1 520 330" {st(14,Y)}/><path d="M500 300 L520 336 L556 316" {st(14,Y)}/>'+canvas(530,450,140,120,False,.18)
o+=bad(990,300,70)+canvas(920,450,140,120,False,.18)+f'<circle cx="1070" cy="455" r="26" fill="{G}"/><path d="M1070 441 V469 M1056 455 H1084" {st(7,"#fff")}/>'
panel('experiment-canvas-decide',o)
# stages for 8 sections
for k in ['problem','people','outcome','hypothesis','results','litmus','trials','scientists']:
    stage('experiment-canvas-s-'+k, ic(k,200,135,1.5))
print('ok')
