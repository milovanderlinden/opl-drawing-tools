import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def vcard(x,y,s,c,dots,rot=0):
    o=f'<g transform="rotate({rot} {x} {y})"><rect x="{x-30*s:.0f}" y="{y-42*s:.0f}" width="{60*s:.0f}" height="{84*s:.0f}" rx="{6*s:.0f}" fill="#fff" stroke="{c}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'
    for k in range(dots):
        o+=f'<circle cx="{x-12*s+(k%2)*24*s:.0f}" cy="{y-22*s+(k//2)*22*s:.0f}" r="{7*s:.0f}" fill="{c}"/>'
    return o+'</g>'
def arm_card(x,y,s,c,dots,skin):
    return person(x,y,s,skin)+f'<path d="M{x+24*s:.0f} {y+44*s:.0f} L{x+40*s:.0f} {y-20*s:.0f}" {st(12*s,skin)}/>'+vcard(x+44*s,y-60*s,.8*s,c,dots)
# header: story on screen, team holding up cards, hidden original under a sticky note
o=f'<rect x="600" y="180" width="400" height="250" rx="16" fill="{B}" filter="url(#sh)"/><rect x="618" y="198" width="364" height="214" rx="8" fill="#eef2f6"/>'
o+=f'<rect x="640" y="220" width="200" height="170" rx="8" fill="#fff"/><rect x="640" y="220" width="200" height="26" rx="8" fill="{Y}"/>'+''.join(f'<rect x="656" y="{266+k*26}" width="{[150,110,130,90][k]}" height="10" rx="5" fill="#9aa7b5"/>' for k in range(4))
o+=note(860,250,100,90,Y,4,0)
o+=arm_card(500,640,1.4,BL,3,SKIN[0])+arm_card(700,690,1.2,BL,2,SKIN[2])+arm_card(880,690,1.2,BL,2,SKIN[3])+arm_card(1060,640,1.4,BL,3,SKIN[1])
header('story-repointing-illustration',safe(o,0.95,800,480))
# stages
s1=f'<rect x="90" y="40" width="220" height="170" rx="10" fill="#fff" filter="url(#sh)"/>'+''.join(f'<rect x="110" y="{70+k*40}" width="100" height="14" rx="7" fill="#9aa7b5"/>' for k in range(3))+note(230,56,60,46,Y,-5,0)+note(230,96,60,46,Y,4,0)+note(230,136,60,46,Y,-3,0)
s2=f'<rect x="70" y="30" width="260" height="170" rx="12" fill="{B}"/><rect x="84" y="44" width="232" height="142" rx="6" fill="#eef2f6"/>'+''.join(f'<rect x="104" y="{64+k*26}" width="{[180,140,160,120][k]}" height="10" rx="5" fill="#9aa7b5"/>' for k in range(4))+f'<rect x="180" y="200" width="40" height="30" fill="#3f5f80"/>'
s3=vcard(120,130,1.3,BL,2,-8)+vcard(200,120,1.3,BL,3,0)+vcard(280,130,1.3,BL,2,8)
s4=f'<path d="M80 210 H320" {st(6,B)}/><rect x="120" y="70" width="60" height="140" rx="6" fill="#c7d3df"/><rect x="220" y="120" width="60" height="90" rx="6" fill="{BL}"/><path d="M300 70 V120" {st(6,R)}/><path d="M290 80 L300 66 L310 80 M290 110 L300 124 L310 110" {st(6,R)}/>'
s5=group(200,110,SKIN[1],1.5)+speech(110,60,.8,"#fff",B)+qmark(110,60,.35,R)
s6=f'<path d="M70 210 H330 M70 210 V40" {st(6,B)}/><path d="M70 125 H330" stroke="#c7d3df" stroke-width="4" stroke-dasharray="10 8"/><polyline points="90,60 140,180 190,90 240,150 290,115 320,128" {st(6,R)}/>'
for n,b in (('hide',s1),('read',s2),('vote',s3),('compare',s4),('discuss',s5),('track',s6)): stage('story-repointing-'+n,b)
print('ok')

# The tracker: the Sprint Estimation Accuracy Tracker with the numbers of sprints 16, 17 and 18 (allowed_text), as a
# table in vector (2026-12-28).
SPR=[("Sprint 16",[(1,1.8,3,1.2),(2,2,2,0),(3,1,1,0),(4,1,1,0),(5,1.2,2,0.8),(6,1.8,2,0.2),(7,2,2,0)],(10.8,13,2.2)),
     ("Sprint 17",[(1,1.6,1,-0.6),(2,1.4,1,-0.4),(3,2.2,3,0.8),(4,1.4,1,-0.4),(5,1.6,1,-0.6),(6,1.2,1,-0.2)],(9.4,8,-1.4)),
     ("Sprint 18",[(2,2.3,2,-0.3),(3,2.6,2,-0.6),(4,1.8,1,-0.8),(5,1.2,1,-0.2),(6,1,1,0),(7,1.2,1,-0.2),(8,1.6,1,-0.6),(9,1.2,1,-0.2)],(12.9,10,-2.9))]
CW_=[70,180,170,180]; SW=sum(CW_); RH=30; X0=40; Y0=40
fmt=lambda v: f"{v:g}"
o=card(X0-10,Y0-10,3*SW+20,12*RH+20,rx=10)+allowed_text(X0+1.5*SW,Y0+21,"Sprint Estimation Accuracy Tracker",17,B,True)
for s,(name,rows,tot) in enumerate(SPR):
    x=X0+s*SW
    o+=allowed_text(x+SW/2,Y0+RH+21,name,16,B,True)
    cx=x
    for c,(h,w) in enumerate(zip(("Story #","Reviewed Estimation","Original Estimation","Accuracy Differential"),CW_)):
        o+=f'<rect x="{cx}" y="{Y0+2*RH}" width="{w}" height="{RH}" fill="#eef1f5"/>'+allowed_text(cx+w/2,Y0+2*RH+20,h,13.5,B,True); cx+=w
    for r,row in enumerate(rows+[("Total",)+tot]):
        y=Y0+(3+r)*RH; cx=x
        for c,(v,w) in enumerate(zip(row,CW_)):
            o+=allowed_text(cx+w/2,y+20,v if isinstance(v,str) else fmt(v),14,B,c==0 or r==len(rows)); cx+=w
        o+=f'<path d="M{x} {y+RH} H{x+SW}" stroke="#c7d3df" stroke-width="1.5"/>'
    cx=x
    for w in CW_[:-1]: cx+=w; o+=f'<path d="M{cx} {Y0+2*RH} V{Y0+12*RH}" stroke="#c7d3df" stroke-width="1.5"/>'
    if s: o+=f'<path d="M{x} {Y0+RH} V{Y0+12*RH}" stroke="{B}" stroke-width="3"/>'
panel('story-repointing-tracker',o,3*SW+80,12*RH+80)
