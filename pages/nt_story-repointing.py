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
