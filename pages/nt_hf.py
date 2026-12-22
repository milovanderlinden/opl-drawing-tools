import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"; PU="#c9a7e0"
def sun(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{Y}"/>'+''.join(f'<path d="M{x+(r+12)*math.cos(math.radians(a)):.0f} {y+(r+12)*math.sin(math.radians(a)):.0f} L{x+(r+30)*math.cos(math.radians(a)):.0f} {y+(r+30)*math.sin(math.radians(a)):.0f}" {st(max(5,r/6),Y)}/>' for a in range(0,360,45))
def cloud(x,y,s=1,c="#8aa0b8",rain=True):
    o=f'<path d="M{x-70*s:.0f} {y+30*s:.0f} Q{x-100*s:.0f} {y+30*s:.0f} {x-95*s:.0f} {y:.0f} Q{x-90*s:.0f} {y-30*s:.0f} {x-55*s:.0f} {y-25*s:.0f} Q{x-40*s:.0f} {y-65*s:.0f} {x:.0f} {y-60*s:.0f} Q{x+40*s:.0f} {y-60*s:.0f} {x+50*s:.0f} {y-25*s:.0f} Q{x+95*s:.0f} {y-25*s:.0f} {x+95*s:.0f} {y+5*s:.0f} Q{x+95*s:.0f} {y+30*s:.0f} {x+65*s:.0f} {y+30*s:.0f}Z" fill="{c}"/>'
    if rain: o+=''.join(f'<path d="M{x+dx*s:.0f} {y+46*s:.0f} l{-8*s:.0f} {22*s:.0f}" {st(6*s,BL)}/>' for dx in (-40,0,40))
    return o
def board(x,y,w,h,hn,fn,s=1,hc=(LG,Y,PK),fc=(BL,PU,"#b9c6d3"),marks=None):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{14*s:.0f}" fill="{B}"/></g><path d="M{x+w/2:.0f} {y+20*s:.0f} V{y+h-20*s:.0f}" {st(8*s,G)}/>'
    o+=sun(x+w/4,y+70*s,28*s)+cloud(x+3*w/4,y+70*s,.55*s,"#8aa0b8",False)
    for side,n,cols in ((0,hn,hc),(1,fn,fc)):
        for k,(dx,dy) in enumerate(n):
            nx=x+side*w/2+dx*s; ny=y+dy*s
            o+=f'<rect x="{nx:.0f}" y="{ny:.0f}" width="{70*s:.0f}" height="{64*s:.0f}" rx="{4*s:.0f}" fill="{cols[k%3]}" transform="rotate({[-3,2,-1,3][k%4]} {nx+35*s:.0f} {ny+32*s:.0f})"/>'
            if marks and (side,k) in marks:
                m=marks[(side,k)]
                if m=='ok': o+=ok(nx+64*s,ny+4*s,18*s)
                if m=='gone': o+=f'<rect x="{nx-4*s:.0f}" y="{ny-4*s:.0f}" width="{78*s:.0f}" height="{72*s:.0f}" fill="{B}" opacity=".7"/>'
                if m=='warn': o+=excl(nx+64*s,ny+4*s,18*s,P)
    return o
HN=[(40,150),(150,170),(70,260),(170,280)]; FN=[(40,160),(140,150),(90,270)]
# header
o=board(440,240,720,520,HN,FN,1.6) if False else ''
o=board(420,210,760,560,[(50,150),(170,170),(70,280),(200,300)],[(50,160),(170,150),(110,290)],1.2)
header('hopes-and-fears-illustration',o)
# themes panel
o=board(80,80,1040,640,[(80,170),(200,190),(90,330),(220,350),(270,250)],[(70,170),(190,160),(110,340),(240,350)],1.45)
o+=f'<ellipse cx="319" cy="387" rx="160" ry="86" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="14 10"/><ellipse cx="839" cy="366" rx="172" ry="86" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="14 10"/>'
panel('hopes-and-fears-themes',o)
# later panel
o=board(80,80,1040,640,[(80,170),(200,190),(90,330),(220,350),(270,250)],[(70,170),(190,160),(110,340),(240,350)],1.45,marks={(0,0):'ok',(0,1):'ok',(0,3):'ok',(1,1):'gone',(1,2):'gone',(1,0):'warn'})
panel('hopes-and-fears-later',o)
# stages
stage('hopes-and-fears-safe', shield(200,130,1.4,G))
stage('hopes-and-fears-board', board(100,40,200,180,[],[],.4))
stage('hopes-and-fears-write', f'<rect x="130" y="70" width="110" height="100" rx="6" fill="{LG}"/>'+marker(250,150,1.0))
stage('hopes-and-fears-place', board(110,40,180,180,[(30,110),(110,110)],[(40,110)],.4))
stage('hopes-and-fears-discuss', group(200,80,B,1.2)+speech(320,70,.6,"#fff",G))
stage('hopes-and-fears-revisit', board(90,40,180,180,[(30,110),(110,110)],[(40,110)],.4,marks={(0,0):'ok',(1,0):'gone'})+f'<path d="M300 90 A40 40 0 1 1 296 170" {st(7,G)}/><path d="M282 176 L306 182 L300 158Z" fill="{G}"/>')
print('ok')
