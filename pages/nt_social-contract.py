import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
NC=[OR,BL,LG,PK,Y,P]
def sig(x,y,s=1,c=B): return f'<path d="M{x} {y} q{8*s:.0f} {-18*s:.0f} {16*s:.0f} 0 t{16*s:.0f} 0 t{16*s:.0f} 0 q{6*s:.0f} {-12*s:.0f} {14*s:.0f} {-4*s:.0f}" {st(3.5*s,c)}/>'
def poster(x,y,w,h,n=6,sigs=5):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff"/></g><rect x="{x}" y="{y}" width="{w}" height="{h*.1:.0f}" rx="10" fill="{B}"/><rect x="{x}" y="{y+h*.06:.0f}" width="{w}" height="{h*.04:.0f}" fill="{B}"/>'
    nw=w*.34; nh=h*.17
    for k in range(n):
        cx=x+w*(.1 if k%2==0 else .56); cy=y+h*(.16+(k//2)*.22)
        o+=note(cx,cy,nw,nh,NC[k%6],[-3,2,3,-2,-1,3][k],2)
    for k in range(sigs):
        o+=sig(x+w*(.1+(k%3)*.3),y+h*(.88+(k//3)*.06-.04),w/360,[B,R,P,G,BL][k])
    return o
# header
o=poster(620,190,360,520)
o+=group(500,640,SKIN[1],1.5)+group(1100,640,SKIN[3],1.5)+marker(1020,520,1.0,30)
header('social-contract-illustration',safe(o,1.0,800,500))
# stages
s1=person(150,100,1.3,SKIN[2])+note(220,70,110,90,Y,4,3)+note(240,150,90,70,LG,-3,2)
s2=''.join(note(110+(k%3)*66,60+(k//3)*62,58,50,NC[[0,0,1,3,3,1][k]],[3,-2,4,-3,2,-4][k],2) for k in range(6))
s2=note(70,60,70,56,OR,-3,2)+note(80,130,70,56,OR,4,2)+note(165,60,70,56,BL,3,2)+note(175,130,70,56,BL,-2,2)+note(260,60,70,56,PK,-4,2)+note(265,130,70,56,PK,3,2)
s2+=''.join(f'<rect x="{x-10}" y="48" width="{94}" height="152" rx="14" fill="none" stroke="{B}" stroke-width="4" stroke-dasharray="10 8"/>' for x in (68,160,255))
s3=f'<rect x="80" y="40" width="240" height="180" rx="10" fill="#fff" filter="url(#sh)"/>'+sig(110,120,2.2,B)+sig(110,180,1.6,R)+marker(270,190,1.0,35)
s4=f'<rect x="40" y="200" width="320" height="16" fill="#c7d3df"/>'+poster(140,30,120,165,4,3)+person(70,140,.8,SKIN[0])+person(330,140,.8,SKIN[3])
s5=poster(130,40,140,180,4,3)+f'<path d="M300 70 A70 70 0 1 1 290 210" {st(8,G)}/><path d="M276 196 L292 212 L272 228" {st(8,G)}/>'
for n,b in (('write',s1),('group',s2),('sign',s3),('display',s4),('revisit',s5)): stage('social-contract-'+n,b)
# panel: remote session
o=f'<rect x="120" y="110" width="960" height="560" rx="24" fill="{B}" filter="url(#sh)"/><rect x="144" y="134" width="912" height="512" rx="12" fill="#eef2f6"/>'
o+=poster(420,160,360,460,6,5)
for k in range(4):
    x=180+(k%2)*0; y=170+k*115
    o+=f'<rect x="170" y="{y}" width="200" height="100" rx="10" fill="#c7d3df"/>'+person(270,y+38,.7,SKIN[k])
for k in range(4):
    y=170+k*115
    o+=f'<rect x="830" y="{y}" width="200" height="100" rx="10" fill="#c7d3df"/>'+person(930,y+38,.7,SKIN[3-k])
o+=f'<rect x="520" y="690" width="160" height="30" rx="8" fill="#3f5f80"/>'
panel('social-contract-remote',o)
print('ok')
