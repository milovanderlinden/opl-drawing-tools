import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; CALM="#8fd0c8"
def seated(x,y,s=1,c=SKIN[0]):
    return f'<rect x="{x-46*s:.0f}" y="{y+76*s:.0f}" width="{92*s:.0f}" height="{14*s:.0f}" rx="{6*s:.0f}" fill="#c7a27a"/><path d="M{x-38*s:.0f} {y+90*s:.0f} V{y+140*s:.0f} M{x+38*s:.0f} {y+90*s:.0f} V{y+140*s:.0f}" {st(8*s,"#b08d66")}/>'+person(x,y,s,c)+f'<path d="M{x-10*s:.0f} {y-2*s:.0f} q4 {4*s:.0f} 8 0 M{x+2*s:.0f} {y-2*s:.0f} q4 {4*s:.0f} 8 0" {st(2.5*s,"#fff")}/>'
def waves(x,y,w,s=1,c=CALM,n=3):
    return ''.join(f'<path d="M{x-w/2:.0f} {y-k*22*s:.0f} q{w/8:.0f} {-12*s:.0f} {w/4:.0f} 0 t{w/4:.0f} 0 t{w/4:.0f} 0 t{w/4:.0f} 0" {st(5*s,c)} opacity="{1-k*.25}"/>' for k in range(n))
def tmr(x,y,r,frac=1.0):
    import math
    a=2*math.pi*frac-1e-3; ex=x+r*.8*math.sin(a); ey=y-r*.8*math.cos(a)
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{B}" stroke-width="{r*.12:.0f}"/><rect x="{x-r*.15:.0f}" y="{y-r*1.3:.0f}" width="{r*.3:.0f}" height="{r*.22:.0f}" rx="3" fill="{B}"/><path d="M{x} {y} L{x} {y-r*.8:.0f} A{r*.8:.0f} {r*.8:.0f} 0 {1 if frac>.5 else 0} 1 {ex:.0f} {ey:.0f}Z" fill="{CALM}"/><circle cx="{x}" cy="{y}" r="{r*.08:.0f}" fill="{D}"/>'
o=''.join(seated(560+k*160,520,1.15,SKIN[k%len(SKIN)])+waves(560+k*160,440,90,1) for k in range(4))
o+=tmr(800,290,70,.75)
header('one-minute-mindfulness-illustration',safe(o,1.12,800,480))
# panel: breathe in through the nose, out through the mouth
o=''
for k,(inh,x) in enumerate(((True,330),(False,870))):
    r=200 if inh else 130
    o+=f'<circle cx="{x}" cy="380" r="{r}" fill="{CALM}" opacity=".25"/><circle cx="{x}" cy="380" r="{r-40}" fill="{CALM}" opacity=".35"/>'
    o+=person(x,330,2.0,SKIN[1])
    if inh: o+=''.join(f'<path d="M{x+dx} 160 L{x+dx*.4:.0f} 240" {st(7,B)}/><path d="M{x+dx*.4-12:.0f} 226 L{x+dx*.4:.0f} 244 L{x+dx*.4+12:.0f} 230" {st(7,B)}/>' for dx in (-60,60))
    else: o+=''.join(f'<path d="M{x+50} 335 L{x+170} {335+dy}" {st(7,OR)}/>' for dy in (-30,0,30))
o+=f'<path d="M560 700 H640" {st(7,"#c7d3df")}/><path d="M628 688 L644 700 L628 712" {st(7,"#c7d3df")}/><path d="M640 740 H560" {st(7,"#c7d3df")}/><path d="M572 728 L556 740 L572 752" {st(7,"#c7d3df")}/>'
panel('one-minute-mindfulness-breathe',o)
stage('one-minute-mindfulness-invite', group(200,100,SKIN[0],1.5)+speech(310,55,.6,"#fff",G))
stage('one-minute-mindfulness-sit', seated(200,70,.9,SKIN[2]))
stage('one-minute-mindfulness-timer', tmr(200,140,62,.25))
stage('one-minute-mindfulness-breathe-stage', seated(200,80,.8,SKIN[1])+waves(200,60,90,.8))
stage('one-minute-mindfulness-carry-on', group(150,100,SKIN[0],1.2)+board2(240,50,130,150,3,[[1,1],[1],[1,1]]) if False else group(150,100,SKIN[0],1.2)+f'<rect x="240" y="60" width="120" height="140" rx="10" fill="#fff" stroke="#c7d3df" stroke-width="4"/>'+''.join(note(252+(j%2)*52,74+(j//2)*42,40,34,(Y,PK,LG,Y)[j]) for j in range(4)))
print('ok')
