import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
DG="#4f8a3c"; GR="#a9b8c6"; SNOW="#ffffff"
def pack(x,y,s=1,c=R):
    return (f'<rect x="{x-40*s:.0f}" y="{y-50*s:.0f}" width="{80*s:.0f}" height="{100*s:.0f}" rx="{20*s:.0f}" fill="{c}"/>'
            f'<path d="M{x-22*s:.0f} {y-50*s:.0f} Q{x} {y-78*s:.0f} {x+22*s:.0f} {y-50*s:.0f}" {st(7*s,B)}/>'
            f'<rect x="{x-28*s:.0f}" y="{y-4*s:.0f}" width="{56*s:.0f}" height="{38*s:.0f}" rx="{8*s:.0f}" fill="#fff" opacity=".45"/>')
def bottle(x,y,s=1): return f'<rect x="{x-12*s:.0f}" y="{y-30*s:.0f}" width="{24*s:.0f}" height="{60*s:.0f}" rx="{8*s:.0f}" fill="{BL}"/><rect x="{x-7*s:.0f}" y="{y-40*s:.0f}" width="{14*s:.0f}" height="{12*s:.0f}" fill="{B}"/>'
def jacket(x,y,s=1,c=Y): return f'<path d="M{x-16*s:.0f} {y-34*s:.0f} L{x-44*s:.0f} {y-20*s:.0f} L{x-50*s:.0f} {y+24*s:.0f} L{x-32*s:.0f} {y+24*s:.0f} L{x-30*s:.0f} {y+34*s:.0f} H{x+30*s:.0f} L{x+32*s:.0f} {y+24*s:.0f} L{x+50*s:.0f} {y+24*s:.0f} L{x+44*s:.0f} {y-20*s:.0f} L{x+16*s:.0f} {y-34*s:.0f} Q{x} {y-20*s:.0f} {x-16*s:.0f} {y-34*s:.0f}Z" fill="{c}"/><path d="M{x} {y-24*s:.0f} V{y+34*s:.0f}" {st(3*s,"#fff")}/>'
def mountain(x,y,w,h,c=GR,snow=True):
    o=f'<path d="M{x-w/2:.0f} {y} L{x} {y-h} L{x+w/2:.0f} {y}Z" fill="{c}"/>'
    if snow: o+=f'<path d="M{x-w*.12:.0f} {y-h*.76:.0f} L{x} {y-h} L{x+w*.12:.0f} {y-h*.76:.0f} L{x+w*.04:.0f} {y-h*.7:.0f} L{x-w*.04:.0f} {y-h*.78:.0f}Z" fill="#fff"/>'
    return o
def tree(x,y,s=1): return f'<rect x="{x-5*s:.0f}" y="{y-4*s:.0f}" width="{10*s:.0f}" height="{18*s:.0f}" fill="#8a6a4a"/><path d="M{x} {y-60*s:.0f} L{x-24*s:.0f} {y} H{x+24*s:.0f}Z" fill="{DG}"/>'
def trail(d,w=26): return f'<path d="{d}" fill="none" stroke="#d8c3a0" stroke-width="{w}" stroke-linecap="round"/>'
def cloud(x,y,s=1,rain=True):
    o=f'<g fill="#9aa9b8"><circle cx="{x-24*s:.0f}" cy="{y}" r="{22*s:.0f}"/><circle cx="{x+4*s:.0f}" cy="{y-12*s:.0f}" r="{28*s:.0f}"/><circle cx="{x+30*s:.0f}" cy="{y+2*s:.0f}" r="{20*s:.0f}"/><rect x="{x-46*s:.0f}" y="{y:.0f}" width="{96*s:.0f}" height="{22*s:.0f}" rx="{11*s:.0f}"/></g>'
    if rain: o+=''.join(f'<path d="M{x+dx*s:.0f} {y+34*s:.0f} l{-6*s:.0f} {16*s:.0f}" {st(4*s,BL)}/>' for dx in (-26,0,26))
    return o
