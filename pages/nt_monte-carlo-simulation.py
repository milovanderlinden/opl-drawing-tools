import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math, random
D="#2b3a4a"; BAR="#3b8fd1"
def die(x,y,s,c="#fff",n=5,rot=0):
    pips={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,-1),(-1,1),(1,1)],5:[(-1,-1),(1,-1),(0,0),(-1,1),(1,1)],6:[(-1,-1),(1,-1),(-1,0),(1,0),(-1,1),(1,1)]}[n]
    return f'<g transform="rotate({rot} {x} {y})"><rect x="{x-40*s:.0f}" y="{y-40*s:.0f}" width="{80*s:.0f}" height="{80*s:.0f}" rx="{14*s:.0f}" fill="{c}" stroke="{D}" stroke-width="{5*s:.0f}"/>'+''.join(f'<circle cx="{x+px*20*s:.0f}" cy="{y+py*20*s:.0f}" r="{7*s:.0f}" fill="{D}"/>' for px,py in pips)+'</g>'
def hist(x,y,w,h,n=17,hi=None,c=BAR):
    o=''; bw=w/n
    for i in range(n):
        v=math.exp(-((i-n*.45)/(n*.2))**2); bh=h*v
        col=c if hi is None or i>=hi else "#c7d3df"
        o+=f'<rect x="{x+i*bw+2:.0f}" y="{y-bh:.0f}" width="{bw-4:.0f}" height="{bh:.0f}" rx="3" fill="{col}"/>'
    return o+f'<path d="M{x} {y} H{x+w}" {st(5,D)}/>'
def hbars(x,yc,h,w,n=13,c=BAR):
    o=''; bh=h/n
    for i in range(n):
        v=math.exp(-((i-n*.5+.5)/(n*.22))**2)
        o+=f'<rect x="{x}" y="{yc-h/2+i*bh+2:.0f}" width="{w*v:.0f}" height="{bh-4:.0f}" rx="3" fill="{c}"/>'
    return o+f'<path d="M{x} {yc-h/2} V{yc+h/2}" {st(5,D)}/>'
def paths(x,y,w,h,n=14,seed=3):
    # random walks from one point, fanning out to the right over a height h
    random.seed(seed); o=''
    for k in range(n):
        pts=[(x,y)]; yy=y
        for i in range(1,9):
            yy+= random.gauss(0,h/16); yy=max(y-h/2,min(y+h/2,yy)); pts.append((x+w*i/8,yy))
        o+=f'<path d="M'+' L'.join(f'{a:.0f} {b:.0f}' for a,b in pts)+f'" fill="none" stroke="{("#9ec5ff","#c9b6ff","#9bd37a")[k%3]}" stroke-width="6" opacity=".9"/>'
    return o
# header: dice roll many possible futures, which add up to a histogram
o=die(500,430,1.2,n=5,rot=-12)+die(560,550,1.0,n=3,rot=10)
o+=paths(650,490,330,300,16)
o+=hbars(1000,490,300,170)
header('monte-carlo-simulation-illustration',safe(o,1.05,835,490))
# panel: three common distributions
def curve(kind,x,y,w,h,c):
    if kind=='tri': d=f'M{x} {y} L{x+w*.35} {y-h} L{x+w} {y}'
    elif kind=='norm': d='M'+' L'.join(f'{x+w*i/40:.0f} {y-h*math.exp(-((i-20)/7)**2):.0f}' for i in range(41))
    else: d=f'M{x} {y} V{y-h*.6} H{x+w} V{y}'
    return f'<path d="{d}Z" fill="{c}" opacity=".35"/><path d="{d}" fill="none" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>'
o=''
for k,(kind,c) in enumerate((('tri',"#ec6624"),('norm',B),('uni',G))):
    x=70+k*370
    o+=f'<g filter="url(#sh)"><rect x="{x}" y="200" width="330" height="400" rx="22" fill="#fff"/></g><rect x="{x}" y="200" width="330" height="24" rx="12" fill="{c}"/>'
    o+=curve(kind,x+40,520,250,220,c)+f'<path d="M{x+30} 520 H{x+300}" {st(5,D)}/>'
o+=f'<circle cx="{70+40+250*.35:.0f}" cy="300" r="10" fill="{D}"/>'
panel('monte-carlo-simulation-distributions',o)
# panel: results, a histogram with the confident part highlighted
o=hist(150,640,900,460,21,hi=7)
o+=f'<path d="M{150+7*900/21:.0f} 120 V660" {st(6,P)} stroke-dasharray="16 10"/>'+arrow(150+7*900/21+20,150,150+7*900/21+250,150,P,7)+ok(150+7*900/21+300,150,30)
panel('monte-carlo-simulation-results',o)
# stages
stage('monte-carlo-simulation-variables', qmark(110,130,1.1,B)+ptimer(220,130,44,.3,"#ec6624")+group(320,150,B,.7))
stage('monte-carlo-simulation-distribution', curve('tri',70,200,260,140,"#ec6624")+f'<path d="M60 200 H340" {st(5,D)}/>')
stage('monte-carlo-simulation-run', die(110,130,.9,n=5,rot=-10)+paths(180,130,170,180,10))
stage('monte-carlo-simulation-analyse', hist(70,210,260,160,13)+mag(310,80,34,B))
stage('monte-carlo-simulation-mitigate', shield(150,130,1.2,G)+arrow(230,170,320,100,G,8))
stage('monte-carlo-simulation-communicate', group(120,170,B,.9)+speech(250,90,.9,"#fff",B)+hist(205,110,90,45,7))
print('ok')
