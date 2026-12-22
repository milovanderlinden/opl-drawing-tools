import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def chain_break(x,y,s=1):
    return (f'<rect x="{x-70*s:.0f}" y="{y-20*s:.0f}" width="{60*s:.0f}" height="{40*s:.0f}" rx="{20*s:.0f}" {st(9*s,"#8e9aa6")}/>'
            f'<rect x="{x+10*s:.0f}" y="{y-20*s:.0f}" width="{60*s:.0f}" height="{40*s:.0f}" rx="{20*s:.0f}" {st(9*s,"#8e9aa6")}/>'
            f'<path d="M{x-4*s:.0f} {y-40*s:.0f} L{x+4*s:.0f} {y-26*s:.0f} M{x-4*s:.0f} {y+26*s:.0f} L{x+4*s:.0f} {y+40*s:.0f}" {st(6*s,R)}/>')
def board(x,y,w,h,s=1,dots=False):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{10*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{6*s:.0f}" filter="url(#sh)"/>'
    cw=w/3
    o+=''.join(f'<path d="M{x+cw*k:.0f} {y+20*s:.0f} V{y+h-20*s:.0f}" {st(5*s,B)}/>' for k in (1,2))
    o+=f'<path d="M{x+20*s:.0f} {y+60*s:.0f} H{x+w-20*s:.0f}" {st(5*s,B)}/>'
    # column header symbols: rule lines / qmark / bulb-like star
    o+=''.join(f'<rect x="{x+cw*.3:.0f}" y="{y+22*s+k*12*s:.0f}" width="{cw*.4:.0f}" height="{6*s:.0f}" rx="{3*s:.0f}" fill="{B}"/>' for k in range(3))
    o+=qmark(x+cw*1.5,y+38*s,.7*s,B) if 'qmark' in globals() else ''
    o+=f'<circle cx="{x+cw*2.5:.0f}" cy="{y+36*s:.0f}" r="{14*s:.0f}" fill="{Y}" stroke="{B}" stroke-width="{4*s:.0f}"/>'
    ns=min(cw*.32,60*s)
    for k in range(6):
        nx=x+cw*(.12+(k%2)*.46); ny=y+80*s+(k//2)*(ns+18*s)
        o+=note(nx,ny,ns,ns,Y if k!=3 else PK,[-4,3,-2,5,-3,2][k],0)
        if dots and k in (1,3): o+=''.join(f'<circle cx="{nx+ns*.25+j*ns*.25:.0f}" cy="{ny+ns*.8:.0f}" r="{6*s:.0f}" fill="{R}"/>' for j in range(1 if k==1 else 3))
    # what if: pink note moved
    o+=note(x+cw*1.2,y+100*s,cw*.6,cw*.6,PK,-4,0)
    o+=f'<path d="M{x+cw*.95:.0f} {y+80*s+1*(ns+18*s)+ns/2:.0f} Q{x+cw*1.1:.0f} {y+110*s:.0f} {x+cw*1.18:.0f} {y+130*s:.0f}" {st(4*s,R)}/>'
    for k in range(7):
        nx=x+cw*(2.08+(k%2)*.44); ny=y+80*s+(k//2)*(ns+14*s)
        if ny+ns<y+h-10*s: o+=note(nx,ny,ns,ns,[G,BL,G,OR,BL,G,BL][k],[3,-4,2,-3,4,-2,3][k],0)
    return o
H=board(440,280,720,440,1.0)
header('what-if-illustration',H)
panel('what-if-board',board(120,130,960,540,1.25,True))
stage('what-if-rules',''.join(note(110+(k%3)*65,50+(k//3)*75,56,56,Y,[-5,3,-2,4,-3,5][k],0) for k in range(6)))
stage('what-if-break',chain_break(200,130,1.6))
stage('what-if-imagine',''.join(note(100+(k%3)*70,60+(k//3)*80,58,58,[G,BL,OR,BL,G,PK][k],[-5,3,-2,4,-3,5][k],0) for k in range(6)))
stage('what-if-next-steps',rocket(200,130,2.0,R))
print('ok')
