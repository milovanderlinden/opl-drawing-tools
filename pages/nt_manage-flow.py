import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; PIPE="#8fa1b3"
def sn(x,y,c,s=1,r=0): return f'<rect x="{x-24*s:.0f}" y="{y-24*s:.0f}" width="{48*s:.0f}" height="{48*s:.0f}" rx="{5*s:.0f}" fill="{c}" stroke="#00000022" stroke-width="2" transform="rotate({r} {x} {y})"/>'
def track(x1,x2,y,c="#c7d3df"): return f'<path d="M{x1} {y} H{x2}" {st(14,c)}/><path d="M{x2-6} {y-24} L{x2+26} {y} L{x2-6} {y+24}Z" fill="{c}"/>'
# header: work items flow along a track; one is stuck and the team gathers round it to free it
o=track(430,1130,460)
for x,c in ((500,Y),(620,LG)): o+=sn(x,460,c,1.5)
o+=sn(800,460,PK,2.4)+excl(858,400,28,P)
o+=person(710,630,1.1,"#ec6624")+person(800,630,1.1,"#2f9e44")+person(890,630,1.1,"#1f6fd1")
o+=''.join(f'<path d="M{x} 548 L{800+(x-800)*.4:.0f} 530" {st(7,"#c7d3df")}/>' for x in (710,800,890))
o+=ok(1060,460,36)
header('manage-flow-illustration',safe(o,1.15,780,505))
# panel: busy people vs work done
def gauge(x,y,r,frac,c):
    a=math.pi*(1-frac); ex=x+r*math.cos(a); ey=y-r*math.sin(a)
    return f'<path d="M{x-r} {y} A{r} {r} 0 0 1 {x+r} {y}" {st(18,"#dfe6ee")}/><path d="M{x-r} {y} A{r} {r} 0 0 1 {ex:.0f} {ey:.0f}" {st(18,c)}/><path d="M{x} {y} L{x+(r-26)*math.cos(a):.0f} {y-(r-26)*math.sin(a):.0f}" {st(8,D)}/><circle cx="{x}" cy="{y}" r="10" fill="{D}"/>'
o=f'<path d="M600 90 V710" {st(4,"#d5dde6")}/>'
o+=gauge(300,250,120,.97,P)
for k,(x,c) in enumerate(((180,"#ec6624"),(300,"#1f6fd1"),(420,"#2f9e44"))):
    o+=person(x,470,1.1,c)
    for j in range(3): o+=sn(x-18+j*18,360-j*14,(Y,PK,LG)[j],.7,(-15,8,20)[j])
o+=track(140,400,610)+ok(460,610,26)
o+=gauge(900,250,120,.7,G)
for k,(x,c) in enumerate(((780,"#ec6624"),(900,"#1f6fd1"),(1020,"#2f9e44"))): o+=person(x,470,1.1,c)+sn(x,360,(Y,PK,LG)[k],.7)
o+=track(700,900,610)+''.join(ok(960+(i%4)*50,585+(i//4)*50,22) for i in range(7))
panel('manage-flow-busy-or-done',o)
# stages for the four activities
stage('manage-flow-visualise', board2(90,40,220,180,3,{0:(Y,PK),1:(LG,),2:("#9ec5ff",)}))
def col(x,y,n,fill):
    s=f'<rect x="{x-50}" y="{y-90}" width="100" height="180" rx="10" fill="#eef2f6" stroke="{PIPE}" stroke-width="4"/>'
    for j in range(n):
        s+=sn(x,y-55+j*55,(Y,PK,LG)[j],.85) if j<fill else f'<rect x="{x-20}" y="{y-75+j*55}" width="40" height="40" rx="5" fill="none" stroke="{PIPE}" stroke-width="3" stroke-dasharray="6 5"/>'
    return s
stage('manage-flow-limit', col(200,140,3,2)+f'<path d="M130 40 H270" {st(8,D)}/>')
stage('manage-flow-track', track(60,250,170)+sn(120,170,Y,1)+ptimer(300,110,56,.3,"#ec6624"))
stage('manage-flow-improve', gear(160,130,62,B)+f'<path d="M260 80 A70 70 0 1 1 250 190" {st(10,G)}/><path d="M232 196 L252 192 L248 172" {st(10,G)}/>'+sn(300,130,PK,.8))
print('ok')
