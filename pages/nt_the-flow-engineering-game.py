import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def die(x,y,sz,n,c="#fff",rot=0):
    o=f'<g transform="rotate({rot} {x} {y})"><rect x="{x-sz/2:.0f}" y="{y-sz/2:.0f}" width="{sz:.0f}" height="{sz:.0f}" rx="{sz*.18:.0f}" fill="{c}" stroke="{B}" stroke-width="{sz*.06:.0f}" filter="url(#sh)"/>'
    P={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,-1),(-1,1),(1,1)],5:[(-1,-1),(1,-1),(0,0),(-1,1),(1,1)],6:[(-1,-1),(1,-1),(-1,0),(1,0),(-1,1),(1,1)]}[n]
    o+=''.join(f'<circle cx="{x+dx*sz*.26:.0f}" cy="{y+dy*sz*.26:.0f}" r="{sz*.09:.0f}" fill="{B}"/>' for dx,dy in P)
    return o+'</g>'
def flame(x,y,s): return f'<path d="M{x} {y-40*s:.0f} Q{x+30*s:.0f} {y-10*s:.0f} {x+22*s:.0f} {y+14*s:.0f} Q{x+14*s:.0f} {y+34*s:.0f} {x} {y+34*s:.0f} Q{x-24*s:.0f} {y+34*s:.0f} {x-24*s:.0f} {y+10*s:.0f} Q{x-24*s:.0f} {y-6*s:.0f} {x-10*s:.0f} {y-14*s:.0f} Q{x-6*s:.0f} {y-26*s:.0f} {x} {y-40*s:.0f}Z" fill="{R}"/><path d="M{x} {y-4*s:.0f} Q{x+14*s:.0f} {y+12*s:.0f} {x+8*s:.0f} {y+24*s:.0f} Q{x} {y+30*s:.0f} {x-8*s:.0f} {y+24*s:.0f} Q{x-12*s:.0f} {y+12*s:.0f} {x} {y-4*s:.0f}Z" fill="{Y}"/>'
def stream(x,y,n,w,h,gap,hot=None,s=1,waits=True):
    o=''
    for k in range(n):
        bx=x+k*(w+gap)
        o+=f'<rect x="{bx}" y="{y}" width="{w}" height="{h}" rx="{6*s:.0f}" fill="{BL}" stroke="{B}" stroke-width="{4*s:.0f}"/>'
        if k<n-1:
            ww=[.5,1.0,.3,.4,.6][k%5]
            o+=f'<rect x="{bx+w+gap*.1:.0f}" y="{y+h+16*s:.0f}" width="{gap*.8:.0f}" height="{(10+50*ww)*s:.0f}" rx="{4*s:.0f}" fill="{PK if k==hot else "#c7d3df"}"/>' if waits else ''
    if hot is not None and waits: o+=flame(x+hot*(w+gap)+w+gap/2,y+h+110*s,1.0*s)
    return o
o=stream(470,360,5,110,90,30,1,1.0)+die(560,285,80,5,"#fff",-12)+die(670,280,70,3,"#fff",10)+group(1000,280,SKIN[1],1.0)
header('the-flow-engineering-game-illustration',safe(o,1.12,770,420))
def stg(n,b): stage('the-flow-engineering-game-'+n,b)
stg('stream',stream(40,90,5,56,50,15,None,.6,False))
stg('dice',die(150,120,90,4,"#fff",-10)+die(270,120,80,2,"#fff",12))
stg('measure',stream(40,60,5,56,50,15,None,.6,True))
stg('hotspot',stream(40,50,5,56,50,15,1,.6,True))
stg('causes',flame(120,120,1.4)+''.join(note(210,30+k*62,70,52,PK,(-3,2,-2)[k],0) for k in range(3)))
stg('actions',''.join(note(80+k*55,80+(k%2)*20,70,70,LG,(-4,3,-2,4)[k],0) for k in range(4))+f'<path d="M100 210 L170 190 L230 200 L320 150" {st(7,G)}/><path d="M300 146 L322 148 L314 170" {st(7,G)}/>')
print('ok')
