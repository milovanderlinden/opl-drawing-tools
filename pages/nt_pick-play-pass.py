import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
NC=["#c3a6e8",Y,LG,OR,PK,"#9ad3f0"]
def scale(x1,x2,y,s=1): return f'<path d="M{x1} {y} H{x2}" {st(6*s,D)}/><path d="M{x1+14*s:.0f} {y-12*s:.0f} L{x1} {y} L{x1+14*s:.0f} {y+12*s:.0f} M{x2-14*s:.0f} {y-12*s:.0f} L{x2} {y} L{x2-14*s:.0f} {y+12*s:.0f}" {st(6*s,D)}/>'+f'<circle cx="{x1+30*s:.0f}" cy="{y+34*s:.0f}" r="{8*s:.0f}" fill="#c7d3df"/><circle cx="{x2-30*s:.0f}" cy="{y+34*s:.0f}" r="{14*s:.0f}" fill="{B}"/>'
def stack(x,y,cs,w,s=1): return ''.join(note(x,round(y+k*w*1.15),w,w,c) for k,c in enumerate(cs))
def handpass(x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{30*s:.0f}" fill="{G}"/>'+check(x,y,1.1*s,"#fff",6*s)
o=stack(460,260,[NC[0],NC[1],NC[3]],80)+scale(620,1160,640,1.2)
placed=[(700,NC[2]),(880,NC[4]),(1080,NC[5])]
o+=''.join(note(x-40,540,80,80,c) for x,c in placed)
o+=f'<path d="M545 380 Q620 420 690 530" {st(6,R)} stroke-dasharray="12 8"/><path d="M676 516 L692 534 L700 512" {st(6,R)}/>'
o+=f'<path d="M880 530 Q960 430 1040 520" {st(6,OR)}/><path d="M1026 506 L1042 522 L1048 500" {st(6,OR)}/>'
o+=''.join(person(1180+0,300+k*0,0,SKIN[0]) for k in ())
o+=''.join(person(760+k*110,330,.8,SKIN[k%len(SKIN)]) for k in range(4))
header('pick-play-pass-illustration',safe(o,1.15,810,470))
def stg(kind):
    o=scale(50,350,190,.6)
    if kind=='backlog': return stack(170,20,NC[:3],50)+''
    if kind=='scale': return scale(50,350,140,.8)
    if kind=='pick':
        o+=stack(40,20,[NC[0],NC[1]],40)+note(200,130,44,44,NC[2])+f'<path d="M90 50 Q170 50 215 125" {st(4,R)} stroke-dasharray="8 6"/>'
        return o+''.join(note(x,130,44,44,c) for x,c in ((280,NC[5]),))
    if kind=='play':
        o+=''.join(note(x,130,44,44,c) for x,c in ((90,NC[2]),(160,NC[4]),(290,NC[5])))+f'<path d="M112 125 Q180 40 240 125" {st(4,OR)}/><path d="M230 112 L242 126 L248 110" {st(4,OR)}/>'+f'<rect x="220" y="130" width="44" height="44" rx="5" fill="none" stroke="{OR}" stroke-width="3" stroke-dasharray="6 4"/>'
        return o
    if kind=='pass':
        o+=''.join(note(70+k*48,130,40,40,NC[k]) for k in range(6))
        return o+handpass(200,60,1.2)
for k in ('backlog','scale','pick','play','pass'): stage('pick-play-pass-'+k,stg(k))
print('ok')
