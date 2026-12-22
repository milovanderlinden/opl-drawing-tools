import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
DG="#5d6f8f"
def cloud(x,y,s=1,c="#c9d1dc"):
    return ''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{r*s:.0f}" fill="{c}"/>' for dx,dy,r in ((-30,6,26),(0,-8,32),(32,4,26),(0,16,24)))
def bulb(x,y,s=1):
    o=f'<circle cx="{x}" cy="{y}" r="{46*s:.0f}" fill="{Y}" stroke="#1f2d3d" stroke-width="{7*s:.0f}"/>'
    o+=f'<rect x="{x-22*s:.0f}" y="{y+40*s:.0f}" width="{44*s:.0f}" height="{36*s:.0f}" rx="{6*s:.0f}" fill="#fff" stroke="#1f2d3d" stroke-width="{7*s:.0f}"/>'
    o+=''.join(f'<path d="M{x+math.cos(a)*62*s:.0f} {y+math.sin(a)*62*s:.0f} L{x+math.cos(a)*80*s:.0f} {y+math.sin(a)*80*s:.0f}" {st(7*s,"#f2c14e")}/>' for a in [math.radians(d) for d in (-150,-115,-90,-65,-30,180,0)])
    return o
def dd(cx,cy,hw,h,s=1,clouds=True):
    # two diamonds: left centred at cx-hw/2-gap, right at cx+...
    o=''
    g=52*s
    for k,sign in enumerate((-1,1)):
        mx=cx+sign*(g+hw/2)
        lx,rx=mx-hw/2,mx+hw/2
        o+=f'<path d="M{lx:.0f} {cy} L{mx:.0f} {cy-h/2:.0f} L{rx-14*s:.0f} {cy-14*s:.0f} M{rx-14*s:.0f} {cy+14*s:.0f} L{mx:.0f} {cy+h/2:.0f} L{lx:.0f} {cy}" fill="none" stroke="{DG}" stroke-width="{22*s:.0f}" stroke-linejoin="round" stroke-linecap="round"/>' if k==0 else f'<path d="M{lx+14*s:.0f} {cy-14*s:.0f} L{mx:.0f} {cy-h/2:.0f} L{rx:.0f} {cy} L{mx:.0f} {cy+h/2:.0f} L{lx+14*s:.0f} {cy+14*s:.0f}" fill="none" stroke="{DG}" stroke-width="{22*s:.0f}" stroke-linejoin="round" stroke-linecap="round"/>'
        o+=f'<path d="M{mx:.0f} {cy-h/2+40*s:.0f} V{cy+h/2-40*s:.0f}" {st(8*s,"#f2d34e")}/>'
        if clouds: o+=cloud(mx-hw*.24,cy,.9*s)+cloud(mx+hw*.24,cy,.9*s)
    ax,bx=cx-g-hw-4*s,cx+g+hw+4*s
    o+=f'<rect x="{ax-26*s:.0f}" y="{cy-26*s:.0f}" width="{52*s:.0f}" height="{52*s:.0f}" rx="{11*s:.0f}" fill="#1f2d3d" transform="rotate(45 {ax:.0f} {cy})"/>'
    o+=f'<rect x="{bx-26*s:.0f}" y="{cy-26*s:.0f}" width="{52*s:.0f}" height="{52*s:.0f}" rx="{11*s:.0f}" fill="#1f2d3d" transform="rotate(45 {bx:.0f} {cy})"/>'
    o+=f'<circle cx="{ax:.0f}" cy="{cy}" r="{10*s:.0f}" fill="#fff"/>'+check(bx,cy,.85*s,"#fff",8*s)
    o+=bulb(cx,cy-14*s,.8*s)
    return o

header('double-diamond-illustration',dd(800,500,310,300,1))

# stages: the four phases, each a half diamond
def half(kind,icon):
    if kind=='div': d=f'M70 130 L330 40 M70 130 L330 220'
    else: d=f'M70 40 L330 130 M70 220 L330 130'
    return f'<path d="{d}" {st(16,DG)}/>'+icon
stage('double-diamond-discover', half('div', ''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>' for x,y,c in ((170,130,BL),(230,95,LG),(250,165,PK),(290,120,Y),(295,180,BL),(210,145,OR)))))
stage('double-diamond-define', half('con', cloud(180,130,.9)+f'<circle cx="300" cy="130" r="20" fill="{R}"/>'))
stage('double-diamond-develop', half('div', bulb(180,130,.45)+''.join(sketch_ if False else f'<rect x="{240+(k%2)*45}" y="{75+(k//2)*45}" width="34" height="34" rx="5" fill="#fff" stroke="{B}" stroke-width="5"/>' for k in range(6))))
stage('double-diamond-deliver', half('con', ''.join(f'<rect x="{110+k*30}" y="{100+(k%2)*28}" width="26" height="26" rx="4" fill="#fff" stroke="{B}" stroke-width="5"/>' for k in range(3))+ok(310,130,30)))
print('ok')
