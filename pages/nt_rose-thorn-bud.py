import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
RP="#f08cc0"; TB="#7ec8f0"; BG="#b6e36a"; STEM="#4f8a3c"
def rose_(x,y,s=1):
    o=f'<path d="M{x} {y+20*s:.0f} V{y+80*s:.0f}" {st(6*s,STEM)}/><path d="M{x} {y+56*s:.0f} q{18*s:.0f} {-16*s:.0f} {30*s:.0f} {-6*s:.0f} q{-12*s:.0f} {14*s:.0f} {-30*s:.0f} {6*s:.0f}Z" fill="{STEM}"/>'
    o+=''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{r*s:.0f}" fill="{c}"/>' for dx,dy,r,c in ((-14,4,22,"#e0609f"),(14,4,22,"#e0609f"),(0,-12,22,"#e86fac"),(0,2,18,RP)))
    return o+f'<path d="M{x-8*s:.0f} {y-2*s:.0f} q{8*s:.0f} {-12*s:.0f} {16*s:.0f} 0 q{-4*s:.0f} {10*s:.0f} {-12*s:.0f} {6*s:.0f}" {st(3*s,"#c2487f")}/>'
def thorn(x,y,s=1):
    o=f'<path d="M{x} {y-40*s:.0f} Q{x+10*s:.0f} {y+20*s:.0f} {x} {y+80*s:.0f}" {st(8*s,STEM)}/>'
    for k,(dy,side) in enumerate(((-20,1),(5,-1),(30,1),(55,-1))):
        o+=f'<path d="M{x+3*side*s:.0f} {y+dy*s:.0f} l{18*side*s:.0f} {-12*s:.0f} l{-12*side*s:.0f} {18*s:.0f}Z" fill="{STEM}"/>'
    return o
def bud(x,y,s=1):
    o=f'<path d="M{x} {y+10*s:.0f} V{y+80*s:.0f}" {st(6*s,STEM)}/>'
    o+=f'<path d="M{x} {y-34*s:.0f} Q{x+22*s:.0f} {y-6*s:.0f} {x+12*s:.0f} {y+14*s:.0f} H{x-12*s:.0f} Q{x-22*s:.0f} {y-6*s:.0f} {x} {y-34*s:.0f}Z" fill="{RP}"/>'
    o+=f'<path d="M{x-14*s:.0f} {y+16*s:.0f} Q{x-24*s:.0f} {y-4*s:.0f} {x-6*s:.0f} {y-18*s:.0f} Q{x-4*s:.0f} {y+4*s:.0f} {x} {y+16*s:.0f} Q{x+4*s:.0f} {y+4*s:.0f} {x+6*s:.0f} {y-18*s:.0f} Q{x+24*s:.0f} {y-4*s:.0f} {x+14*s:.0f} {y+16*s:.0f}Z" fill="{BG}"/>'
    return o
ICONS=[(rose_,RP),(thorn,TB),(bud,BG)]
def cols(x,y,w,h,s=1,n=(3,2,3),seed=2):
    import random; random.seed(seed)
    cw=w/3; o=''
    for k,(ic,c) in enumerate(ICONS):
        cx=x+k*cw
        o+=f'<rect x="{cx+8*s:.0f}" y="{y}" width="{cw-16*s:.0f}" height="{h}" rx="{12*s:.0f}" fill="#fff"/>'+ic(cx+cw/2,y+70*s,1.0*s)
        o+=''.join(note(round(cx+cw*.14+random.uniform(-4,4)*s+(j%2)*cw*.4),round(y+180*s+(j//2)*70*s),round(cw*.32),round(56*s),c,random.choice([-4,-2,2,4])) for j in range(n[k]))
    return o
header('rose-thorn-bud-illustration',safe(cols(450,230,700,470,1.3,(3,2,4)),1.0,800,490))
stage('rose-thorn-bud-topic',f'<rect x="60" y="40" width="280" height="50" rx="10" fill="{B}"/><rect x="80" y="58" width="180" height="14" rx="7" fill="#fff" opacity=".6"/>'+rose_(110,150,.55)+thorn(200,160,.55)+bud(290,160,.55))
stage('rose-thorn-bud-write',person(110,120,1,SKIN[2])+note(200,60,56,52,RP,-4)+note(260,90,56,52,TB,3)+note(220,150,56,52,BG,-2)+ptimer(340,50,24,.5))
stage('rose-thorn-bud-post',cols(40,20,320,220,.45,(2,2,2)))
stage('rose-thorn-bud-cluster',''.join(note(60+(k%2)*60,60+(k//2)*60,50,46,c,[-3,3][k%2]) for k,c in enumerate((RP,RP,RP,RP)))+f'<ellipse cx="120" cy="115" rx="90" ry="80" fill="none" stroke="{B}" stroke-width="4" stroke-dasharray="10 8"/>'+''.join(note(250+(k%2)*60,70+(k//2)*60,50,46,TB,[-3,3][k%2]) for k in range(3))+f'<ellipse cx="300" cy="115" rx="85" ry="80" fill="none" stroke="{B}" stroke-width="4" stroke-dasharray="10 8"/>')
stage('rose-thorn-bud-act',note(70,50,260,170,"#fff")+''.join(f'<circle cx="110" cy="{90+k*50}" r="12" fill="{[TB,BG,BG][k]}"/><path d="M140 {90+k*50} H{270-k*30}" {st(8,"#9aa9b8")}/>' for k in range(3))+person(330,150,.7,SKIN[0]))
print('ok')
