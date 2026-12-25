import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
DG="#5d6f8f"
# The clouds are the Iconoir cloud, the bulb the Iconoir light-bulb (lib.lightbulb) and the diamonds the Iconoir rhombus.
CL="#9aa9bb"
def cloud(x,y,s=1,c=CL): return icon('cloud',x,y,110*s,c)
def bulb(x,y,s=1): return lightbulb(x,y,s)
def dd(cx,cy,hw,h,s=1,clouds=True):
    # two diamonds: left centred at cx-hw/2-gap, right at cx+...
    o=''
    g=52*s
    for k,sign in enumerate((-1,1)):
        mx=cx+sign*(g+hw/2)
        o+=icon('rhombus',mx,cy,hw*24/21.5,DG)
        o+=f'<path d="M{mx:.0f} {cy-h/2+40*s:.0f} V{cy+h/2-40*s:.0f}" {st(8*s,"#f2d34e")}/>'
        if clouds: o+=cloud(mx-hw*.24,cy,.9*s)+cloud(mx+hw*.24,cy,.9*s)
    ax,bx=cx-g-hw-4*s,cx+g+hw+4*s
    # The start and end markers: the Iconoir rhombus-arrow-right and check-circle (solid), the rhombus on a white shape that
    # shows through its cut-out (the check-circle part has its own).
    o+=f'<rect x="{ax-20*s:.0f}" y="{cy-20*s:.0f}" width="{40*s:.0f}" height="{40*s:.0f}" fill="#fff" transform="rotate(45 {ax:.0f} {cy})"/>'+icon('rhombus-arrow-right-solid',ax,cy,80*s,"#1f2d3d")
    o+=icon('check-circle-solid',bx,cy,64*s,"#1f2d3d")
    o+=bulb(cx,cy-10*s,1.1*s)
    return o

header('double-diamond-illustration',dd(800,500,310,300,1))

# stages: the four phases, each a half diamond
def half(kind,icon):
    if kind=='div': d=f'M70 130 L330 40 M70 130 L330 220'
    else: d=f'M70 40 L330 130 M70 220 L330 130'
    return f'<path d="{d}" {st(16,DG)}/>'+icon
stage('double-diamond-discover', half('div', ''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>' for x,y,c in ((170,130,BL),(230,95,LG),(250,165,PK),(290,120,Y),(295,180,BL),(210,145,OR)))))
stage('double-diamond-define', half('con', cloud(160,130,.85)+f'<circle cx="300" cy="130" r="20" fill="{R}"/>'))
stage('double-diamond-develop', half('div', bulb(198,124,.65)+''.join(sketch_ if False else f'<rect x="{240+(k%2)*45}" y="{75+(k//2)*45}" width="34" height="34" rx="5" fill="#fff" stroke="{B}" stroke-width="5"/>' for k in range(6))))
stage('double-diamond-deliver', half('con', ''.join(f'<rect x="{110+k*30}" y="{100+(k%2)*28}" width="26" height="26" rx="4" fill="#fff" stroke="{B}" stroke-width="5"/>' for k in range(3))+ok(310,130,30)))
print('ok')
