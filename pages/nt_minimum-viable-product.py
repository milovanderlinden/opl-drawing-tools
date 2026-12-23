import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; TQ="#3bb3c3"
def wheel(x,y,r,c=D): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="{max(3,r*.28):.0f}"/>'
def skate(x,y,s=1): return f'<path d="M{x-60*s:.0f} {y-14*s:.0f} Q{x-70*s:.0f} {y-30*s:.0f} {x-56*s:.0f} {y-26*s:.0f} H{x+56*s:.0f} Q{x+70*s:.0f} {y-30*s:.0f} {x+60*s:.0f} {y-14*s:.0f}" {st(10*s,OR)}/>'+wheel(x-38*s,y,10*s)+wheel(x+38*s,y,10*s)
def scooter(x,y,s=1): return f'<path d="M{x-50*s:.0f} {y-14*s:.0f} H{x+30*s:.0f} L{x+44*s:.0f} {y-90*s:.0f} M{x+28*s:.0f} {y-90*s:.0f} H{x+60*s:.0f}" {st(9*s,TQ)}/>'+wheel(x-50*s,y,13*s)+wheel(x+46*s,y,13*s)
def bike(x,y,s=1): return wheel(x-48*s,y,30*s)+wheel(x+48*s,y,30*s)+f'<path d="M{x-48*s:.0f} {y} L{x-10*s:.0f} {y-50*s:.0f} H{x+34*s:.0f} L{x+48*s:.0f} {y} M{x-10*s:.0f} {y-50*s:.0f} L{x+4*s:.0f} {y} L{x+34*s:.0f} {y-50*s:.0f} M{x+30*s:.0f} {y-50*s:.0f} L{x+24*s:.0f} {y-72*s:.0f} H{x+44*s:.0f} M{x-16*s:.0f} {y-62*s:.0f} H{x-2*s:.0f}" {st(7*s,G)}/>'
def car(x,y,s=1): return f'<path d="M{x-80*s:.0f} {y-14*s:.0f} V{y-44*s:.0f} Q{x-78*s:.0f} {y-52*s:.0f} {x-60*s:.0f} {y-54*s:.0f} L{x-40*s:.0f} {y-86*s:.0f} H{x+34*s:.0f} L{x+56*s:.0f} {y-54*s:.0f} Q{x+80*s:.0f} {y-52*s:.0f} {x+82*s:.0f} {y-40*s:.0f} V{y-14*s:.0f}Z" fill="{B}"/><path d="M{x-30*s:.0f} {y-76*s:.0f} H{x-4*s:.0f} V{y-56*s:.0f} H{x-44*s:.0f}Z M{x+4*s:.0f} {y-76*s:.0f} H{x+28*s:.0f} L{x+42*s:.0f} {y-56*s:.0f} H{x+4*s:.0f}Z" fill="#cfe3ff"/>'+wheel(x-46*s,y-10*s,18*s)+wheel(x+48*s,y-10*s,18*s)
def smile(x,y,r,c=Y,joy=None):
    if joy is not None: # 0 = a slight smile, 1 = a wide open grin
        w=r*(.22+.48*joy); d=r*(.18+.62*joy); top=y+r*(.22-.08*joy)
        mouth=f'<path d="M{x-w:.0f} {top:.0f} Q{x} {top+d*2:.0f} {x+w:.0f} {top:.0f}' + (f'Z" fill="{D}"/>' if joy>.5 else f'" {st(max(3,r*.1),D)}/>')
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x-r*.35:.0f}" cy="{y-r*.22:.0f}" r="{r*.12:.0f}" fill="{D}"/><circle cx="{x+r*.35:.0f}" cy="{y-r*.22:.0f}" r="{r*.12:.0f}" fill="{D}"/>'+mouth
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x-r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.12:.0f}" fill="{D}"/><circle cx="{x+r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.12:.0f}" fill="{D}"/><path d="M{x-r*.45:.0f} {y+r*.2:.0f} Q{x} {y+r*.65:.0f} {x+r*.45:.0f} {y+r*.2:.0f}" {st(max(3,r*.1),D)}/>'
# header: a product grows step by step, each version usable, each with a happy user
o=f'<path d="M420 612 H1180" {st(6,"#c7d3df")}/>'
xs=(500,670,855,1060)
for k,(f,x) in enumerate(zip((skate,scooter,bike,car),xs)):
    o+=f(x,600,1.05)+smile(x,420,40,joy=k/3)
    if k<3: o+=arrow(x+52,420,xs[k+1]-52,420,"#9aa7b5",6)
header('minimum-viable-product-illustration',safe(o,1.0,800,490))
# panel: minimum and viable overlap
o=f'<circle cx="480" cy="400" r="250" fill="#fde2e2" stroke="#d6334a" stroke-width="10"/><circle cx="720" cy="400" r="250" fill="#dff3d8" stroke="{G}" stroke-width="10"/>'
o+=f'<path d="M600 181 A250 250 0 0 1 600 619 A250 250 0 0 1 600 181Z" fill="{Y}"/>'
o+=f'<rect x="300" y="350" width="80" height="80" rx="8" fill="none" stroke="#d6334a" stroke-width="7" stroke-dasharray="12 9"/>'+bad(390,345,22)
o+=''.join(f'<rect x="{800+(k%3)*52}" y="{320+(k//3)*52}" width="42" height="42" rx="6" fill="{G}" opacity=".8"/>' for k in range(9))
o+=f'<rect x="572" y="370" width="56" height="56" rx="8" fill="#fff" stroke="{D}" stroke-width="6"/>'+ok(600,480,30)
panel('minimum-viable-product-overlap',o)
# stages
def target(x,y,r,c="#d6334a"): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r*f:.0f}" fill="{c if k%2==0 else "#fff"}"/>' for k,f in enumerate((1,.7,.4)))
stage('minimum-viable-product-objectives', target(200,130,70)+arrow(310,60,215,122,D,7))
fitstage('minimum-viable-product-problems', person(140,200,1.1,"#ec6624")+qmark(270,120,1.1,B))
stage('minimum-viable-product-choose', ''.join(f'<rect x="{60+(k%4)*45}" y="{60+(k//4)*50}" width="34" height="38" rx="5" fill="{(Y,PK,LG,"#9ec5ff")[k%4]}"/>' for k in range(8))+arrow(250,130,290,130,D,7)+f'<rect x="300" y="100" width="34" height="38" rx="5" fill="{Y}"/><rect x="340" y="100" width="34" height="38" rx="5" fill="{LG}"/>')
stage('minimum-viable-product-plan', board2(90,40,220,180,3,{0:(Y,PK),1:(LG,),2:()}))
stage('minimum-viable-product-feedback', f'<path d="M150 70 A70 70 0 1 1 90 160" {st(10,B)}/><path d="M78 140 L90 172 L118 152" {st(10,B)}/>'+skate(160,150,.8)+speech(310,110,.9,"#fff",B)+smile(310,105,18))
print('ok')
