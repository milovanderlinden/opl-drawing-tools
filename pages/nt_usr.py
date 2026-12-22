import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def eyes(x,y,r,c="#1d2b3a"): return f'<circle cx="{x-r*.35:.0f}" cy="{y-r*.05:.0f}" r="{r*.1:.0f}" fill="{c}"/><circle cx="{x+r*.35:.0f}" cy="{y-r*.05:.0f}" r="{r*.1:.0f}" fill="{c}"/>'
def unicorn(x,y,r):
    return (f'<path d="M{x-r*.2:.0f} {y-r*.85:.0f} L{x:.0f} {y-r*1.9:.0f} L{x+r*.2:.0f} {y-r*.85:.0f}Z" fill="{Y}" stroke="#d9a400" stroke-width="{r*.05:.0f}"/>'
      f'<path d="M{x-r*.75:.0f} {y-r*.5:.0f} L{x-r*.6:.0f} {y-r*1.15:.0f} L{x-r*.3:.0f} {y-r*.75:.0f}Z M{x+r*.75:.0f} {y-r*.5:.0f} L{x+r*.6:.0f} {y-r*1.15:.0f} L{x+r*.3:.0f} {y-r*.75:.0f}Z" fill="#f4a7c8"/>'
      f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f9c4da"/><ellipse cx="{x}" cy="{y+r*.45:.0f}" rx="{r*.45:.0f}" ry="{r*.3:.0f}" fill="#f4a7c8"/>'
      f'<path d="M{x-r*.95:.0f} {y-r*.2:.0f} Q{x-r*1.2:.0f} {y+r*.4:.0f} {x-r*.8:.0f} {y+r*.7:.0f}" {st(r*.18,"#9b59b6")}/>'+eyes(x,y,r))
def skunk(x,y,r):
    return (f'<circle cx="{x-r*.7:.0f}" cy="{y-r*.75:.0f}" r="{r*.3:.0f}" fill="#222"/><circle cx="{x+r*.7:.0f}" cy="{y-r*.75:.0f}" r="{r*.3:.0f}" fill="#222"/>'
      f'<circle cx="{x}" cy="{y}" r="{r}" fill="#222"/><path d="M{x-r*.16:.0f} {y-r:.0f} H{x+r*.16:.0f} L{x+r*.08:.0f} {y+r*.2:.0f} H{x-r*.08:.0f}Z" fill="#fff"/>'
      f'<ellipse cx="{x}" cy="{y+r*.45:.0f}" rx="{r*.22:.0f}" ry="{r*.15:.0f}" fill="#555"/>'+eyes(x,y,r,"#fff"))
def rat(x,y,r):
    return (f'<path d="M{x+r*.9:.0f} {y+r*.5:.0f} Q{x+r*1.8:.0f} {y+r*.6:.0f} {x+r*1.6:.0f} {y-r*.4:.0f}" {st(r*.1,"#d99aa5")}/>'
      f'<circle cx="{x-r*.65:.0f}" cy="{y-r*.7:.0f}" r="{r*.45:.0f}" fill="#8e9aa6"/><circle cx="{x-r*.65:.0f}" cy="{y-r*.7:.0f}" r="{r*.25:.0f}" fill="#d99aa5"/>'
      f'<circle cx="{x+r*.65:.0f}" cy="{y-r*.7:.0f}" r="{r*.45:.0f}" fill="#8e9aa6"/><circle cx="{x+r*.65:.0f}" cy="{y-r*.7:.0f}" r="{r*.25:.0f}" fill="#d99aa5"/>'
      f'<circle cx="{x}" cy="{y}" r="{r}" fill="#a7b2bd"/><circle cx="{x}" cy="{y+r*.4:.0f}" r="{r*.12:.0f}" fill="#d99aa5"/>'
      f'<path d="M{x-r*.25:.0f} {y+r*.4:.0f} H{x-r*.9:.0f} M{x+r*.25:.0f} {y+r*.4:.0f} H{x+r*.9:.0f}" {st(r*.04,"#5b6b7b")}/>'+eyes(x,y,r))
ANI=[unicorn,skunk,rat]
def tally(x,y,n,s,c=B):
    o=''.join(f'<path d="M{x+k*12*s:.0f} {y-14*s:.0f} V{y+14*s:.0f}" {st(4*s,c)}/>' for k in range(min(n,4)))
    if n>=5: o+=f'<path d="M{x-6*s:.0f} {y+10*s:.0f} L{x+42*s:.0f} {y-10*s:.0f}" {st(4*s,c)}/>'
    return o
def board(x,y,w,h,s,rows=5,seed=1):
    import random; random.seed(seed)
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{10*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'
    hh=h*.2; c0=x+w*.28; cw=(w-w*.28)/3
    for k in range(3): o+=ANI[k](c0+cw*(k+.5),y+hh*.62,hh*.3)
    o+=f'<path d="M{x} {y+hh:.0f} H{x+w}" {st(4*s,B)}/>'+''.join(f'<path d="M{c0+cw*k:.0f} {y+10*s:.0f} V{y+h-10*s:.0f}" {st(3*s,"#9aa7b5")}/>' for k in range(3))
    rh=(h-hh)/rows
    for r in range(rows):
        ry=y+hh+rh*(r+.5)
        o+=person(x+w*.08,ry-rh*.25,rh/120,SKIN[r%4])+f'<rect x="{x+w*.14:.0f}" y="{ry-4*s:.0f}" width="{w*.1:.0f}" height="{8*s:.0f}" rx="{4*s:.0f}" fill="#c7d3df"/>'
        for k,n in enumerate((random.choice([0,1,2,3,5]),random.choice([0,0,1]),random.choice([0,0,0,1]))):
            if n: o+=tally(c0+cw*k+cw*.3,ry,n,s)
        if r<rows-1: o+=f'<path d="M{x+10*s:.0f} {y+hh+rh*(r+1):.0f} H{x+w-10*s:.0f}" stroke="#e3e9f0" stroke-width="{2*s:.0f}"/>'
    return o
o=unicorn(560,470,90)+skunk(800,470,90)+rat(1030,470,90)
header('usr-illustration',safe(o,1.0,800,450))
panel('usr-scoreboard',board(200,60,800,680,1.2,5))
def stg(n,b): stage('usr-'+n,b)
stg('unicorn',unicorn(200,150,60)+f'<text x="0" y="0"></text>' if False else unicorn(200,150,60)+''.join(f'<path d="M{300} {60+k*0} " />' for k in range(0)))
stg('skunk',skunk(200,140,60))
stg('rat',rat(180,140,60))
stg('score',board(80,20,240,220,.4,3,4))
print('ok')
