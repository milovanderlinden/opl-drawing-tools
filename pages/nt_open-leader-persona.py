import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"
def heart(x,y,s=1,c=PK): return f'<path d="M{x} {y+14*s:.0f} C{x-26*s:.0f} {y-4*s:.0f} {x-16*s:.0f} {y-24*s:.0f} {x} {y-10*s:.0f} C{x+16*s:.0f} {y-24*s:.0f} {x+26*s:.0f} {y-4*s:.0f} {x} {y+14*s:.0f}Z" fill="{c}"/>'
def bulb(x,y,s=1): return f'<circle cx="{x}" cy="{y-6*s:.0f}" r="{22*s:.0f}" fill="{Y}"/><rect x="{x-9*s:.0f}" y="{y+14*s:.0f}" width="{18*s:.0f}" height="{14*s:.0f}" rx="{3*s:.0f}" fill="#9aa7b5"/>'
def mountain(x,y,s=1): return f'<path d="M{x-34*s:.0f} {y+22*s:.0f} L{x-8*s:.0f} {y-22*s:.0f} L{x+6*s:.0f} {y} L{x+14*s:.0f} {y-10*s:.0f} L{x+34*s:.0f} {y+22*s:.0f}Z" fill="{OR}"/><path d="M{x-8*s:.0f} {y-22*s:.0f} V{y-40*s:.0f} L{x+10*s:.0f} {y-34*s:.0f} L{x-8*s:.0f} {y-28*s:.0f}" fill="{P}" stroke="{D}" stroke-width="{3*s:.0f}"/>'
def star(x,y,r,c=Y):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
SEC=[(LG,lambda x,y,s:bulb(x,y,s)),(PK,lambda x,y,s:mountain(x,y,s)),("#9ad3f0",lambda x,y,s:speech(x,y,.7*s,"#fff",B)),(Y,lambda x,y,s:star(x,y,26*s,OR))]
def persona(x,y,w,h,s=1,lines=True):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{16*s:.0f}" fill="#fff"/></g>'
    pw=w*.36; o+=f'<rect x="{x+w*.05:.0f}" y="{y+h*.06:.0f}" width="{pw:.0f}" height="{h*.4:.0f}" rx="{10*s:.0f}" fill="#e6eef6" stroke="#9aa7b5" stroke-width="{3*s:.0f}" stroke-dasharray="{8*s:.0f} {6*s:.0f}"/>'
    o+=person(round(x+w*.05+pw/2),round(y+h*.18),1.6*s*w/600,SKIN[2])
    boxes=[(x+w*.46,y+h*.06,w*.49,h*.4)]+[(x+w*.05,y+h*(.5+k*.165),w*.9,h*.14) for k in range(3)]
    for k,(bx,by,bw,bh) in enumerate(boxes):
        c,ic=SEC[k]
        o+=f'<rect x="{bx:.0f}" y="{by:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="{8*s:.0f}" fill="#f2f5f8"/><rect x="{bx:.0f}" y="{by:.0f}" width="{bw:.0f}" height="{max(10,bh*.25 if k==0 else bh*.3):.0f}" rx="{8*s:.0f}" fill="{c}"/>'
        o+=ic(round(bx+(bw*.22 if k==0 else min(bw,bh)*.45)),round(by+bh*.62 if k else by+bh*.6),s*(1.3 if k==0 else .7))
        if lines: o+=''.join(note(round(bx+bh*.9+j*bh*.62 if k else bx+bw*.5+(j%2)*bw*.24), round(by+bh*.42 if k else by+bh*.5+(j//2)*bh*.24), round(bh*.5 if k else bw*.2), round(bh*.5 if k else bh*.2),(Y,PK,LG)[j%3],(j*3)%7-3) for j in range(3 if k else 2))
    return o
def char_icon(k,x,y,s=1):
    return [f'<rect x="{x-22*s:.0f}" y="{y-22*s:.0f}" width="{44*s:.0f}" height="{44*s:.0f}" rx="{6*s:.0f}" fill="#e6eef6" stroke="{B}" stroke-width="{5*s:.0f}"/><path d="M{x} {y-22*s:.0f} V{y+22*s:.0f} M{x-22*s:.0f} {y} H{x+22*s:.0f}" {st(4*s,B)}/>',
           heart(x,y,1.4*s), group(x,y-14*s,SKIN[0],.7*s),
           f'<circle cx="{x-10*s:.0f}" cy="{y}" r="{18*s:.0f}" fill="{G}" opacity=".8"/><circle cx="{x+10*s:.0f}" cy="{y}" r="{18*s:.0f}" fill="{B}" opacity=".8"/>',
           f'<path d="M{x+20*s:.0f} {y} A{20*s:.0f} {20*s:.0f} 0 1 1 {x+10*s:.0f} {y-17*s:.0f}" {st(6*s,OR)}/><path d="M{x+2*s:.0f} {y-26*s:.0f} L{x+12*s:.0f} {y-16*s:.0f} L{x} {y-8*s:.0f}" {st(6*s,OR)}/>'][k]
def char(k,x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{48*s:.0f}" fill="#fff" stroke="#dbe3ec" stroke-width="{4*s:.0f}"/>'+char_icon(k,x,y,s)
o=persona(600,190,400,540,.9)+''.join(char(k,x,y,1.1) for k,(x,y) in enumerate(((490,300),(460,480),(490,660),(1110,360),(1110,600))))
header('open-leader-persona-illustration',safe(o,1.0,800,470))
panel('open-leader-persona-canvas',persona(250,30,700,740,1.4))
panel('open-leader-persona-characteristics',''.join(char(k,140+k*230,200,1.9) for k in range(5)),1200,400)
stage('open-leader-persona-set-up', persona(130,20,140,220,.3,False))
stage('open-leader-persona-five', ''.join(char(k,60+k*70,130,.62) for k in range(5)))
stage('open-leader-persona-mindset', bulb(200,130,2.6))
stage('open-leader-persona-challenges', mountain(200,140,2.4))
stage('open-leader-persona-behaviours', group(160,110,SKIN[0],1.2)+speech(290,80,1.1,"#fff",B))
stage('open-leader-persona-strengths', star(200,130,70,OR))
print('ok')