def coin(x,y,r=22,c=Y): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#e0a800" stroke-width="{r/6:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.5:.0f}" fill="none" stroke="#e0a800" stroke-width="{r/9:.0f}"/>'
def balance(x,y,s=1,tilt=0):
    o=f'<path d="M{x} {y-70*s:.0f} V{y+40*s:.0f} M{x-30*s:.0f} {y+40*s:.0f} H{x+30*s:.0f}" {st(7*s,B)}/>'
    o+=f'<g transform="rotate({tilt} {x} {y-70*s:.0f})"><path d="M{x-80*s:.0f} {y-70*s:.0f} H{x+80*s:.0f}" {st(7*s,B)}/>'
    for sx in (-1,1):
        px=x+sx*80*s
        o+=f'<path d="M{px} {y-70*s:.0f} L{px-24*s:.0f} {y-20*s:.0f} M{px} {y-70*s:.0f} L{px+24*s:.0f} {y-20*s:.0f}" {st(3*s,B)}/><path d="M{px-32*s:.0f} {y-20*s:.0f} H{px+32*s:.0f} Q{px} {y+6*s:.0f} {px-32*s:.0f} {y-20*s:.0f}Z" fill="{B}"/>'
    return o+'</g>'
# header
o=mountain(700,560,520,330)+mountain(960,560,440,260,"#bfcbd6")
o+=f'<rect x="420" y="560" width="760" height="270" rx="30" fill="#cfe5b8"/>'
o+=trail("M440 800 Q560 640 720 600",24)
o+=tree(480,640,1.4)+tree(1120,650,1.5)+tree(1060,700,1.1)+tree(540,720,1.2)
o+=pack(800,700,1.5)+bottle(670,730,1.3)+jacket(940,730,1.1)+cloud(1050,300,1.0)
header('plan-your-trip-illustration',safe(o,1.05,800,520))
# stages: 4Cs
def bg(): return f'<rect x="20" y="190" width="360" height="50" rx="12" fill="#cfe5b8"/>'
stage('plan-your-trip-costs',bg()+pack(232,110,1.0)+person(170,90,1.1,SKIN[2])+''.join(f'<path d="M{x} 176 V206 M{x-10} 196 L{x} 208 L{x+10} 196" {st(5,B)}/>' for x in (215,250)))
stage('plan-your-trip-consequences',bg()+cloud(200,70,1.1)+person(200,140,.75,SKIN[2]))
stage('plan-your-trip-context',bg()+mountain(270,200,220,170)+tree(100,200,1.1)+trail("M70 230 Q200 180 330 230",14))
stage('plan-your-trip-choices',bg()+balance(200,150,1,0)+pack(120,106,.45)+coin(280,110,18))
# panel: two trips
o=f'<rect x="80" y="520" width="480" height="200" rx="24" fill="#cfe5b8"/><rect x="640" y="520" width="480" height="200" rx="24" fill="#e3ebf2"/>'
o+=trail("M120 690 H520",22)+tree(150,560,1)+tree(500,570,1.2)+f'<circle cx="460" cy="160" r="46" fill="{Y}"/>'
o+=mountain(880,560,420,300,GR)+mountain(1040,560,240,180,"#bfcbd6")+''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff"/>' for x,y in ((700,120),(760,200),(1000,140),(1080,240),(860,90)))
o+=bottle(320,600,1.3)+f'<rect x="690" y="600" width="70" height="50" rx="8" fill="{B}"/>'+bottle(800,610,1)+pack(900,600,1.3,R)+jacket(1010,620,.75)+jacket(1090,620,.75,BL)
o+=f'<path d="M570 620 H630" {st(8,B)}/><path d="M612 602 L632 620 L612 638" {st(8,B)}/>'
panel('plan-your-trip-two-trips',o)
# panel: purchases ladder
def cup(x,y,s=1): return f'<path d="M{x-24*s:.0f} {y-26*s:.0f} H{x+24*s:.0f} L{x+18*s:.0f} {y+30*s:.0f} H{x-18*s:.0f}Z" fill="{OR}"/><rect x="{x-28*s:.0f}" y="{y-36*s:.0f}" width="{56*s:.0f}" height="{12*s:.0f}" rx="{4*s:.0f}" fill="{B}"/>'
def couch(x,y,s=1): return f'<rect x="{x-70*s:.0f}" y="{y-40*s:.0f}" width="{140*s:.0f}" height="{46*s:.0f}" rx="{14*s:.0f}" fill="{PK}"/><rect x="{x-86*s:.0f}" y="{y-10*s:.0f}" width="{172*s:.0f}" height="{36*s:.0f}" rx="{14*s:.0f}" fill="#e98fa3"/><rect x="{x-76*s:.0f}" y="{y+26*s:.0f}" width="{10*s:.0f}" height="{14*s:.0f}" fill="{B}"/><rect x="{x+66*s:.0f}" y="{y+26*s:.0f}" width="{10*s:.0f}" height="{14*s:.0f}" fill="{B}"/>'
def car(x,y,s=1): return f'<path d="M{x-90*s:.0f} {y+20*s:.0f} V{y-6*s:.0f} Q{x-86*s:.0f} {y-20*s:.0f} {x-60*s:.0f} {y-22*s:.0f} L{x-36*s:.0f} {y-52*s:.0f} H{x+36*s:.0f} L{x+62*s:.0f} {y-22*s:.0f} Q{x+90*s:.0f} {y-18*s:.0f} {x+90*s:.0f} {y} V{y+20*s:.0f}Z" fill="{BL}"/><path d="M{x-28*s:.0f} {y-44*s:.0f} H{x+28*s:.0f} L{x+46*s:.0f} {y-22*s:.0f} H{x-46*s:.0f}Z" fill="#fff" opacity=".7"/><circle cx="{x-52*s:.0f}" cy="{y+20*s:.0f}" r="{18*s:.0f}" fill="{B}"/><circle cx="{x+52*s:.0f}" cy="{y+20*s:.0f}" r="{18*s:.0f}" fill="{B}"/>'
def house(x,y,s=1): return f'<path d="M{x-80*s:.0f} {y-40*s:.0f} L{x} {y-110*s:.0f} L{x+80*s:.0f} {y-40*s:.0f}Z" fill="{R}"/><rect x="{x-66*s:.0f}" y="{y-40*s:.0f}" width="{132*s:.0f}" height="{80*s:.0f}" fill="{LG}"/><rect x="{x-14*s:.0f}" y="{y}" width="{28*s:.0f}" height="{40*s:.0f}" fill="{B}"/><rect x="{x-50*s:.0f}" y="{y-24*s:.0f}" width="{24*s:.0f}" height="{22*s:.0f}" fill="#fff"/><rect x="{x+26*s:.0f}" y="{y-24*s:.0f}" width="{24*s:.0f}" height="{22*s:.0f}" fill="#fff"/>'
o=f'<path d="M100 700 H1100" {st(6,GR)}/>'
items=[(190,cup(190,620,1.5),1),(450,couch(450,640,1.25),2),(720,car(720,640,1.25),3),(990,house(990,640,1.3),4)]
for x,draw,n in items:
    o+=draw
    o+=''.join(coin(x-(n-1)*25+k*50,220,22) for k in range(n))
    o+=''.join(mag(x-(n-1)*28+k*56,370,22,B) for k in range(n))
panel('plan-your-trip-purchases',o)
# panel: bank analogy
o=f'<rect x="460" y="240" width="280" height="340" rx="24" fill="{B}"/><rect x="500" y="290" width="200" height="40" rx="10" fill="#fff" opacity=".25"/><rect x="560" y="380" width="80" height="120" rx="10" fill="#fff" opacity=".15"/>'
o+=''.join(coin(160+k*70,300+k*50,28,Y) for k in range(3))+f'<path d="M180 520 Q330 560 440 450" {st(8,G)}/><path d="M418 448 L442 448 L440 474" {st(8,G)}/>'
o+=f'<path d="M760 450 Q880 560 1010 520" {st(8,RED)}/><path d="M988 506 L1012 520 L992 538" {st(8,RED)}/>' if False else ''
o+=f'<path d="M760 450 Q880 560 1000 520" {st(8,P)}/><path d="M980 504 L1002 520 L984 540" {st(8,P)}/>'+''.join(coin(1000-k*70,300+k*50,24,"#f3c8b0").replace('#e0a800',P) for k in range(2))
o+=ok(330,190,30)+bad(900,190,30)
panel('plan-your-trip-bank',o)
print('ok')
