import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
def rings(x,y,R0,s=1,notes=True):
    o=''
    for k,(r,c) in enumerate(((1.0,R),(.76,G),(.52,BL),(.28,B))):
        o+=f'<circle cx="{x}" cy="{y}" r="{R0*r:.0f}" fill="{["#fdeee8","#eaf5e0","#e3f1fb","#fff"][k]}" stroke="{c}" stroke-width="{7*s:.0f}"/>'
    if notes:
        import random; random.seed(3)
        ns=40*s
        for k,(rr,n,c) in enumerate(((.14,1,Y),(.40,4,Y),(.64,5,Y),(.88,6,Y))):
            for j in range(n):
                a=2*math.pi*j/n+k*.6
                nx=x+R0*rr*math.cos(a)*(1 if k else 0); ny=y+R0*rr*math.sin(a)*(1 if k else 0)
                o+=note(nx-ns/2,ny-ns/2,ns,ns,[Y,PK,BL,G][k],random.choice([-6,-3,3,6]),0)
    return o
header('whole-product-plotting-illustration',rings(800,500,320,1.0))
#,f'<circle cx="200" cy="130" r="90" fill="#fff" stroke="{B}" stroke-width="8"/>'+box(200,130,.9) if 'box' in globals() else '')

def ring_icon(c,inner):
    return f'<circle cx="200" cy="130" r="100" fill="#fff" stroke="{c}" stroke-width="10"/>'+inner
stage('whole-product-plotting-generic',ring_icon(B,f'<rect x="160" y="95" width="80" height="70" rx="8" fill="{Y}" stroke="{B}" stroke-width="6"/>'))
stage('whole-product-plotting-expected',ring_icon(BL,check(200,135,2.6,G,14)))
stage('whole-product-plotting-augmented',ring_icon(G,f'<path d="M200 90 V170 M160 130 H240" {st(16,G)}/>'))
stage('whole-product-plotting-potential',ring_icon(R,rocket(200,135,1.3,R)))
print('ok')
