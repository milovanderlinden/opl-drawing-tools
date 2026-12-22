import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; MARS="#c1440e"; MARS2="#e0703a"; SKY="#1d2a4d"
def brick(x,y,w,h,c,n=None):
    n=n or max(1,int(w//34)); g=w/n
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/>'
    return o+''.join(f'<rect x="{x+i*g+g*.2:.0f}" y="{y-9}" width="{g*.6:.0f}" height="10" rx="3" fill="{c}"/>' for i in range(n))
o=f'<rect x="440" y="200" width="720" height="600" rx="26" fill="{SKY}"/>'
o+=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".85"/>' for x,y,r in ((520,260,4),(610,320,3),(700,240,5),(980,260,4),(1100,330,3),(880,300,3),(560,400,3),(1120,430,4)))
o+=f'<clipPath id="cl"><rect x="440" y="200" width="720" height="600" rx="26"/></clipPath><g clip-path="url(#cl)"><ellipse cx="800" cy="1060" rx="620" ry="420" fill="{MARS}"/><ellipse cx="640" cy="700" rx="60" ry="14" fill="{MARS2}" opacity=".6"/><ellipse cx="1000" cy="740" rx="80" ry="16" fill="{MARS2}" opacity=".6"/></g>'
# colony of bricks
o+=brick(560,640,90,50,"#1e88e5")+brick(575,590,60,50,"#fdd835")
o+=brick(690,620,150,70,"#e53935")+brick(720,560,90,60,"#43a047")+brick(745,505,40,55,"#fdd835",1)
o+=brick(880,630,110,60,"#8e24aa")+brick(900,580,70,50,"#1e88e5")
o+=f'<path d="M650 690 H690 M840 680 H880" {st(10,"#9aa7b5")}/>'
o+=f'<g transform="rotate(30 1040 360)">'+rocket(1040,360,1.6,"#fff")+'</g>'
o+=f'<rect x="1010" y="610" width="60" height="44" rx="4" fill="{Y}"/><rect x="1060" y="650" width="60" height="44" rx="4" fill="{BL}"/>'
header('lego-labs-illustration',o)
print('ok')
