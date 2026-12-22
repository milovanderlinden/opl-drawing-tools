import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"
def star(x,y,r,c=Y):
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
def bubble(x,y,s=1,edge=B): return f'<g filter="url(#sh)"><path d="M{x-48*s:.0f} {y-40*s:.0f} H{x+48*s:.0f} Q{x+60*s:.0f} {y-40*s:.0f} {x+60*s:.0f} {y-28*s:.0f} V{y+20*s:.0f} Q{x+60*s:.0f} {y+32*s:.0f} {x+48*s:.0f} {y+32*s:.0f} H{x+8*s:.0f} L{x-10*s:.0f} {y+52*s:.0f} L{x-8*s:.0f} {y+32*s:.0f} H{x-48*s:.0f} Q{x-60*s:.0f} {y+32*s:.0f} {x-60*s:.0f} {y+20*s:.0f} V{y-28*s:.0f} Q{x-60*s:.0f} {y-40*s:.0f} {x-48*s:.0f} {y-40*s:.0f}Z" fill="#fff" stroke="{edge}" stroke-width="{4*s:.0f}"/></g>'
def moon(x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{20*s:.0f}" fill="{Y}"/><circle cx="{x+10*s:.0f}" cy="{y-6*s:.0f}" r="{17*s:.0f}" fill="#fff"/>'
def tree(x,y,s=1): return f'<rect x="{x-4*s:.0f}" y="{y+4*s:.0f}" width="{8*s:.0f}" height="{18*s:.0f}" fill="#b08d66"/><circle cx="{x}" cy="{y-6*s:.0f}" r="{18*s:.0f}" fill="{G}"/>'
def house(x,y,s=1): return f'<path d="M{x-22*s:.0f} {y-2*s:.0f} L{x} {y-24*s:.0f} L{x+22*s:.0f} {y-2*s:.0f}Z" fill="{P}"/><rect x="{x-16*s:.0f}" y="{y-2*s:.0f}" width="{32*s:.0f}" height="{24*s:.0f}" fill="{OR}"/>'
def dragon(x,y,s=1): return f'<ellipse cx="{x}" cy="{y+4*s:.0f}" rx="{22*s:.0f}" ry="{14*s:.0f}" fill="{G}"/><circle cx="{x+20*s:.0f}" cy="{y-8*s:.0f}" r="{10*s:.0f}" fill="{G}"/><path d="M{x-8*s:.0f} {y-6*s:.0f} L{x} {y-24*s:.0f} L{x+6*s:.0f} {y-6*s:.0f}Z" fill="{OR}"/>'
SYM=[moon,tree,house,dragon,lambda x,y,s:star(x,y,20*s),lambda x,y,s:rocket(x,y,.55*s,R)]
def row(x0,y,n,dx,s=1,syms=SYM,arms=None):
    o=''
    for k in range(n):
        x=x0+k*dx
        o+=person(x,y,s,SKIN[k%len(SKIN)])+bubble(x+8*s,y-120*s,s)+syms[k%len(syms)](round(x+8*s),round(y-124*s),s)
        if k<n-1: o+=f'<path d="M{x+70*s:.0f} {y-120*s:.0f} H{x+dx-54*s:.0f}" {st(4*s,"#c7d3df")} stroke-dasharray="6 6"/>'
    return o
header('one-word-story-illustration',safe(row(500,640,4,200,1.4),.95,800,510))
# panel: the moderator throws in a surprise
o=row(160,560,4,230,1.6,[moon,tree,house,lambda x,y,s:qmark(x,y,.8*s,B)])
o+=person(1060,560,1.6,SKIN[2])+bubble(1070,200,1.6,OR)+dragon(1070,190,1.8)
o+=f'<path d="M960 200 Q900 160 860 220" {st(6,OR)} stroke-dasharray="12 10"/><path d="M852 200 L858 224 L880 214" {st(6,OR)}/>'
panel('one-word-story-surprise',o)
stage('one-word-story-line-up', ''.join(person(80+k*80,110,.7,SKIN[k%len(SKIN)]) for k in range(4))+''.join(f'<circle cx="{80+k*80}" cy="225" r="12" fill="{B}"/>' for k in range(4)))
stage('one-word-story-topic', person(130,100,.9,SKIN[3])+bubble(270,100,1.1,G)+dragon(270,96,1.3))
stage('one-word-story-one-word', person(200,120,.9,SKIN[0])+bubble(208,60,.8)+moon(208,57,.9))
stage('one-word-story-grows', row(80,180,3,120,.6))
print('ok')
