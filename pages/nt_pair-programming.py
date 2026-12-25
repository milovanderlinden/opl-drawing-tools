import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
def desk(x,y,s=1):
    return f'<g filter="url(#sh)"><rect x="{x-120*s:.0f}" y="{y-150*s:.0f}" width="{240*s:.0f}" height="{150*s:.0f}" rx="{12*s:.0f}" fill="{D}"/></g>'+code(x,y-75*s,1.4*s,"#7fd1ff")+f'<rect x="{x-14*s:.0f}" y="{y:.0f}" width="{28*s:.0f}" height="{30*s:.0f}" fill="#9aa7b5"/><rect x="{x-200*s:.0f}" y="{y+30*s:.0f}" width="{400*s:.0f}" height="{16*s:.0f}" rx="{8*s:.0f}" fill="#c7a27a"/>'
def kb(x,y,s=1): return f'<rect x="{x-50*s:.0f}" y="{y-10*s:.0f}" width="{100*s:.0f}" height="{22*s:.0f}" rx="{5*s:.0f}" fill="#9aa7b5"/>'+''.join(f'<rect x="{x-42*s+j*14*s:.0f}" y="{y-5*s:.0f}" width="{9*s:.0f}" height="{6*s:.0f}" rx="2" fill="#fff"/>' for j in range(7))
def compass(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{B}" stroke-width="{r*.15:.0f}"/><path d="M{x} {y-r*.7:.0f} L{x+r*.2:.0f} {y} L{x} {y+r*.7:.0f} L{x-r*.2:.0f} {y}Z" fill="{P}"/>'
o=desk(800,520,1.3)+person(610,600,1.6,SKIN[0])+person(990,600,1.6,SKIN[2])+kb(690,575,1.0)
o+=f'<circle cx="1080" cy="440" r="60" fill="#fff"/>'+compass(1080,440,44)
o+=f'<path d="M640 300 Q800 210 960 300" {st(7,"#9aa7b5")}/><path d="M940 280 L962 302 L934 312" {st(7,"#9aa7b5")}/><path d="M960 340 Q800 400 640 340" {st(0,"#fff")} opacity="0"/>'
header('pair-programming-illustration',safe(o,1.0,800,500))
# panel: driver and navigator
o=desk(600,560,1.5)+person(380,620,2.0,SKIN[0])+person(820,620,2.0,SKIN[2])+kb(470,600,1.2)
o+=f'<g filter="url(#sh)"><circle cx="230" cy="220" r="110" fill="#fff"/></g>'+code(230,220,1.6,B)
o+=f'<g filter="url(#sh)"><circle cx="980" cy="220" r="110" fill="#fff"/></g>'+compass(940,200,40)+flag(1010,230,.6,G)+f'<path d="M950 250 Q980 290 1010 270" {st(5,"#9aa7b5")} stroke-dasharray="8 6"/>'
o+=f'<circle cx="320" cy="380" r="16" fill="#fff"/><circle cx="880" cy="380" r="16" fill="#fff"/>'
panel('pair-programming-driver-navigator',o)
# panel: asynchronous review vs pairing
def bar(x,y,w,c,h=34): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/>'
o=person(90,130,.9,SKIN[0])+person(90,290,.9,SKIN[3])
xs=[(150,90,B),(300,40,Y),(470,40,Y),(640,40,Y),(820,60,G)]
o+=f'<rect x="150" y="140" width="960" height="34" rx="8" fill="#e6eef6"/><rect x="150" y="300" width="960" height="34" rx="8" fill="#e6eef6"/>'
o+=bar(150,140,120,B)+''.join(bar(x,300,40,OR)+f'<path d="M{x-40} 176 L{x+10} 296" {st(4,"#9aa7b5")} stroke-dasharray="6 6"/>'+bar(x+90,140,40,Y)+f'<path d="M{x+40} 298 L{x+100} 178" {st(4,"#9aa7b5")} stroke-dasharray="6 6"/>' for x in (330,560,800))+bar(1000,140,90,G)
o+=f'<path d="M150 400 H1090" {st(5,D)}/><path d="M1076 388 L1092 400 L1076 412" {st(5,D)}/><path d="M164 388 L148 400 L164 412" {st(5,D)}/>'
o+=group(110,560,SKIN[1],1.1)+f'<rect x="150" y="575" width="960" height="34" rx="8" fill="#e6eef6"/>'+bar(190,575,300,B)+bar(490,575,80,G)
o+=f'<path d="M190 650 H570" {st(5,D)}/><path d="M556 638 L572 650 L556 662" {st(5,D)}/><path d="M204 638 L188 650 L204 662" {st(5,D)}/>'+ok(640,592,30)
panel('pair-programming-async-vs-pair',o,1200,720)
stage('pair-programming-task', note(150,70,100,100,Y,-3)+code(290,120,.9,B))
stage('pair-programming-roles', person(130,100,1.0,SKIN[0])+kb(130,200,.8)+person(270,100,1.0,SKIN[2])+compass(330,60,28))
stage('pair-programming-review', code(160,130,1.2,B)+mag(270,120,40,B))
stage('pair-programming-switch', person(110,110,.9,SKIN[0])+person(290,110,.9,SKIN[2])+f'<path d="M150 60 Q200 20 250 60" {st(6,B)}/><path d="M238 44 L252 62 L232 68" {st(6,B)}/><path d="M250 200 Q200 240 150 200" {st(6,B)}/><path d="M162 216 L148 198 L168 192" {st(6,B)}/>'+ptimer(200,130,28,.25,OR))
stage('pair-programming-integrate', gitline(200,130,1.0,B) if False else f'<path d="M80 130 H320" {st(8,B)}/>'+''.join(commit(x,130,18,(B,B,G)[k]) for k,x in enumerate((120,200,280))))
print('ok')
