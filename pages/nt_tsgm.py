import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def lvl(v): return "#d5dde6" if v<=2 else (Y if v<=5 else (LG if v<=8 else G))
def grid(x,y,vals,cw,ch,gap,cols=None):
    o=''
    for r,row in enumerate(vals):
        for c,v in enumerate(row):
            cx=x+c*(cw+gap); cy=y+r*(ch+gap)
            o+=f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="10" fill="#fff" stroke="{B}" stroke-width="4"/>'
            if v: o+=f'<rect x="{cx+8}" y="{cy+ch-8-(ch-16)*v/10:.0f}" width="{cw-16}" height="{(ch-16)*v/10:.0f}" rx="5" fill="{lvl(v)}"/>'
    return o
# header: three people with a grid, growing
V=[[6,4,5,9],[2,2,3,4],[9,8,7,3]]
H=''.join(person(450,300+k*150,0.95,SKIN[k]) for k in range(3))
H+=grid(525,235,V,110,125,20)
H+=arrow(1060,640,1150,290,G,12)
header('team-skill-growth-matrix-illustration',H)
# example panel: the matrix, with a pairing link Charlie -> Bob
P_=''.join(person(150,170+k*200,1.0,SKIN[k]) for k in range(3))
P_+=grid(260,90,V,170,160,40)
P_+=f'<path d="M95 560 C20 520 20 420 95 380" {st(8,R)} stroke-dasharray="16 12"/>'+arrow(60,420,92,382,R,8)
P_+=f'<rect x="250" y="490" width="190" height="180" rx="16" fill="none" stroke="{R}" stroke-width="7"/>'
panel('team-skill-growth-matrix-example',P_)
# scale panel: four bars growing in steps
P2=''
for k,(v,c) in enumerate(((2,"#d5dde6"),(5,Y),(8,LG),(10,G))):
    x=240+k*240; h=v*50
    P2+=f'<rect x="{x}" y="{620-h}" width="160" height="{h}" rx="14" fill="{c}" stroke="{B}" stroke-width="5"/>'
panel('team-skill-growth-matrix-scale',P2)
stage('team-skill-growth-matrix-prepare',grid(100,50,[[0,0,0],[0,0,0]],60,70,14))
stage('team-skill-growth-matrix-assess',person(110,150,1.0,SKIN[0])+grid(190,60,[[3,6,2]],50,130,12))
stage('team-skill-growth-matrix-checkin',grid(110,50,[[2,3,5]],50,160,12)+arrow(300,190,330,80,G,8))
stage('team-skill-growth-matrix-celebrate',f'<rect x="100" y="140" width="70" height="60" rx="8" fill="{Y}" stroke="{B}" stroke-width="4"/><rect x="200" y="60" width="70" height="140" rx="8" fill="{G}" stroke="{B}" stroke-width="4"/>'+arrow(150,110,230,40,R,7)+ok(320,80,28))
print('ok')
