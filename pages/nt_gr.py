import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; TC="#c86b3c"
def pot(x,y,s=1): return f'<g filter="url(#sh)"><path d="M{x-50*s:.0f} {y:.0f} H{x+50*s:.0f} L{x+38*s:.0f} {y+80*s:.0f} H{x-38*s:.0f}Z" fill="{TC}"/></g><rect x="{x-56*s:.0f}" y="{y-14*s:.0f}" width="{112*s:.0f}" height="{22*s:.0f}" rx="{5*s:.0f}" fill="#b35a2e"/>'
def leaf(x,y,ang,L,c=G): 
    return f'<path d="M{x:.0f} {y:.0f} Q{x+L*.5:.0f} {y-L*.45:.0f} {x+L:.0f} {y:.0f} Q{x+L*.5:.0f} {y+L*.3:.0f} {x:.0f} {y:.0f}Z" fill="{c}" transform="rotate({ang} {x:.0f} {y:.0f})"/>'
def plant(x,y,h,n,s=1):
    o=pot(x,y,s)
    if h<=0: return o+f'<ellipse cx="{x}" cy="{y-16*s:.0f}" rx="{10*s:.0f}" ry="{7*s:.0f}" fill="#8a5a2b"/>'
    o+=f'<path d="M{x} {y-12*s:.0f} V{y-h*s:.0f}" {st(8*s,"#4e8a1c")}/>'
    for k in range(n):
        yy=y-12*s-(h*s-12*s)*(k+1)/(n+.3)
        o+=leaf(x,yy,-30 if k%2==0 else -150,(52+k*6)*s,G if k%2 else LG)
    o+=leaf(x,y-h*s,-60,44*s,G)+leaf(x,y-h*s,-120,44*s,LG)
    return o
# header: four plants growing
o=f'<circle cx="520" cy="270" r="56" fill="{Y}"/>'+''.join(f'<path d="M{520+78*math.cos(math.radians(a)):.0f} {270+78*math.sin(math.radians(a)):.0f} L{520+100*math.cos(math.radians(a)):.0f} {270+100*math.sin(math.radians(a)):.0f}" {st(8,Y)}/>' for a in range(0,360,45))
o+=f'<path d="M440 800 H1160" {st(12,"#b8a58a")}/>'
for k,(h,n) in enumerate(((0,0),(80,1),(170,3),(260,5))):
    o+=plant(510+k*190,700,h,n,1.3)
header('grow-model-for-1-1-coaching-illustration',o)
# conversation panel
o=person(380,330,2.0,SKIN[1])+person(820,330,2.0,SKIN[2])
o+=speech(440,170,2.1,"#fff",B)+qmark(440,160,.95,B)
o+=speech(760,170,2.1,"#fff",G)+f'<circle cx="760" cy="150" r="32" fill="{Y}"/><path d="M746 190 H774" {st(9,"#d9a400")}/>'
icons=[(160,640,'goal'),(450,640,'reality'),(750,640,'options'),(1040,640,'will')]
o+=f'<path d="M160 640 H1040" {st(8,GR)}/>'
for x,y,k in icons:
    o+=f'<circle cx="{x}" cy="{y}" r="74" fill="#fff" stroke="{B}" stroke-width="6"/>'
    if k=='goal': o+=flag(150,y,.7,G)
    if k=='reality': o+=mag(x-8,y-8,30,B)
    if k=='options': o+=f'<path d="M{x-40} {y+20} L{x-5} {y+20} M{x-5} {y+20} L{x+30} {y-20} M{x-5} {y+20} L{x+36} {y+20} M{x-5} {y+20} L{x+30} {y+56}" {st(8,R)}/>'.replace(f'{y+56}',f'{y+50}')+''.join(f'<circle cx="{x+a}" cy="{y+b}" r="9" fill="{R}"/>' for a,b in ((30,-20),(36,20),(30,50)))
    if k=='will': o+=arrow(x-40,y,x+40,y,G,10)
panel('grow-model-for-1-1-coaching-conversation',o)
# skills panel 2x2
def ear(x,y,s=1,c=B): return f'<path d="M{x-20*s:.0f} {y+50*s:.0f} Q{x-10*s:.0f} {y+70*s:.0f} {x+10*s:.0f} {y+50*s:.0f} Q{x+40*s:.0f} {y+10*s:.0f} {x+40*s:.0f} {y-20*s:.0f} Q{x+40*s:.0f} {y-64*s:.0f} {x:.0f} {y-64*s:.0f} Q{x-40*s:.0f} {y-64*s:.0f} {x-40*s:.0f} {y-20*s:.0f}" {st(10*s,c)}/><path d="M{x-14*s:.0f} {y-14*s:.0f} Q{x-14*s:.0f} {y-36*s:.0f} {x+6*s:.0f} {y-36*s:.0f} Q{x+22*s:.0f} {y-36*s:.0f} {x+18*s:.0f} {y-14*s:.0f} Q{x+14*s:.0f} {y+4*s:.0f} {x:.0f} {y+12*s:.0f}" {st(8*s,c)}/>'+''.join(f'<path d="M{x+(64+k*24)*s:.0f} {y-(34+k*12)*s:.0f} Q{x+(84+k*30)*s:.0f} {y-20*s:.0f} {x+(64+k*24)*s:.0f} {y+(-6+k*12)*s:.0f}" {st(7*s,G)}/>' for k in range(2))
def pause(x,y,s=1,c=B): return f'<circle cx="{x}" cy="{y}" r="{56*s:.0f}" fill="{c}"/><rect x="{x-24*s:.0f}" y="{y-28*s:.0f}" width="{16*s:.0f}" height="{56*s:.0f}" rx="4" fill="#fff"/><rect x="{x+8*s:.0f}" y="{y-28*s:.0f}" width="{16*s:.0f}" height="{56*s:.0f}" rx="4" fill="#fff"/>'
o=''
for (x,y) in ((90,90),(630,90),(90,430),(630,430)): o+=card(x,y,480,300)
o+=shield(330,240,2.2,G)+ear(840,250,1.8)+qmark(330,580,2.4,R)+pause(870,580,1.7,"#5b7fa6")
panel('grow-model-for-1-1-coaching-skills',o)
# stages
stage('grow-model-for-1-1-coaching-goal', flag(185,130,1.0,G))
stage('grow-model-for-1-1-coaching-reality', mag(190,120,50,B))
stage('grow-model-for-1-1-coaching-options', f'<path d="M110 160 H190 L280 70 M190 160 H300 M190 160 L280 220" {st(10,R)}/>'.replace(' L280 220','').replace('M190 160 H300','M190 160 H300 M190 160 L280 210')+''.join(f'<circle cx="{a}" cy="{b}" r="16" fill="{R}"/>' for a,b in ((280,70),(300,160),(280,210))))
stage('grow-model-for-1-1-coaching-will', arrow(110,130,250,130,G,14)+ok(300,130,40))
print('ok')
