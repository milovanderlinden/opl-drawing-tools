import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def coin(x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{40*s:.0f}" fill="{Y}" stroke="#c99a1a" stroke-width="{6*s:.0f}"/><circle cx="{x}" cy="{y}" r="{24*s:.0f}" fill="none" stroke="#c99a1a" stroke-width="{4*s:.0f}"/>'
def coins(x,y,n,s=1): return ''.join(coin(x,y-k*16*s,s*.8) for k in range(n))
def hourglass(x,y,s=1): return f'<path d="M{x-30*s:.0f} {y-44*s:.0f} H{x+30*s:.0f} L{x+4*s:.0f} {y} L{x+30*s:.0f} {y+44*s:.0f} H{x-30*s:.0f} L{x-4*s:.0f} {y} Z" fill="#fff" stroke="{B}" stroke-width="{6*s:.0f}" stroke-linejoin="round"/><path d="M{x-16*s:.0f} {y+36*s:.0f} H{x+16*s:.0f} L{x} {y+18*s:.0f}Z" fill="{R}"/><path d="M{x-18*s:.0f} {y-34*s:.0f} H{x+18*s:.0f} L{x} {y-14*s:.0f}Z" fill="{R}"/>'
def box(x,y,s=1): return f'<path d="M{x-44*s:.0f} {y-20*s:.0f} L{x} {y-42*s:.0f} L{x+44*s:.0f} {y-20*s:.0f} L{x} {y+2*s:.0f}Z" fill="#e8c38f" stroke="{B}" stroke-width="{5*s:.0f}" stroke-linejoin="round"/><path d="M{x-44*s:.0f} {y-20*s:.0f} V{y+26*s:.0f} L{x} {y+48*s:.0f} V{y+2*s:.0f}Z" fill="#d6a86a" stroke="{B}" stroke-width="{5*s:.0f}" stroke-linejoin="round"/><path d="M{x+44*s:.0f} {y-20*s:.0f} V{y+26*s:.0f} L{x} {y+48*s:.0f} V{y+2*s:.0f}Z" fill="#c4935a" stroke="{B}" stroke-width="{5*s:.0f}" stroke-linejoin="round"/>'
def plus(x,y,s=1): return f'<path d="M{x-20*s:.0f} {y} H{x+20*s:.0f} M{x} {y-20*s:.0f} V{y+20*s:.0f}" {st(9*s,B)}/>'
H=coin(560,360,1.5)+plus(670,360,1.2)+hourglass(780,360,1.5)+plus(890,360,1.2)+shield(1010,360,1.5,G)
H+=f'<path d="M470 500 H1130" {st(12,B)}/>'+box(800,640,1.8)
header('weighted-shortest-job-first-illustration',safe(H,1.3,800,490))
stage('weighted-shortest-job-first-value',coins(200,150,3,1.5))
stage('weighted-shortest-job-first-time',hourglass(200,130,1.6))
stage('weighted-shortest-job-first-risk',shield(200,130,1.7,G))
stage('weighted-shortest-job-first-size',box(140,140,.9)+box(270,130,1.5))
# panel: roof, window, wall rows; each with coins (benefit) and hourglasses (time)
def roof(x,y,s=1): return f'<path d="M{x-90*s:.0f} {y+40*s:.0f} L{x} {y-40*s:.0f} L{x+90*s:.0f} {y+40*s:.0f}Z" fill="#b5523b" stroke="{B}" stroke-width="{5*s:.0f}" stroke-linejoin="round"/>'+''.join(f'<path d="M{x-90*s+k*22*s:.0f} {y+40*s:.0f} L{x-5*s+k*6*s:.0f} {y-30*s:.0f}" stroke="#8e3a28" stroke-width="{3*s:.0f}"/>' for k in range(8))+f'<path d="M{x+10*s:.0f} {y-6*s:.0f} l{14*s:.0f} {10*s:.0f} l{-6*s:.0f} {8*s:.0f} l{14*s:.0f} {12*s:.0f}" {st(5*s,"#fff")}/>'+''.join(f'<ellipse cx="{x+14*s+k*16*s:.0f}" cy="{y+66*s+k*8*s:.0f}" rx="{5*s:.0f}" ry="{8*s:.0f}" fill="{BL}"/>' for k in range(2))
def window(x,y,s=1): return f'<rect x="{x-60*s:.0f}" y="{y-50*s:.0f}" width="{120*s:.0f}" height="{100*s:.0f}" fill="#d8ecf8" stroke="{B}" stroke-width="{7*s:.0f}"/><path d="M{x} {y-50*s:.0f} V{y+50*s:.0f} M{x-60*s:.0f} {y} H{x+60*s:.0f}" {st(5*s,B)}/><rect x="{x-52*s:.0f}" y="{y-42*s:.0f}" width="{104*s:.0f}" height="{84*s:.0f}" fill="none" stroke="#fff" stroke-width="{4*s:.0f}"/>'
def wall(x,y,s=1):
    o=''
    for r in range(4):
        off=(r%2)*20*s
        for c in range(5):
            o+=f'<rect x="{x-90*s+off+c*40*s-(20*s if r%2 else 0):.0f}" y="{y-40*s+r*20*s:.0f}" width="{38*s:.0f}" height="{18*s:.0f}" fill="#c8705a" stroke="#fff" stroke-width="{2*s:.0f}"/>'
    return o
P_=''
rows=[(roof,3,1),(window,2,2),(wall,1,3)]
for k,(f,b,t) in enumerate(rows):
    y=150+k*240
    P_+=f(220,y,1.2)
    P_+=''.join(coin(470+j*95,y,.85) for j in range(b))
    P_+=''.join(hourglass(830+j*95,y,.85) for j in range(t))
    if k<2: P_+=f'<path d="M100 {y+120} H1100" stroke="#e3e9f0" stroke-width="4"/>'
panel('weighted-shortest-job-first-example',P_)
print('ok')
