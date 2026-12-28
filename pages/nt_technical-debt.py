import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
def ball(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3b4a5a"/><circle cx="{x-r*.35:.0f}" cy="{y-r*.35:.0f}" r="{r*.22:.0f}" fill="#fff" opacity=".25"/>'
def chain(x1,y1,x2,y2,n,s=1):
    o=''
    for k in range(n):
        t=(k+.5)/n; x=x1+(x2-x1)*t; y=y1+(y2-y1)*t
        ang=math.degrees(math.atan2(y2-y1,x2-x1))+(90 if k%2 else 0)
        o+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{16*s:.0f}" ry="{8*s:.0f}" transform="rotate({ang:.0f} {x:.0f} {y:.0f})" fill="none" stroke="#5b6b7b" stroke-width="{5*s:.0f}"/>'
    return o
def screen(x,y,w,h,s=1,bars=5):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{10*s:.0f}" fill="{B}" filter="url(#sh)"/><rect x="{x+10*s:.0f}" y="{y+10*s:.0f}" width="{w-20*s:.0f}" height="{h-20*s:.0f}" rx="{5*s:.0f}" fill="#e3e9f0"/>'
    ws=[.5,.7,.35,.6,.45,.55]
    for k in range(bars): o+=f'<rect x="{x+(24+(k%3)*14)*s:.0f}" y="{y+(26+k*(h-50*s)/bars/s)*s:.0f}" width="{(w-60*s)*ws[k]:.0f}" height="{10*s:.0f}" rx="{5*s:.0f}" fill="{[BL,G,R,BL,Y,G][k]}"/>'
    return o
def blocks(x,y,n,s=1,c=P):
    return ''.join(f'<rect x="{x+(k%2)*8*s:.0f}" y="{y-(k+1)*26*s:.0f}" width="{70*s:.0f}" height="{22*s:.0f}" rx="{4*s:.0f}" fill="{c}" stroke="#fff" stroke-width="{2*s:.0f}"/>' for k in range(n))
# header
o=screen(520,250,360,240,1.2)+f'<rect x="680" y="490" width="40" height="40" fill="{B}"/><rect x="620" y="530" width="160" height="14" rx="6" fill="{B}"/>'
o+=chain(760,540,960,590,8,1.2)+ball(1010,595,66)
o+=f'<path d="M940 450 L990 410 L1040 360 L1080 260" {st(10,R)}/><path d="M1060 270 L1082 254 L1092 282" {st(10,R)}/>'
o+=person(470,560,1.2,SKIN[1])
header('technical-debt-illustration',safe(o,1.0,800,440))
# cycle panel
cx,cy,R0=600,400,250
pz=f'<circle cx="{cx}" cy="{cy}" r="{R0}" fill="none" stroke="#c7d3df" stroke-width="22"/>'
for k in range(6):
    a=math.radians(-90+k*60+30); ax=cx+R0*math.cos(a); ay=cy+R0*math.sin(a)
    pz+=f'<path d="M{ax:.0f} {ay:.0f} l{-20*math.sin(a)+0:.0f} 0" />'
def arrowhead(a):
    ax=cx+R0*math.cos(a); ay=cy+R0*math.sin(a); tx=-math.sin(a); ty=math.cos(a)
    p=[(ax+tx*22,ay+ty*22),(ax-tx*10+math.cos(a)*22,ay-ty*10+math.sin(a)*22),(ax-tx*10-math.cos(a)*22,ay-ty*10-math.sin(a)*22)]
    return f'<polygon points="{" ".join(f"{a_:.0f},{b_:.0f}" for a_,b_ in p)}" fill="#9aa7b5"/>'
for k in range(6): pz+=arrowhead(math.radians(-90+k*60+30))
icons=[]
def ic(k,x,y):
    if k==0: return ''.join(f'<rect x="{x-50}" y="{y-40+j*28}" width="80" height="18" rx="5" fill="{[BL,BL,P][j]}"/>' for j in range(3))+f'<path d="M{x+46} {y-36} V{y+30}" {st(7,R)}/><path d="M{x+34} {y+18} L{x+46} {y+32} L{x+58} {y+18}" {st(7,R)}/>'
    if k==1: return blocks(x-38,y+50,4,1.0)
    if k==2: return ptimer(x,y,48,.7)
    if k==3: return f'<path d="M{x-50} {y+30} Q{x-50} {y-40} {x+40} {y-40}" {st(8,B)} stroke-dasharray="4 10"/><path d="M{x-50} {y+30} L{x+40} {y-40}" {st(8,R)}/><path d="M{x+18} {y-44} L{x+44} {y-42} L{x+38} {y-16}" {st(8,R)}/>'
    if k==4: return blocks(x-38,y+64,5,1.0)
    return ''.join(f'<rect x="{x-46+j*8}" y="{y+40-j*26}" width="80" height="20" rx="5" fill="{BL}"/>' for j in range(4))+excl(x+52,y-40,18,R)
for k in range(6):
    a=math.radians(-90+k*60); x=cx+R0*math.cos(a); y=cy+R0*math.sin(a)
    pz+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="88" fill="#fff" stroke="{B}" stroke-width="6" filter="url(#sh)"/>'+ic(k,round(x),round(y))
pz+=ball(cx,cy,60)
panel('technical-debt-cycle',pz)
def stg(n,b): stage('technical-debt-'+n,b)
stg('visible',f'<rect x="60" y="30" width="280" height="160" rx="10" fill="#fff" stroke="{B}" stroke-width="4"/>'+''.join(note(80+(k%5)*52,50+(k//5)*60,40,40,(P if k in (1,4,7) else Y),(-3,2,0,3,-2)[k%5],0) for k in range(10))+mag(300,180,26))
stg('prioritise',f'<path d="M200 30 V230 M70 130 H330" {st(6,B)}/>'+''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="{P}"/>' for x,y in ((120,70),(250,90),(160,180),(290,200),(240,170)))+ok(290,200,22))
stg('plan',''.join(f'<rect x="120" y="{40+j*40}" width="160" height="28" rx="6" fill="{[BL,P,BL,BL,P][j]}"/>' for j in range(5)))
stg('paydown',blocks(150,220,5,1.1)+f'<path d="M280 70 V180" {st(8,G)}/><path d="M262 160 L280 182 L298 160" {st(8,G)}/>'+blocks(310,220,1,.9,P) if False else blocks(110,220,5,1.1)+f'<path d="M230 100 H280" {st(8,G)}/><path d="M264 84 L284 100 L264 116" {st(8,G)}/>'+blocks(300,220,2,1.1))
stg('repeat',f''+carrow(200,113,80,-41,221,G,10)+f''+ball(200,140,40))
print('ok')

# The technical debt radar, with its words (allowed_text), in vector (2026-12-28): effort from most at the top to
# least at the bottom, pain from least on the left to most on the right, and the two corners marked.
o=f'<path d="M490 80 V920 M80 483 H905" {st(8,B)}/>'
o+=allowed_text(506,104,"Most Effort",24,B,True,"start")+allowed_text(80,522,"Least Pain",24,B,True,"start")+allowed_text(905,526,"Most pain",24,B,True,"end")+allowed_text(512,902,"Least effort",24,B,True,"start")
o+=f'<rect x="60" y="68" width="160" height="92" rx="6" fill="#fff" stroke="{B}" stroke-width="5"/>'+allowed_text(140,120,"Least important",15,B,True)
o+=f'<rect x="800" y="830" width="130" height="98" rx="6" fill="#fff" stroke="{B}" stroke-width="5"/>'+allowed_lines(865,879,["Most","important"],15,B,True)
panel('technical-debt-radar-template',o,1000,1000)
