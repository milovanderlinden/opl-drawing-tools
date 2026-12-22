import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
LAND="#d9e8c4"; PUR="#6b2fa0"; PUR2="#a27cc8"; SEA2="#cfe6f2"
def pin(x,y,s=1,c=PUR): return f'<path d="M{x} {y} Q{x-26*s:.0f} {y-30*s:.0f} {x-26*s:.0f} {y-48*s:.0f} A{26*s:.0f} {26*s:.0f} 0 1 1 {x+26*s:.0f} {y-48*s:.0f} Q{x+26*s:.0f} {y-30*s:.0f} {x} {y}Z" fill="{c}"/><circle cx="{x}" cy="{y-48*s:.0f}" r="{10*s:.0f}" fill="#fff"/>'
def route(pts,s=1): 
    d='M'+' L'.join(f'{x} {y}' for x,y in pts)
    return f'<path d="{d}" fill="none" stroke="{PUR}" stroke-width="{12*s:.0f}" stroke-linecap="round" stroke-dasharray="0.1 {26*s:.0f}"/>'
# header map
o=f'<rect x="430" y="220" width="740" height="540" rx="24" fill="{SEA2}"/>'
o+=f'<path d="M470 300 Q560 240 700 280 Q820 230 900 300 Q1000 260 1120 320 Q1150 420 1100 520 Q1130 620 1040 700 Q900 740 780 690 Q640 740 540 690 Q450 620 480 520 Q440 420 470 300Z" fill="{LAND}"/>'
o+=f'<path d="M620 420 Q700 380 760 430 Q720 500 640 480Z" fill="#c3dba5"/><path d="M880 560 Q960 520 1000 580 Q960 640 890 620Z" fill="#c3dba5"/>'
pts=[(520,560),(620,470),(740,520),(820,400),(940,460),(1060,380)]
o+=route(pts,1)+''.join(pin(x,y,1.4 if k%2==0 else 1.1,PUR if k%2==0 else PUR2) for k,(x,y) in enumerate(pts))
o+=pin(700,650,.9,PUR2)+pin(1000,650,.9,PUR2)
header('scenario-casting-illustration',safe(o,1.05,800,490))
# stages
def card(x,y,w,h,c="#fff"): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/></g>'+''.join(f'<rect x="{x+w*.12:.0f}" y="{y+h*(.3+k*.25):.0f}" width="{w*[.7,.5][k]:.0f}" height="{max(4,h*.1):.0f}" rx="3" fill="#c7d3df"/>' for k in range(2))
stage('scenario-casting-brainstorm',group(90,120,SKIN[2],1.0)+''.join(note(180+(k%3)*70,40+(k//3)*80,56,52,[Y,BL,PK,LG,Y,BL][k],[-4,3,-2,4,-3,2][k]) for k in range(6)))
stage('scenario-casting-prioritize',''.join(note(80,30+k*52,70,44,[Y,BL,PK,LG][k],0) for k in range(4))+f'<path d="M180 40 V220" {st(6,B)}/><path d="M166 60 L180 40 L194 60" {st(6,B)}/>'+f'<path d="M60 128 H350" {st(5,R)} stroke-dasharray="10 8"/>'+note(240,30,70,44,Y,3)+note(240,80,70,44,BL,-3))
stage('scenario-casting-combine',''.join(note(40+k*90,40,66,56,[Y,BL,PK,LG][k],[-3,2,-2,3][k]) for k in range(4))+''.join(f'<path d="M{73+k*90} 104 Q{73+k*90} 140 200 160" {st(4,B)}/>' for k in range(4))+card(70,165,260,64,PUR2))
stage('scenario-casting-tell',person(70,90,.7,SKIN[2])+f'<path d="M110 120 H170" {st(5,B)}/><path d="M158 110 L172 120 L158 130" {st(5,B)}/>'+doc(200,120,.6)+f'<path d="M240 120 H300" {st(5,B)}/><path d="M288 110 L302 120 L288 130" {st(5,B)}/>'+person(340,90,.7,R)+''.join(f'<circle cx="{140+k*130}" cy="80" r="14" fill="{PUR}"/>' for k in range(2)))
# panel: backlog -> orientation scenario
o=''
for k in range(8):
    x=90+(k%4)*130; y=120+(k//4)*130
    o+=note(x,y,100,92,[Y,BL,PK,LG][k%4],[-3,2,-2,3][k%4])
o+=f'<path d="M640 250 H720" {st(8,B)}/><path d="M702 232 L722 250 L702 268" {st(8,B)}/>'
o+=''.join(note(760,90+k*110,110,96,[Y,PK,LG][k],[-2,3,-3][k]) for k in range(3))
o+=f'<path d="M820 430 Q820 500 700 540" {st(6,B)}/><path d="M716 520 L696 542 L722 554" {st(6,B)}/>'
o+=f'<g filter="url(#sh)"><rect x="120" y="520" width="560" height="190" rx="16" fill="{PUR2}"/></g>'+''.join(f'<circle cx="{180+k*110}" cy="615" r="18" fill="#fff"/>' for k in range(5))+''.join(f'<path d="M{200+k*110} 615 H{270+k*110}" {st(5,"#fff")} stroke-dasharray="2 10"/>' for k in range(4))
o+=person(960,600,1.4,SKIN[2])+speech(1060,480,1.2,"#fff",B)
panel('scenario-casting-orientation',o)
print('ok')
