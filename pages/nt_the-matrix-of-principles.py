import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
def matrix(cx,cy,w,h,s=1,dots=True,shade=False,icons=False,seed=4,outlier=False):
    o=''
    if shade:
        for qx,qy,c in ((0,0,OR),(1,0,LG),(0,1,"#e3e9f0"),(1,1,Y)):
            o+=f'<rect x="{cx-w/2+qx*w/2:.0f}" y="{cy-h/2+qy*h/2:.0f}" width="{w/2:.0f}" height="{h/2:.0f}" fill="{c}" opacity=".45"/>'
    o+=arrow(int(cx-w/2),int(cy),int(cx+w/2),int(cy),B,int(7*s))+arrow(int(cx),int(cy+h/2),int(cx),int(cy-h/2),B,int(7*s))
    if icons:
        o+=thumb(cx+w/2+50*s,cy,True,1.0*s,G)+thumb(cx-w/2-50*s,cy,False,1.0*s,P)
        o+=gear(int(cx),int(cy-h/2-46*s),int(30*s),G,8,'#fff')+gear(int(cx),int(cy+h/2+46*s),int(30*s),"#9aa7b5",8,'#fff')+f'<path d="M{cx-34*s:.0f} {cy+h/2+80*s:.0f} L{cx+34*s:.0f} {cy+h/2+12*s:.0f}" {st(7*s,P)}/>'
    if dots:
        random.seed(seed)
        cols=[G,R,B,"#9b59b6"]
        for c in cols:
            for k in range(5):
                x=cx+random.uniform(-.45,.45)*w; y=cy+random.uniform(-.45,.45)*h
                if abs(x-cx)<12*s or abs(y-cy)<12*s: continue
                o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{11*s:.0f}" fill="{c}"/>'
    if outlier:
        o+=f'<circle cx="{cx-w*.38:.0f}" cy="{cy+h*.36:.0f}" r="{24*s:.0f}" fill="none" stroke="{R}" stroke-width="{5*s:.0f}" stroke-dasharray="{8*s:.0f} {6*s:.0f}"/><circle cx="{cx-w*.38:.0f}" cy="{cy+h*.36:.0f}" r="{11*s:.0f}" fill="{R}"/>'
    return o
o=f'<rect x="470" y="200" width="660" height="520" rx="14" fill="#fff" stroke="{B}" stroke-width="6" filter="url(#sh)"/>'+matrix(800,460,560,430,1.2)+group(1180,700,SKIN[1],1.1) if False else f'<rect x="480" y="190" width="640" height="540" rx="14" fill="#fff" stroke="{B}" stroke-width="6" filter="url(#sh)"/>'+matrix(800,460,540,440,1.2)
header('the-matrix-of-principles-illustration',safe(o,1.0,800,460))
panel('the-matrix-of-principles-quadrants',matrix(600,400,700,500,1.3,False,True,True))
def stg(n,b): stage('the-matrix-of-principles-'+n,b)
stg('draw',matrix(200,130,260,190,.6,False)+marker(340,60,.7) if False else matrix(200,130,260,190,.6,False))
stg('place',matrix(200,130,260,190,.6,True,False,False,7))
stg('outliers',matrix(160,130,220,190,.55,True,False,False,7,True)+speech(330,70,.8,"#fff",B))
stg('ideas',group(170,130,SKIN[1],1.3)+f'<circle cx="300" cy="80" r="40" fill="{Y}"/><rect x="285" y="122" width="30" height="20" rx="4" fill="{B}"/>'+''.join(f'<path d="M{300+60*__import__("math").cos(a):.0f} {80+60*__import__("math").sin(a):.0f} L{300+76*__import__("math").cos(a):.0f} {80+76*__import__("math").sin(a):.0f}" {st(5,Y)}/>' for a in (-2.6,-2.0,-1.57,-1.1,-0.5)))
print('ok')
