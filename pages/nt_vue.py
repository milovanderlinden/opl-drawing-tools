import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
LGN='#cfe9b8'; LYL='#fbe8a6'; LRD='#f6c1b5'
def grid(x,y,cw,ch,s=1):
    cols=[[LYL,LGN,LGN],[LRD,LYL,LGN],[LRD,LRD,LYL]]  # rows value high->low, cols urgency low->high
    o=''
    for r in range(3):
        for c in range(3):
            o+=f'<rect x="{x+c*cw:.0f}" y="{y+r*ch:.0f}" width="{cw-10*s:.0f}" height="{ch-10*s:.0f}" rx="{8*s:.0f}" fill="{cols[r][c]}"/>'
    import random; random.seed(4)
    for k in range(9):
        r=random.randrange(3); c=random.randrange(3)
        nx=x+c*cw+15*s+random.random()*(cw-80*s); ny=y+r*ch+15*s+random.random()*(ch-80*s)
        o+=note(nx,ny,50*s,50*s,"#fff7c2",random.choice([-6,-3,3,6]),0)
    return o
def flame(x,y,s=1): return f'<path d="M{x} {y-50*s:.0f} C{x+40*s:.0f} {y-10*s:.0f} {x+40*s:.0f} {y+40*s:.0f} {x} {y+46*s:.0f} C{x-40*s:.0f} {y+40*s:.0f} {x-40*s:.0f} {y} {x-12*s:.0f} {y-20*s:.0f} C{x-8*s:.0f} {y} {x} {y+4*s:.0f} {x} {y-50*s:.0f}Z" fill="{R}"/><path d="M{x} {y+6*s:.0f} C{x+18*s:.0f} {y+20*s:.0f} {x+16*s:.0f} {y+40*s:.0f} {x} {y+42*s:.0f} C{x-16*s:.0f} {y+40*s:.0f} {x-16*s:.0f} {y+22*s:.0f} {x} {y+6*s:.0f}Z" fill="{Y}"/>'
def gem(x,y,s=1): return f'<path d="M{x-40*s:.0f} {y-14*s:.0f} L{x-22*s:.0f} {y-36*s:.0f} H{x+22*s:.0f} L{x+40*s:.0f} {y-14*s:.0f} L{x} {y+40*s:.0f}Z" fill="{BL}" stroke="{B}" stroke-width="{5*s:.0f}" stroke-linejoin="round"/><path d="M{x-40*s:.0f} {y-14*s:.0f} H{x+40*s:.0f} M{x-12*s:.0f} {y-14*s:.0f} L{x} {y+40*s:.0f} L{x+12*s:.0f} {y-14*s:.0f}" {st(4*s,B)}/>'
def hourglass(x,y,s=1): return f'<path d="M{x-30*s:.0f} {y-44*s:.0f} H{x+30*s:.0f} L{x+4*s:.0f} {y} L{x+30*s:.0f} {y+44*s:.0f} H{x-30*s:.0f} L{x-4*s:.0f} {y} Z" fill="#fff" stroke="{B}" stroke-width="{6*s:.0f}" stroke-linejoin="round"/><path d="M{x-16*s:.0f} {y+36*s:.0f} H{x+16*s:.0f} L{x} {y+18*s:.0f}Z" fill="{Y}"/><path d="M{x-18*s:.0f} {y-34*s:.0f} H{x+18*s:.0f} L{x} {y-14*s:.0f}Z" fill="{Y}"/>'
H=grid(560,230,180,180,1.0)
H+=gem(480,320,.9)+gem(480,500,.6)+gem(480,670,.35)
H+=flame(650,800,.4)+flame(830,800,.6)+flame(1010,800,.8) if False else ''
H+=arrow(560,800,1080,800,R,8)+flame(1120,790,.5)
header('vue-your-priorities-illustration',safe(H,.92,800,520))
stage('vue-your-priorities-value',gem(200,130,1.8))
stage('vue-your-priorities-urgency',flame(200,130,1.7))
stage('vue-your-priorities-effort',hourglass(200,130,1.7))
print('ok')
