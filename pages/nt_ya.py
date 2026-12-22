import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def bub(x,y,s,c="#fff",edge=B): return f'<path d="M{x-80*s:.0f} {y-50*s:.0f} H{x+80*s:.0f} V{y+40*s:.0f} H{x-20*s:.0f} L{x-50*s:.0f} {y+75*s:.0f} L{x-45*s:.0f} {y+40*s:.0f} H{x-80*s:.0f}Z" fill="{c}" stroke="{edge}" stroke-width="{6*s:.0f}" stroke-linejoin="round" filter="url(#sh)"/>'
def plus(x,y,s=1,c=G): return f'<path d="M{x-22*s:.0f} {y} H{x+22*s:.0f} M{x} {y-22*s:.0f} V{y+22*s:.0f}" {st(10*s,c)}/>'
def tower(x,y,s=1,n=5):
    cols=[BL,Y,PK,G,OR,P]
    o=''
    for k in range(n):
        w=(200-k*22)*s; h=50*s
        o+=f'<rect x="{x-w/2+((k%2)*2-1)*6*s:.0f}" y="{y-(k+1)*h:.0f}" width="{w:.0f}" height="{h-4*s:.0f}" rx="{8*s:.0f}" fill="{cols[k%6]}" stroke="{B}" stroke-width="{4*s:.0f}"/>'
    o+=f'<circle cx="{x}" cy="{y-n*50*s-34*s:.0f}" r="{24*s:.0f}" fill="{Y}" stroke="{B}" stroke-width="{4*s:.0f}"/>'
    return o
H=tower(800,780,1.2,5)+person(560,690,1.5,SKIN[0])+person(1040,690,1.5,SKIN[2])+person(640,800,1.2,SKIN[1]) if False else tower(800,800,1.15,6)+person(570,720,1.5,SKIN[0])+person(1030,720,1.5,SKIN[2])
H+=bub(560,380,.8)+plus(560,370,1.2)+bub(1040,330,.8)+plus(1040,320,1.2)
header('yes-and-illustration',H)
stage('yes-and-no',bub(200,120,1.1)+cross(200,108,1.6,R,12))
stage('yes-and-yes-but',bub(200,120,1.1)+check(170,108,1.0,G,10)+f'<path d="M215 108 h40" {st(10,Y)}/>')
stage('yes-and-yes-and',bub(200,120,1.1)+check(165,108,1.0,G,10)+plus(240,108,1.0,G))
P_=tower(600,700,1.6,6)
for k,(x,y,sk) in enumerate(((230,540,0),(390,630,1),(830,630,2),(980,540,3))):
    P_+=person(x,y,1.4,SKIN[sk])
P_+=bub(230,330,.75)+plus(230,320,1.1)+bub(980,330,.75)+plus(980,320,1.1)
panel('yes-and-building',P_)
print('ok')
