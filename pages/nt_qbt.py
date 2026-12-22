import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def card(x,y,s=1,c=Y): return f'<rect x="{x}" y="{y}" width="{70*s:.0f}" height="{50*s:.0f}" rx="{6*s:.0f}" fill="{c}" stroke="{B}" stroke-width="{3*s:.0f}" filter="url(#sh)"/>'
def stamp(x,y,s=1): return f'<path d="M{x-20*s:.0f} {y-50*s:.0f} H{x+20*s:.0f} V{y-20*s:.0f} H{x+40*s:.0f} V{y} H{x-40*s:.0f} V{y-20*s:.0f} H{x-20*s:.0f}Z" fill="{G}" stroke="{B}" stroke-width="{4*s:.0f}" stroke-linejoin="round"/><rect x="{x-46*s:.0f}" y="{y+6*s:.0f}" width="{92*s:.0f}" height="{12*s:.0f}" rx="{4*s:.0f}" fill="{B}"/>'
def clock(x,y,r,s=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{B}" stroke-width="{6*s:.0f}"/><path d="M{x} {y} V{y-r*.6:.0f} M{x} {y} L{x+r*.45:.0f} {y+r*.2:.0f}" {st(6*s,B)}/>'
H=f'<rect x="430" y="300" width="230" height="330" rx="18" fill="#e3f1fb"/><rect x="940" y="300" width="230" height="330" rx="18" fill="#dff0d0"/>'
H+=person(545,450,1.2,SKIN[0])+person(1055,450,1.2,SKIN[2])
H+=arrow(670,600,930,600,B,7)
H+=''.join(card(690+k*80,520,1.0,[Y,PK,BL][k]) for k in range(3))
H+=f'<path d="M920 480 V640" stroke="{R}" stroke-width="8" stroke-dasharray="14 10"/>'
H+=stamp(800,420,1.2)+clock(800,250,60)
header('the-queue-between-teams-illustration',H)
# timeline panel: rows A,B,C; before (orange) and after (green) waits; approval line moved
x0,x3=200,1000
X=lambda h:x0+(h-9)*(x3-x0)/3
P_=''.join(f'<path d="M{X(h):.0f} 90 V700" stroke="#d5dde6" stroke-width="3"/>' for h in (9,10,11,12))
P_+=f'<path d="M{X(12):.0f} 80 V710" stroke="{OR}" stroke-width="6" stroke-dasharray="14 10"/>'
P_+=f'<path d="M{X(10):.0f} 80 V710" stroke="{G}" stroke-width="6" stroke-dasharray="14 10"/>'
P_+=arrow(X(12)-10,60,X(10)+20,60,B,6)
rows=[(9,12,10),(9,12,11),(10,12,10)]
for k,(arr,bef,aft) in enumerate(rows):
    y=170+k*200
    P_+=f'<circle cx="80" cy="{y+20}" r="30" fill="{B}"/>'+''.join(f'<circle cx="{80+(j-k/2)*16:.0f}" cy="{y+20}" r="6" fill="#fff"/>' for j in range(k+1))
    P_+=f'<rect x="{X(arr):.0f}" y="{y-10}" width="{X(bef)-X(arr):.0f}" height="26" rx="13" fill="{OR}"/>'
    if aft>arr: P_+=f'<rect x="{X(arr):.0f}" y="{y+34}" width="{X(aft)-X(arr):.0f}" height="26" rx="13" fill="{G}"/>'
    else: P_+=f'<circle cx="{X(arr):.0f}" cy="{y+47}" r="13" fill="{G}"/>'
    if k==1: P_+=f'<circle cx="{X(11):.0f}" cy="{y+47}" r="18" fill="none" stroke="{B}" stroke-width="5"/>'
panel('the-queue-between-teams-timeline',P_)
stage('the-queue-between-teams-handoff',person(110,150,1.0,SKIN[0])+arrow(160,130,240,130,B,8)+person(290,150,1.0,SKIN[2]))
stage('the-queue-between-teams-wait',''.join(f'<rect x="{80+o}" y="{60+k*55}" width="{w}" height="28" rx="14" fill="{OR}"/>' for k,(o,w) in enumerate(((0,240),(0,240),(80,160)))))
stage('the-queue-between-teams-move',f'<path d="M300 40 V220" stroke="{OR}" stroke-width="7" stroke-dasharray="12 9"/><path d="M140 40 V220" stroke="{G}" stroke-width="7" stroke-dasharray="12 9"/>'+arrow(290,130,160,130,B,8))
stage('the-queue-between-teams-capacity',f'<rect x="120" y="50" width="160" height="150" rx="12" fill="#fff" stroke="{B}" stroke-width="8"/><rect x="120" y="50" width="160" height="40" rx="12" fill="{R}"/><rect x="120" y="76" width="160" height="14" fill="{R}"/>'+''.join(f'<rect x="{140+k*36}" y="{108+j*30}" width="22" height="18" rx="3" fill="{OR if (k,j)!=(3,2) else G}"/>' for k in range(4) for j in range(3)))
stage('the-queue-between-teams-trial',flag(200,130,1.2,G))
print('ok')
