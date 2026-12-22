import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; WOOD="#e7b765"; BALL="#c8323c"
def stumps(x,y,s=1,fall=False):
    o=''
    for k in range(3):
        xx=x+(k-1)*46*s
        o+=f'<rect x="{xx-10*s:.0f}" y="{y:.0f}" width="{20*s:.0f}" height="{230*s:.0f}" rx="{8*s:.0f}" fill="{WOOD}" stroke="#c58f3a" stroke-width="{3*s:.0f}"/>'
    if fall:
        o+=f'<rect x="{x-40*s:.0f}" y="{y-60*s:.0f}" width="{52*s:.0f}" height="{12*s:.0f}" rx="{6*s:.0f}" fill="{WOOD}" transform="rotate(-25 {x-14*s:.0f} {y-54*s:.0f})"/><rect x="{x+10*s:.0f}" y="{y-80*s:.0f}" width="{52*s:.0f}" height="{12*s:.0f}" rx="{6*s:.0f}" fill="{WOOD}" transform="rotate(30 {x+36*s:.0f} {y-74*s:.0f})"/>'
    else:
        o+=f'<rect x="{x-52*s:.0f}" y="{y-12*s:.0f}" width="{50*s:.0f}" height="{12*s:.0f}" rx="{6*s:.0f}" fill="{WOOD}"/><rect x="{x+2*s:.0f}" y="{y-12*s:.0f}" width="{50*s:.0f}" height="{12*s:.0f}" rx="{6*s:.0f}" fill="{WOOD}"/>'
    return o
def ball(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BALL}"/><path d="M{x-r*.6:.0f} {y-r*.8:.0f} Q{x+r*.2:.0f} {y} {x-r*.6:.0f} {y+r*.8:.0f}" {st(max(2,r*.08),"#fff")} stroke-dasharray="{r*.15:.0f} {r*.12:.0f}"/>'
def bat(x,y,s=1,a=-30):
    return f'<g transform="rotate({a} {x} {y})"><rect x="{x-8*s:.0f}" y="{y-120*s:.0f}" width="{16*s:.0f}" height="{90*s:.0f}" rx="{6*s:.0f}" fill="{D}"/><rect x="{x-26*s:.0f}" y="{y-36*s:.0f}" width="{52*s:.0f}" height="{200*s:.0f}" rx="{14*s:.0f}" fill="{WOOD}" stroke="#c58f3a" stroke-width="{3*s:.0f}"/></g>'
def lap(x,y,s=1):
    return f'<g filter="url(#sh)"><rect x="{x-110*s:.0f}" y="{y-80*s:.0f}" width="{220*s:.0f}" height="{150*s:.0f}" rx="{12*s:.0f}" fill="{D}"/></g><rect x="{x-140*s:.0f}" y="{y+70*s:.0f}" width="{280*s:.0f}" height="{18*s:.0f}" rx="{9*s:.0f}" fill="#9aa7b5"/>'+code(x,y-6*s,1.2*s,"#7fd1ff")
o=stumps(640,420,1.3,fall=True)+bat(470,560,1.2,-25)+ball(800,330,34)+''.join(f'<path d="M{850+k*30} {320+k*14} H{900+k*50}" {st(6,"#c7d3df")}/>' for k in range(3))
o+=lap(1020,560,1.0)+f'<path d="M600 760 H1180" {st(6,"#c7e1a8")}/>'
header('cricket-strategies-illustration',safe(o,.8,815,555))
stage('cricket-strategies-team', group(200,100,SKIN[0],1.6)+speech(110,55,.6)+speech(295,50,.6,"#fff",G))
stage('cricket-strategies-plan', flag(150,140,.9,R)+f'<path d="M180 200 C240 200 220 110 300 110" {st(5,"#9aa7b5")} stroke-dasharray="10 8"/>'+f'<circle cx="300" cy="110" r="26" fill="{G}"/>'+check(300,110,.9,"#fff",6))
stage('cricket-strategies-improve', ''.join(f'<rect x="{90+j*50}" y="{200-h}" width="36" height="{h}" rx="5" fill="{B if j<4 else G}"/>' for j,h in enumerate((40,60,70,95,125)))+f'<path d="M80 205 H340" {st(4,D)}/>'+f'<path d="M120 70 A34 34 0 1 1 86 104" {st(6,OR)}/><path d="M76 90 L86 106 L102 96" {st(6,OR)}/>')
print('ok')
