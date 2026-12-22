import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"
def star(x,y,r,c=Y): 
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.cos(math.radians(-90+k*36)):.0f},{y+(r if k%2==0 else r*.45)*math.sin(math.radians(-90+k*36)):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}" stroke="#d9a400" stroke-width="{max(2,r/10):.0f}" stroke-linejoin="round"/>'
def matrix(x,y,w,h,s=1,icons=True,notes=True,hi=True):
    hw,hh=w/2,h/2
    o=f'<rect x="{x}" y="{y}" width="{hw:.0f}" height="{hh:.0f}" fill="#d5dbe2"/>'   # holy cow (top-left)
    o+=f'<rect x="{x+hw:.0f}" y="{y}" width="{hw:.0f}" height="{hh:.0f}" fill="#fff1c9"/>'  # how
    o+=f'<rect x="{x}" y="{y+hh:.0f}" width="{hw:.0f}" height="{hh:.0f}" fill="#d6e8f7"/>'  # now
    o+=f'<rect x="{x+hw:.0f}" y="{y+hh:.0f}" width="{hw:.0f}" height="{hh:.0f}" fill="#dcefc6"/>'  # wow
    if hi: o+=f'<rect x="{x+hw+6:.0f}" y="{y+hh+6:.0f}" width="{hw-12:.0f}" height="{hh-12:.0f}" fill="none" stroke="{G}" stroke-width="{8*s:.0f}" rx="8"/>'
    o+=f'<path d="M{x} {y+h+4:.0f} V{y-30*s:.0f}" {st(12*s,D)}/><path d="M{x-18*s:.0f} {y-20*s:.0f} L{x} {y-52*s:.0f} L{x+18*s:.0f} {y-20*s:.0f}Z" fill="{D}"/>'
    o+=f'<path d="M{x-4} {y+h:.0f} H{x+w+30*s:.0f}" {st(12*s,D)}/><path d="M{x+w+20*s:.0f} {y+h-18*s:.0f} L{x+w+52*s:.0f} {y+h:.0f} L{x+w+20*s:.0f} {y+h+18*s:.0f}Z" fill="{D}"/>'
    if icons:
        o+=f'<circle cx="{x+hw*.5:.0f}" cy="{y+hh*.5:.0f}" r="{40*s:.0f}" fill="#8aa0b8"/>'+cross(x+hw*.5,y+hh*.5,1.6*s,"#fff",9*s)
        o+=qmark(x+hw*1.5,y+hh*.5,1.1*s,"#d9a400")
        o+=f'<circle cx="{x+hw*.5:.0f}" cy="{y+hh*1.5:.0f}" r="{40*s:.0f}" fill="{B}"/>'+check(x+hw*.5,y+hh*1.5,1.6*s,"#fff",9*s)
        o+=star(x+hw*1.5,y+hh*1.5,50*s)
    return o
# header
o=matrix(500,230,620,500,1.0)
header('how-now-wow-prioritization-matrix-illustration',o)
# panel: placing ideas
o=matrix(420,110,680,560,1.0,icons=False,hi=False)
notes=[(500,200,"#8aa0b8"),(620,520,B),(540,600,B),(830,230,"#d9a400"),(980,330,"#d9a400"),(840,470,G),(960,560,G),(900,600,G)]
for x,y,c in notes: o+=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="64" height="56" rx="5" fill="{ {"#8aa0b8":"#c7d3df",B:BL,"#d9a400":Y,G:LG}[c] }"/></g>'
for k in range(4): o+=f'<g filter="url(#sh)"><rect x="{70+(k%2)*90}" y="{220+(k//2)*90}" width="64" height="56" rx="5" fill="{[Y,PK,LG,BL][k]}"/></g>'
o+=arrow(260,320,380,320,OR2,10)
panel('how-now-wow-prioritization-matrix-placing',o)
# stages
stage('how-now-wow-prioritization-matrix-hard', f'<path d="M200 230 V40" {st(12,D)}/><path d="M184 54 L200 26 L216 54Z" fill="{D}"/><rect x="230" y="70" width="60" height="52" rx="5" fill="{Y}"/><path d="M250 96 H216" {st(5,GR)}/>')
stage('how-now-wow-prioritization-matrix-new', f'<path d="M70 200 H330" {st(12,D)}/><path d="M318 184 L346 200 L318 216Z" fill="{D}"/><rect x="230" y="110" width="60" height="52" rx="5" fill="{Y}"/><path d="M260 166 V196" {st(5,GR)}/>')
stage('how-now-wow-prioritization-matrix-choose', matrix(120,50,180,160,.32))
print('ok')
