import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def bubble(x,y,w,h,s,inner):
    return f'<path d="M{x-w/2:.0f} {y-h/2:.0f} H{x+w/2:.0f} V{y+h/2:.0f} H{x-w*.1:.0f} L{x-w*.3:.0f} {y+h/2+26*s:.0f} V{y+h/2:.0f} H{x-w/2:.0f}Z" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" stroke-linejoin="round"/>'+inner
def sym(k,x,y,r,c):
    if k==0: return f'<rect x="{x-r:.0f}" y="{y-r:.0f}" width="{2*r:.0f}" height="{2*r:.0f}" rx="{r*.2:.0f}" fill="{c}"/>'
    if k==1: return f'<circle cx="{x}" cy="{y}" r="{r:.0f}" fill="{c}"/>'
    return f'<path d="M{x} {y-r*1.1:.0f} L{x+r*1.1:.0f} {y+r*.8:.0f} H{x-r*1.1:.0f}Z" fill="{c}"/>'
def book(x,y,w,h,s,entries=3):
    o=f'<path d="M{x} {y} Q{x+w*.25:.0f} {y-14*s:.0f} {x+w/2:.0f} {y} Q{x+w*.75:.0f} {y-14*s:.0f} {x+w} {y} V{y+h} Q{x+w*.75:.0f} {y+h-14*s:.0f} {x+w/2:.0f} {y+h} Q{x+w*.25:.0f} {y+h-14*s:.0f} {x} {y+h}Z" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" stroke-linejoin="round" filter="url(#sh)"/><path d="M{x+w/2:.0f} {y} V{y+h}" {st(4*s,B)}/>'
    for k in range(entries):
        ey=y+h*(.22+k*.27)
        o+=sym(k,x+w*.12,ey,w*.04,[G,BL,OR][k])+''.join(f'<rect x="{x+w*.2:.0f}" y="{ey-w*.03+j*w*.035:.0f}" width="{w*[.24,.18][j]:.0f}" height="{w*.018:.0f}" rx="2" fill="#9aa7b5"/>' for j in range(2))
        o+=''.join(f'<rect x="{x+w*.56:.0f}" y="{ey-w*.03+j*w*.035:.0f}" width="{w*[.34,.28][j]:.0f}" height="{w*.018:.0f}" rx="2" fill="#c7d3df"/>' for j in range(2))
    return o
o=person(480,560,1.2,SKIN[1])+bubble(500,380,130,100,1.0,sym(0,500,380,30,G))
o+=person(1120,560,1.2,SKIN[3])+bubble(1100,380,130,100,1.0,sym(1,1100,380,30,G))
o+=book(650,330,300,240,1.0)+arrow(590,470,635,460,G,7)+arrow(1010,470,965,460,G,7)
header('ubiquitous-language-illustration',safe(o,1.0,800,460))
panel('ubiquitous-language-glossary',book(220,150,760,500,2.0))
def stg(n,b): stage('ubiquitous-language-'+n,b)
stg('collect',''.join(note(50+k*55,60+(k%2)*20,45,45,OR,(-3,2,-2,3,0)[k],0) for k in range(5))+mag(320,170,30,R))
stg('define',book(100,60,200,150,.6))
stg('validate',group(150,110,SKIN[1],1.2)+book(240,60,120,90,.35,2)+ok(350,170,22))
stg('iterate',f'<path d="M260 60 A80 80 0 1 1 140 60" {st(10,G)}/><path d="M246 36 L266 62 L236 72" {st(10,G)}/>'+book(160,100,80,60,.25,2))
print('ok')
