import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math,random
EVT="#f59a3c"; CMD="#36a9e1"; ACT="#ffe066"; AGG="#ffd23f"; POL="#c9a7e8"; RM="#a8d672"; EXTS="#f7a8c8"; HOT="#e0457b"; D="#2b3a4a"; GR="#c7d3df"
def n(x,y,c,w=80,h=80,r=0): return f'<g filter="url(#sh)" transform="rotate({r} {x} {y})"><rect x="{x-w/2:.0f}" y="{y-h/2:.0f}" width="{w}" height="{h}" rx="4" fill="{c}"/></g>'
def hot(x,y,s=1): return n(x,y,HOT,70*s,70*s,45)
# ---------- header ----------
o=f'<rect x="420" y="250" width="760" height="500" rx="10" fill="#fff" stroke="{GR}" stroke-width="6"/>'
o+=f'<path d="M450 500 H1150" stroke="{GR}" stroke-width="5" stroke-dasharray="16 12"/><path d="M1130 488 L1152 500 L1130 512" {st(5,GR)}/>'
for k in range(7): o+=n(480+k*100,440,EVT,74,74)
o+=n(580,340,CMD,74,74)+n(540,320,ACT,36,36)+n(880,340,CMD,74,74)+n(840,320,ACT,36,36)
o+=n(680,600,AGG,150,90)+n(980,600,AGG,150,90)+n(780,340,POL,74,74)+n(1080,340,RM,74,74)
o+=hot(1000,450,.7)
o+=f'<rect x="590" y="540" width="190" height="125" rx="30" fill="none" stroke="{B}" stroke-width="5" stroke-dasharray="14 10"/><rect x="890" y="540" width="190" height="125" rx="30" fill="none" stroke="{R}" stroke-width="5" stroke-dasharray="14 10"/>'
header('event-storming-illustration',o)

# ---------- key ----------
items=[(EVT,'bolt'),(CMD,'excl'),(ACT,'person'),(AGG,'box'),(POL,'gear'),(RM,'screen'),(EXTS,'plug'),(HOT,'q')]
o=''
for i,(c,ic) in enumerate(items):
    x=165+(i%4)*290; y=230+(i//4)*340
    w,h=(110,110) if ic=='person' else ((240,170) if ic in ('box','plug') else (170,170))
    if ic=='q': o+=n(x,y,c,140,140,45)
    else: o+=n(x,y,c,w,h)
    if ic=='bolt': o+=f'<path d="M{x+10} {y-55} L{x-30} {y+8} H{x} L{x-12} {y+55} L{x+32} {y-10} H{x+2}Z" fill="#fff"/>'
    if ic=='excl': o+=f'<path d="M{x} {y-45} V{y+15}" {st(18,"#fff")}/><circle cx="{x}" cy="{y+45}" r="11" fill="#fff"/>'
    if ic=='person': o+=person(x,y-28,.9,"#fff")
    if ic=='box': o+=f'<rect x="{x-50}" y="{y-35}" width="100" height="70" rx="6" fill="none" stroke="#fff" stroke-width="10"/><path d="M{x-50} {y-10} H{x+50}" {st(10,"#fff")}/>'
    if ic=='gear': o+=gear(x,y,46,"#fff",hole=c)
    if ic=='screen': o+=f'<rect x="{x-50}" y="{y-38}" width="100" height="70" rx="6" fill="none" stroke="#fff" stroke-width="10"/><path d="M{x-25} {y+52} H{x+25}" {st(10,"#fff")}/>'
    if ic=='plug': o+=f'<path d="M{x-60} {y} H{x-20} M{x+20} {y} H{x+60}" {st(12,"#fff")}/><rect x="{x-20}" y="{y-28}" width="16" height="56" rx="4" fill="#fff"/><rect x="{x+4}" y="{y-28}" width="16" height="56" rx="4" fill="#fff"/>'
    if ic=='q': o+=qmark(x,y,1.6,"#fff") if 'qmark' in dir() else ''
panel('event-storming-key',o)

# ---------- materials ----------
o=f'<g filter="url(#sh)"><rect x="80" y="420" width="520" height="140" rx="20" fill="#fff"/></g><ellipse cx="100" cy="490" rx="40" ry="70" fill="#eef1f5" stroke="{GR}" stroke-width="5"/><ellipse cx="100" cy="490" rx="14" ry="26" fill="{GR}"/>'
o+=f'<path d="M600 430 L1120 330 L1120 470 L600 550Z" fill="#fff" stroke="{GR}" stroke-width="4"/>'
for i,c in enumerate((EVT,CMD)): o+=n(250+i*180,220,c,150,100)
for i,c in enumerate((ACT,POL,RM,HOT)): o+=n(720+i*110,170,c,86,86)
o+=marker(260,660,1.4,-30)+marker(420,660,1.4,-30)+marker(580,660,1.4,-30)
panel('event-storming-materials',o)

# ---------- remote ----------
o=laptop(380,300).replace('width="120" height="80"','width="440" height="290"') if False else ''
o+=f'<g filter="url(#sh)"><rect x="200" y="110" width="800" height="500" rx="24" fill="{B}"/></g><rect x="225" y="135" width="750" height="450" rx="10" fill="#fff"/><path d="M120 640 H1080 L1020 690 H180Z" fill="#8aa0b8"/>'
for k in range(6): o+=n(290+k*120,330,EVT,80,80)
o+=n(410,230,CMD,80,80)+n(650,230,CMD,80,80)+n(530,450,AGG,160,90)+n(890,450,RM,80,80)
for k,(x,c) in enumerate(((870,SKIN[0]),(930,SKIN[1]))): pass
o+=f'<g filter="url(#sh)"><rect x="830" y="150" width="130" height="90" rx="10" fill="#eef1f5"/></g>'+person(895,175,.75,SKIN[2])
o+=f'<g filter="url(#sh)"><rect x="240" y="490" width="130" height="80" rx="10" fill="#eef1f5"/></g>'+person(305,512,.7,SKIN[0])
panel('event-storming-remote',o)

# ---------- stages ----------
random.seed(3)
stage('event-storming-explore', ''.join(n(80+random.random()*240,60+random.random()*140,EVT,44,44,random.randint(-15,15)) for _ in range(12)))
stage('event-storming-timeline', f'<path d="M40 200 H360" {st(5,D)}/><path d="M342 190 L362 200 L342 210" {st(5,D)}/>'+''.join(n(70+k*52,130,EVT,44,44) for k in range(6)))
stage('event-storming-hotspots', ''.join(n(70+k*52,140,EVT,44,44) for k in range(6))+n(174,80,HOT,34,34,45)+n(278,80,HOT,34,34,45))
stage('event-storming-commands', ''.join(n(90+k*110,170,EVT,60,60) for k in range(3))+''.join(n(90+k*110,95,CMD,60,60)+n(66+k*110,58,ACT,26,26) for k in range(3)))
stage('event-storming-aggregates', f'<path d="M40 50 Q30 220 200 215 Q250 215 240 50Z" fill="none" stroke="{B}" stroke-width="5" stroke-dasharray="12 8"/><path d="M260 50 Q250 220 360 215" fill="none" stroke="{R}" stroke-width="5" stroke-dasharray="12 8"/>'+n(140,90,AGG,110,60)+n(100,160,EVT,48,48)+n(170,160,EVT,48,48)+n(320,110,AGG,70,60)+n(320,170,EVT,44,44))
print('ok')
