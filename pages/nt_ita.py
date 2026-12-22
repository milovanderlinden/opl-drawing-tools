import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
def teambox(x,y,c,s=1): return f'<g filter="url(#sh)"><rect x="{x-110*s:.0f}" y="{y-90*s:.0f}" width="{220*s:.0f}" height="{180*s:.0f}" rx="{18*s:.0f}" fill="#fff"/></g><rect x="{x-110*s:.0f}" y="{y-90*s:.0f}" width="{220*s:.0f}" height="{180*s:.0f}" rx="{18*s:.0f}" fill="none" stroke="{c}" stroke-width="{8*s:.0f}"/>'+group(x,y-38*s,c,1.35*s)
# header: two teams, a bridge with an agreement in the middle
o=teambox(560,580,B,1.2)+teambox(1040,580,G,1.2)
o+=f'<path d="M692 630 Q800 540 908 630" {st(18,"#8aa0b8")}/><path d="M692 630 H908" {st(12,"#8aa0b8")}/>'+''.join(f'<path d="M{716+k*34} 630 V{630-int(70*math.sin(math.pi*(k+1)/6))+8}" {st(6,"#8aa0b8")}/>' for k in range(5))
o+=doc(725,220,1.6)+seal(860,400,42)
header('interaction-design-for-team-collaboration-illustration',o)
# reflection panel
o=''
for k,(c,ic) in enumerate(((G,'ok'),(P,'bad'),(Y,'warn'))):
    x=80+k*360
    o+=card(x,110,320,580)
    o+=(ok(x+160,190,44) if ic=='ok' else bad(x+160,190,44) if ic=='bad' else f'<path d="M{x+160} 140 L{x+212} 232 H{x+108}Z" fill="{Y}" stroke="#d9a400" stroke-width="6" stroke-linejoin="round"/><path d="M{x+160} 172 V202" {st(8,D)}/><circle cx="{x+160}" cy="218" r="5" fill="{D}"/>')
    for j in range([3,4,2][k]): o+=f'<g filter="url(#sh)"><rect x="{x+60+(j%2)*110}" y="{280+(j//2)*130}" width="90" height="100" rx="6" fill="{[LG,PK,"#ffe7a3"][k]}"/></g>'
panel('interaction-design-for-team-collaboration-reflect',o)
# interfaces panel: eliminate, simplify, optimise
o=card(60,140,340,520)+card(430,140,340,520)+card(800,140,340,520)
# eliminate: handoff arrow crossed out, replaced by self-service
o+=arrow(120,300,330,300,GR,10)+f'<path d="M190 250 L260 350 M260 250 L190 350" {st(12,P)}/>'+gear(230,500,60,B)
# simplify: tangled lines -> one line
o+=f'<path d="M470 280 Q540 220 600 300 T730 280 M470 320 Q560 380 620 290 T730 320" {st(7,GR)}/>'+arrow(480,500,720,500,G,12)
# optimise: gauge
o+=f'<path d="M870 470 A100 100 0 0 1 1070 470" {st(26,GR)}/><path d="M870 470 A100 100 0 0 1 990 375" {st(26,G)}/><path d="M970 470 L1020 400" {st(10,D)}/><circle cx="970" cy="470" r="14" fill="{D}"/>'
panel('interaction-design-for-team-collaboration-interfaces',o)
# stages
stage('interaction-design-for-team-collaboration-prepare', doc(110,60,1.0)+group(290,90,B,.9))
stage('interaction-design-for-team-collaboration-purpose', group(110,100,B,.7)+group(290,100,G,.7)+f'<circle cx="200" cy="130" r="40" fill="{P}"/><circle cx="200" cy="130" r="26" fill="#fff"/><circle cx="200" cy="130" r="13" fill="{P}"/>')
stage('interaction-design-for-team-collaboration-reflect-stage', ok(120,130,34)+bad(200,130,34)+f'<path d="M280 92 L322 166 H238Z" fill="{Y}" stroke="#d9a400" stroke-width="5" stroke-linejoin="round"/>')
stage('interaction-design-for-team-collaboration-design', gear(160,130,50,B)+f'<path d="M240 130 H320" {st(10,G)}/><path d="M310 112 L334 130 L310 148Z" fill="{G}"/>')
stage('interaction-design-for-team-collaboration-follow-up', ''.join(f'<rect x="{90+k*80}" y="50" width="66" height="160" rx="8" fill="#fff"/>' for k in range(3))+''.join(f'<rect x="{98+k*80}" y="{66+j*46}" width="50" height="36" rx="4" fill="{[Y,PK,LG][k]}"/>' for k in range(3) for j in range([2,1,3][k])))
print('ok')
