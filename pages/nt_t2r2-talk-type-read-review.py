import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
C4=[Y,BL,PK,OR]
def talk(x,y,s): return speech(x-18*s,y-8*s,1.1*s,"#fff",B)+f'<g transform="translate({2*x+36*s:.0f},0) scale(-1,1)">'+speech(x+18*s,y+30*s,.9*s,"#fff",B)+'</g>'
def kbd(x,y,s): return f'<rect x="{x-60*s:.0f}" y="{y-30*s:.0f}" width="{120*s:.0f}" height="{60*s:.0f}" rx="{8*s:.0f}" fill="{B}"/>'+''.join(f'<rect x="{x-50*s+(k%7)*14.5*s:.0f}" y="{y-20*s+(k//7)*14*s:.0f}" width="{10*s:.0f}" height="{9*s:.0f}" rx="2" fill="#fff"/>' for k in range(21))+f'<rect x="{x-30*s:.0f}" y="{y+22*s:.0f}" width="{60*s:.0f}" height="0" fill="#fff"/>'
def readp(x,y,s): return person(x,y-36*s,.8*s,B)+f'<path d="M{x-46*s:.0f} {y+4*s:.0f} L{x} {y+16*s:.0f} L{x+46*s:.0f} {y+4*s:.0f} V{y+48*s:.0f} L{x} {y+60*s:.0f} L{x-46*s:.0f} {y+48*s:.0f}Z" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" stroke-linejoin="round"/><path d="M{x} {y+16*s:.0f} V{y+60*s:.0f}" stroke="{B}" stroke-width="{4*s:.0f}"/>'
def review(x,y,s):
    o=mag(x-8*s,y-8*s,int(34*s),B)
    cx,cy,r=x-8*s,y-8*s,18*s
    pts=' '.join(f'{cx+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f},{cy-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))
    return o+f'<polygon points="{pts}" fill="{Y}"/>'
ICONS=[talk,kbd,readp,review]
# header: video call with four tiles, each a phase colour band
o=f'<rect x="440" y="190" width="720" height="460" rx="22" fill="{B}" filter="url(#sh)"/><rect x="462" y="212" width="676" height="416" rx="12" fill="#eef2f6"/>'
for k in range(4):
    x=480+(k%2)*334; y=228+(k//2)*200
    o+=f'<rect x="{x}" y="{y}" width="306" height="184" rx="10" fill="#fff"/><rect x="{x}" y="{y}" width="306" height="16" rx="8" fill="{C4[k]}"/>'+ICONS[k](x+153,y+104,1.1)
o+=f'<rect x="740" y="670" width="120" height="24" rx="8" fill="#3f5f80"/>'
header('t2r2-talk-type-read-review-illustration',safe(o,1.0,800,450))
for k,n in enumerate(('talk','type','read','review')):
    stage('t2r2-talk-type-read-review-'+n,f'<circle cx="200" cy="130" r="100" fill="#fff" stroke="{C4[k]}" stroke-width="12"/>'+ICONS[k](200,130,1.2))
# panel: timeboxed sequence
o=''
for k in range(4):
    x=170+k*290
    o+=f'<circle cx="{x}" cy="330" r="110" fill="#fff" stroke="{C4[k]}" stroke-width="14" filter="url(#sh)"/>'+ICONS[k](x,330,1.4)
    o+=ptimer(x,560,50,[.3,.5,.4,.6][k])
    if k<3: o+=f'<path d="M{x+124} 330 H{x+166}" {st(9,B)}/><path d="M{x+150} 314 L{x+168} 330 L{x+150} 346" {st(9,B)}/>'
panel('t2r2-talk-type-read-review-timebox',o)
print('ok')
