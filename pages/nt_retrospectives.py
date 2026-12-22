import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
NC=[Y,PK,LG,BL,OR]
SEA="#8fd3f4"
def boat(x,y,s=1): return (f'<path d="M{x-80*s:.0f} {y} H{x+80*s:.0f} L{x+56*s:.0f} {y+34*s:.0f} H{x-56*s:.0f}Z" fill="{B}"/>'
    f'<path d="M{x} {y-6*s:.0f} V{y-150*s:.0f}" {st(6*s,B)}/><path d="M{x+6*s:.0f} {y-146*s:.0f} L{x+80*s:.0f} {y-14*s:.0f} H{x+6*s:.0f}Z" fill="#fff" stroke="{B}" stroke-width="{3*s:.0f}"/><path d="M{x-6*s:.0f} {y-120*s:.0f} L{x-60*s:.0f} {y-14*s:.0f} H{x-6*s:.0f}Z" fill="#fff" stroke="{B}" stroke-width="{3*s:.0f}"/>')
def island(x,y,s=1): return f'<ellipse cx="{x}" cy="{y}" rx="{110*s:.0f}" ry="{30*s:.0f}" fill="#f2d79b"/><path d="M{x+10*s:.0f} {y-10*s:.0f} Q{x} {y-80*s:.0f} {x+20*s:.0f} {y-130*s:.0f}" {st(10*s,"#8a5a34")}/>'+''.join(f'<path d="M{x+20*s:.0f} {y-130*s:.0f} q{dx*s:.0f} {-30*s:.0f} {dx*2*s:.0f} {10*s:.0f}" {st(12*s,G)}/>' for dx in (-40,-20,20,40))
def rocks(x,y,s=1): return f'<path d="M{x-80*s:.0f} {y} L{x-50*s:.0f} {y-60*s:.0f} L{x-20*s:.0f} {y-30*s:.0f} L{x+10*s:.0f} {y-80*s:.0f} L{x+60*s:.0f} {y-20*s:.0f} L{x+80*s:.0f} {y}Z" fill="#7d8b99"/>'
def anchor(x,y,s=1): return f'<circle cx="{x}" cy="{y-50*s:.0f}" r="{12*s:.0f}" fill="none" stroke="{B}" stroke-width="{7*s:.0f}"/><path d="M{x} {y-38*s:.0f} V{y+40*s:.0f} M{x-50*s:.0f} {y+10*s:.0f} Q{x-40*s:.0f} {y+50*s:.0f} {x} {y+40*s:.0f} Q{x+40*s:.0f} {y+50*s:.0f} {x+50*s:.0f} {y+10*s:.0f} M{x-24*s:.0f} {y-20*s:.0f} H{x+24*s:.0f}" {st(7*s,B)}/>'
def wind(x,y,s=1): return ''.join(f'<path d="M{x} {y+k*30*s:.0f} H{x+(90-k*20)*s:.0f} q{20*s:.0f} 0 {20*s:.0f} {-14*s:.0f}" {st(6*s,"#9aa9b8")}/>' for k in range(3))
def board(x,y,w,h,cols,s=1,seed=1):
    import random; random.seed(seed)
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{12*s:.0f}" fill="#fff"/>'
    cw=w/cols
    for c in range(cols):
        if c: o+=f'<path d="M{x+c*cw:.0f} {y+20*s:.0f} V{y+h-20*s:.0f}" {st(4*s,"#c7d3df")}/>'
        for k in range(random.randint(2,4)):
            o+=note(round(x+c*cw+cw*.2+random.uniform(-6,6)*s),round(y+40*s+k*62*s),round(cw*.55),round(50*s),NC[c%5],random.choice([-4,-2,2,4]))
    return o
# header: team at a board, with a loop arrow
o=board(500,230,600,380,3,1.2,4)+group(640,700,SKIN[2],1.3)+group(960,700,SKIN[0],1.3)
o+=f'<path d="M470 300 Q400 470 470 640" {st(8,G)}/><path d="M452 622 L472 644 L490 618" {st(8,G)}/>'
o+=f'<path d="M1130 640 Q1200 470 1130 300" {st(8,G)}/><path d="M1112 318 L1132 296 L1150 322" {st(8,G)}/>'
header('retrospectives-illustration',safe(o,0.98,800,480))
# panel: sailboat
o=f'<path d="M0 470 Q100 450 200 470 T400 470 T600 470 T800 470 T1000 470 T1200 470 V800 H0Z" fill="{SEA}" opacity=".5"/>'
o+=island(230,470,1.2)+boat(640,470,1.4)+wind(860,180,1.3)+rocks(250,690,1.3)+anchor(780,640,1.2)+f'<path d="M700 520 Q760 560 776 580" {st(4,"#7d8b99")}/>'
o+=note(150,120,90,80,G,-4)+note(950,90,90,80,BL,4)+note(370,560,90,80,PK,-3)+note(900,560,90,80,Y,3)
panel('retrospectives-sailboat',o)
# stages: five phases
def phase(kind):
    if kind=='set': return person(200,120,1.1,SKIN[2])+speech(300,60,1.0,"#fff",B)+''.join(f'<circle cx="{50+k*40}" cy="210" r="14" fill="{c}"/>' for k,c in enumerate((G,Y,OR)))
    if kind=='gather': return board(60,30,280,200,3,.7,2)
    if kind=='insights': return note(90,80,80,70,Y,-4)+note(170,110,80,70,PK,3)+mag(260,110,44,B)
    if kind=='decide': return note(70,50,260,170,"#fff")+''.join(ok(110,90+k*50,14)+f'<path d="M140 {90+k*50} H{280-k*30}" {st(8,"#9aa9b8")}/>' for k in range(3))+person(320,150,.7,SKIN[0])
    if kind=='close': return thumb(150,130,True,1.2)+f'<path d="M290 190 C230 150 220 110 240 90 C260 70 285 80 290 100 C295 80 320 70 340 90 C360 110 350 150 290 190Z" fill="{PK}"/>'
for k in ('set','gather','insights','decide','close'): stage('retrospectives-'+k,phase(k))
print('ok')
