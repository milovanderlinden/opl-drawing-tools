import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"
def sw(x,y,s=1,on=True):
    c=G if on else "#9aa7b5"
    return f'<g filter="url(#sh)"><rect x="{x-80*s:.0f}" y="{y-40*s:.0f}" width="{160*s:.0f}" height="{80*s:.0f}" rx="{40*s:.0f}" fill="{c}"/></g><circle cx="{x+(40 if on else -40)*s:.0f}" cy="{y}" r="{32*s:.0f}" fill="#fff"/>'
def cloud(x,y,s=1,c=BL): return f'<path d="M{x-70*s:.0f} {y+30*s:.0f} Q{x-100*s:.0f} {y+30*s:.0f} {x-95*s:.0f} {y:.0f} Q{x-90*s:.0f} {y-30*s:.0f} {x-55*s:.0f} {y-25*s:.0f} Q{x-40*s:.0f} {y-65*s:.0f} {x:.0f} {y-60*s:.0f} Q{x+40*s:.0f} {y-60*s:.0f} {x+50*s:.0f} {y-25*s:.0f} Q{x+95*s:.0f} {y-25*s:.0f} {x+95*s:.0f} {y+5*s:.0f} Q{x+95*s:.0f} {y+30*s:.0f} {x+65*s:.0f} {y+30*s:.0f}Z" fill="{c}"/>'
# header: a path that splits, switch decides
o=f'<path d="M450 500 H640" {st(22,B)}/>'
o+=f'<path d="M640 500 C720 500 720 330 820 330 H1150" {st(22,G)}/>'
o+=f'<path d="M640 500 C720 500 720 670 820 670 H1150" stroke="#c7d3df" stroke-width="22" fill="none" stroke-linecap="round" stroke-dasharray="2 40"/>'
o+=sw(640,500,1.25,True)
o+=f'<circle cx="1110" cy="330" r="46" fill="{Y}"/>'+spark_s if False else ''
o+=f'<path d="M640 500 C720 500 720 330 820 330 H1150" {st(22,G)}/>'
o+=f'<path d="M640 500 C720 500 720 670 820 670 H1150" stroke="{GR}" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="20 22"/>'
o+=sw(640,500,1.25,True)
o+=f'<g filter="url(#sh)"><circle cx="1090" cy="330" r="62" fill="#fff"/></g>'+f'<path d="M1090 290 L1100 320 L1130 322 L1106 340 L1115 370 L1090 352 L1065 370 L1074 340 L1050 322 L1080 320Z" fill="{Y}"/>'
o+=f'<g filter="url(#sh)"><circle cx="1090" cy="670" r="62" fill="#fff"/></g>'+f'<rect x="1060" y="645" width="60" height="50" rx="8" fill="{GR}"/>'
header('feature-toggles-illustration',o)
# how it works: config switch -> app greeting
o=f'<g filter="url(#sh)"><rect x="80" y="220" width="300" height="360" rx="16" fill="#fff" stroke="{B}" stroke-width="6"/></g>'+''.join(f'<rect x="120" y="{270+k*60}" width="{[200,140,180,120][k]}" height="22" rx="11" fill="{GR}"/>' for k in range(4))+sw(230,520,.7,True)
o+=arrow(400,400,520,400,R,9)
o+=f'<g filter="url(#sh)"><rect x="560" y="160" width="560" height="480" rx="24" fill="{B}"/></g><rect x="585" y="185" width="510" height="430" rx="10" fill="#fff"/>'
o+=f'<rect x="620" y="220" width="440" height="110" rx="14" fill="{Y}"/>'+f'<path d="M680 245 L690 275 L720 277 L696 295 L705 325 L680 307 L655 325 L664 295 L640 277 L670 275Z" fill="{R}"/>'+''.join(f'<rect x="750" y="{250+k*36}" width="{[260,180][k]}" height="20" rx="10" fill="#ffffffaa"/>' for k in range(2))
o+=''.join(f'<rect x="620" y="{370+k*60}" width="{[440,360,400][k]}" height="30" rx="8" fill="#eef1f5"/>' for k in range(3))
panel('feature-toggles-config',o)
# four kinds: axes with blobs
o=f'<path d="M150 700 H1130 M150 700 V80" {st(7,D)}/><path d="M1110 686 L1132 700 L1110 714 M136 100 L150 78 L164 100" {st(7,D)}/>'
blobs=[(380,560,200,110,'release'),(620,250,120,190,'ops'),(950,170,120,90,'perm'),(950,480,110,110,'exp')]
for x,y,rx,ry,k in blobs:
    o+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{G}" opacity=".12" stroke="{G}" stroke-width="6" stroke-dasharray="16 12"/>'
    if k=='release': o+=f'<circle cx="{x}" cy="{y}" r="56" fill="{R}"/>'+rocket(x,y+8,.9)
    if k=='ops': o+=gear(x,y,56,B)
    if k=='perm': o+=lock(x,y,1.3,B)
    if k=='exp': o+=flask(x,y-40,.7,G)
o+=''.join(f'<circle cx="{150+k*320}" cy="760" r="12" fill="{GR}"/>' for k in range(1,4))
panel('feature-toggles-kinds',o)
# deploy vs release
o=f'<path d="M80 420 H1130" {st(8,GR)}/><path d="M1110 405 L1132 420 L1110 435" {st(8,GR)}/>'
o+=f'<circle cx="200" cy="420" r="70" fill="{R}"/>'+rocket(200,428,1.0)+sw(200,580,.55,False)
for k,(x,grp) in enumerate(((520,1),(780,2),(1030,4))):
    o+=sw(x,580,.55,True)+f'<circle cx="{x}" cy="420" r="22" fill="#fff" stroke="{G}" stroke-width="8"/>'
    o+=''.join(person(x-(grp-1)*28+j*56,210,.75,SKIN[j%len(SKIN)]) for j in range(grp))
panel('feature-toggles-release',o)
# stages for uses
stage('feature-toggles-canary', group(160,100,SKIN[0],1.0)+person(280,100,.9,"#ffd166")+sw(220,210,.35,True))
stage('feature-toggles-dark', f'<circle cx="200" cy="130" r="70" fill="{B}"/>'+f'<path d="M225 85 A55 55 0 1 0 225 175 A45 45 0 1 1 225 85Z" fill="#ffd166"/>')
stage('feature-toggles-ab', f'<rect x="90" y="60" width="100" height="140" rx="12" fill="{B}"/><rect x="210" y="60" width="100" height="140" rx="12" fill="{R}"/>'+f'<circle cx="140" cy="130" r="26" fill="#fff"/><path d="M234 104 L286 156 M286 104 L234 156" {st(10,"#fff")}/>')
stage('feature-toggles-kill', f'<circle cx="200" cy="130" r="70" fill="{P}"/><path d="M200 80 V130" {st(14,"#fff")}/><path d="M170 95 A45 45 0 1 0 230 95" {st(14,"#fff")}/>')
stage('feature-toggles-migrate', dbase(130,130,1.0,"#9aa7b5")+arrow(175,130,235,130,R,7)+dbase(280,130,1.0,B))
stage('feature-toggles-trunk', f'<path d="M50 130 H350" {st(12,B)}/>'+''.join(f'<path d="M{x} 130 Q{x+20} 80 {x+50} 80 Q{x+80} 80 {x+90} 130" {st(6,G)}/>' for x in (80,200))+''.join(f'<circle cx="{x}" cy="130" r="14" fill="#fff" stroke="{B}" stroke-width="6"/>' for x in (80,170,200,290)))
print('ok')
