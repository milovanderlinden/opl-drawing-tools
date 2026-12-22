import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def arr(x1,y,x2,c=B,w=7): return f'<path d="M{x1} {y} H{x2}" {st(w,c)}/><path d="M{x2-16} {y-12} L{x2+2} {y} L{x2-16} {y+12}" {st(w,c)}/>'
def target(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{R}" stroke-width="{r*.16:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.55:.0f}" fill="none" stroke="{R}" stroke-width="{r*.16:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.2:.0f}" fill="{R}"/>'
def system(x,y,w,h,s=1,parts=('in','out','sub','loop','purpose'),hl=None):
    o=''
    def H(k,body): return f'<g opacity="{1 if hl in (None,k) else .25}">{body}</g>'
    o+=H('boundary',f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{14*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{8*s:.0f}" filter="url(#sh)"/>')
    if 'sub' in parts:
        o+=H('sub',''.join(f'<rect x="{x+w*(.12+(k%2)*.44):.0f}" y="{y+h*(.14+(k//2)*.42):.0f}" width="{w*.32:.0f}" height="{h*.3:.0f}" rx="{8*s:.0f}" fill="{[BL,LG,Y,PK][k]}"/>' for k in range(4))+gear(x+w*.28,y+h*.29,int(20*s),"#fff")+gear(x+w*.72,y+h*.71,int(20*s),"#fff"))
    if 'in' in parts:
        o+=H('in',''.join(arr(x-110*s,y+h*(.2+k*.3),x-14*s,G,7*s) for k in range(3)))
    if 'out' in parts:
        o+=H('out',''.join(arr(x+w+14*s,y+h*(.3+k*.4),x+w+110*s,BL,8*s) for k in range(2)))
    if 'loop' in parts:
        o+=H('loop',f'<path d="M{x+w*.85:.0f} {y+h+20*s:.0f} C{x+w*.8:.0f} {y+h+110*s:.0f} {x+w*.2:.0f} {y+h+110*s:.0f} {x+w*.15:.0f} {y+h+24*s:.0f}" {st(8*s,P)}/><path d="M{x+w*.15-16*s:.0f} {y+h+44*s:.0f} L{x+w*.15:.0f} {y+h+22*s:.0f} L{x+w*.15+18*s:.0f} {y+h+42*s:.0f}" {st(8*s,P)}/>')
    if 'purpose' in parts:
        o+=H('purpose',target(x+w/2,y-70*s,48*s))
    return o
o=system(600,330,400,280,1.3)
header('system-diagram-illustration',safe(o,0.9,800,490))
sc=.62
for n in ('boundary','purpose','in','out','sub','loop'):
    stage('system-diagram-'+n,f'<g transform="translate(0,0)">'+system(125,88,150,88,sc,hl=n)+'</g>')
print('ok')
