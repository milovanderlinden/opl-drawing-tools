import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def tgt(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{R}" stroke-width="{r*.14:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.58:.0f}" fill="none" stroke="{R}" stroke-width="{r*.14:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.2:.0f}" fill="{R}"/>'
def ruler(x,y,s=1): return f'<rect x="{x-60*s:.0f}" y="{y-18*s:.0f}" width="{120*s:.0f}" height="{36*s:.0f}" rx="{5*s:.0f}" fill="{Y}" transform="rotate(-20 {x} {y})"/>'+f'<g transform="rotate(-20 {x} {y})">'+''.join(f'<path d="M{x-50*s+k*14*s:.0f} {y-18*s:.0f} v{(14 if k%2==0 else 8)*s:.0f}" {st(3*s,B)}/>' for k in range(8))+'</g>'
def owner(x,y,s=1): return person(x,y-20*s,.8*s,SKIN[2])+ok(x+28*s,y+30*s,int(16*s))
def hill(x,y,s=1): return f'<path d="M{x-60*s:.0f} {y+30*s:.0f} Q{x} {y-50*s:.0f} {x+60*s:.0f} {y+30*s:.0f}Z" fill="{LG}"/>'+flag(x+4*s,y-46*s,.35*s,G)
def clock(x,y,s=1): return ptimer(x,y,int(40*s),.3)
ICONS=[('specific',lambda x,y,s: tgt(x,y,int(42*s))),('measurable',ruler),('assignable',owner),('realistic',lambda x,y,s: hill(x,y+6*s,.75*s)),('time',clock)]
COL=[R,Y,BL,LG,OR]
# header: stepping stones to a flag
o=f'<path d="M450 760 Q600 690 700 580 Q800 480 920 420 Q1040 370 1140 260" fill="none" stroke="#d8c3a0" stroke-width="36" stroke-linecap="round"/>'
pts=[(500,720),(640,610),(780,500),(920,420),(1060,330)]
for (n,f),(x,y),c in zip(ICONS,pts,COL):
    o+=f'<circle cx="{x}" cy="{y}" r="78" fill="#fff" stroke="{c}" stroke-width="9"/>'+f(x,y,1.3)
o+=flag(1150,210,1.0,G)
header('smart-goals-illustration',safe(o,1.0,800,500))
for (n,f),c in zip(ICONS,COL):
    stage('smart-goals-'+n,f'<circle cx="200" cy="130" r="95" fill="#fff" stroke="{c}" stroke-width="8"/>'+f(200,130,1.6))
# panel: refining a goal
o=''
stages=[('cloud',None),('specific',0),('measurable',1),('assignable',2),('realistic',3),('time',4)]
for k,(n,i) in enumerate(stages):
    x=110+k*196; y=400
    if i is None:
        o+=f'<g fill="#c7d3df"><circle cx="{x-24}" cy="{y}" r="34"/><circle cx="{x+10}" cy="{y-18}" r="40"/><circle cx="{x+40}" cy="{y+4}" r="30"/><rect x="{x-58}" y="{y}" width="128" height="34" rx="17"/></g>'+qmark(x+6,y+14,.6,"#fff")
    else:
        o+=f'<circle cx="{x}" cy="{y}" r="74" fill="#fff" stroke="{COL[i]}" stroke-width="8"/>'+ICONS[i][1](x,y,1.15)
    if k<5: o+=f'<path d="M{x+80} {y} H{x+114}" {st(7,B)}/><path d="M{x+100} {y-12} L{x+116} {y} L{x+100} {y+12}" {st(7,B)}/>'
    o+=''.join(f'<rect x="{x-60}" y="{y+110+j*24}" width="{[120,90,105][j] if j<=k//2 else 0}" height="12" rx="6" fill="#c7d3df"/>' for j in range(3))
panel('smart-goals-refine',o)
print('ok')
