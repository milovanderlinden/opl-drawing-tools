import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
def car(x,y,s=1,c=B):
    return f'<path d="M{x-70*s:.0f} {y+10*s:.0f} V{y-10*s:.0f} Q{x-66*s:.0f} {y-22*s:.0f} {x-46*s:.0f} {y-24*s:.0f} L{x-28*s:.0f} {y-50*s:.0f} H{x+30*s:.0f} L{x+50*s:.0f} {y-24*s:.0f} Q{x+70*s:.0f} {y-22*s:.0f} {x+72*s:.0f} {y-8*s:.0f} V{y+10*s:.0f}Z" fill="{c}"/><path d="M{x-22*s:.0f} {y-42*s:.0f} H{x-2*s:.0f} V{y-24*s:.0f} H{x-36*s:.0f}Z M{x+6*s:.0f} {y-42*s:.0f} H{x+26*s:.0f} L{x+38*s:.0f} {y-24*s:.0f} H{x+6*s:.0f}Z" fill="#cfe6f7"/>'+''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+12*s:.0f}" r="{16*s:.0f}" fill="{D}"/><circle cx="{x+dx*s:.0f}" cy="{y+12*s:.0f}" r="{6*s:.0f}" fill="#c7d3df"/>' for dx in (-40,42))
def lot(x,y,w,h,n=4,s=1,filled=(0,1,2)):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{14*s:.0f}" fill="#9aa7b5"/>'
    bw=w/n
    for k in range(n+1): o+=f'<path d="M{x+k*bw:.0f} {y+12*s:.0f} V{y+h*.62:.0f}" {st(6*s,"#fff")}/>'
    for k in filled: o+=note(round(x+k*bw+bw*.15),round(y+h*.12),round(bw*.7),round(bw*.7),(Y,PK,LG,"#9ad3f0")[k%4],(k*5)%9-4)
    return o
o=lot(520,330,560,300,4,1,(0,1,3))+car(750,720,1.4,R)+f'<rect x="880" y="420" width="0" height="0"/>'
header('parking-lot-illustration',safe(o,1.0,800,500))
# panel: each item has an owner and next step
o=''
for k,(c,x,y) in enumerate(((Y,130,120),(PK,460,120),(LG,790,120))):
    o+=note(x,y,240,240,c,(k*4)%7-3)+person(x+200,y+260,1.0,SKIN[k%len(SKIN)])
    o+=f'<g filter="url(#sh)"><rect x="{x}" y="{y+380}" width="240" height="120" rx="12" fill="#fff"/></g>'+(ok(x+60,y+440,30) if k==0 else f'<rect x="{x+30}" y="{y+410}" width="60" height="60" rx="6" fill="#fff" stroke="{B}" stroke-width="5"/><rect x="{x+30}" y="{y+410}" width="60" height="16" fill="{P}"/>')+f'<rect x="{x+110}" y="{y+420}" width="100" height="14" rx="7" fill="#9aa7b5"/><rect x="{x+110}" y="{y+450}" width="70" height="14" rx="7" fill="#c7d3df"/>'
panel('parking-lot-follow-up',o)
stage('parking-lot-place', lot(80,50,240,160,3,.5,()))
stage('parking-lot-agree', group(200,100,SKIN[0],1.4)+ok(300,70,24))
stage('parking-lot-capture', person(110,100,.9,SKIN[2])+lot(180,70,170,120,3,.4,(0,)))
stage('parking-lot-review', lot(70,60,170,120,3,.4,(0,1,2))+ptimer(310,130,40,.15,OR))
print('ok')
