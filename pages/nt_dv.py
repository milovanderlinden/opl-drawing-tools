import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
DC=[R,B,G,"#e0b100"]
def dots(x,y,n,cols=6,r=11,gap=30,seed=1):
    rnd=random.Random(seed)
    return ''.join(f'<circle cx="{x+(k%cols)*gap}" cy="{y+(k//cols)*gap}" r="{r}" fill="{rnd.choice(DC)}"/>' for k in range(n))
def optrow(x,y,w,n,seed,label_w=150,best=False,r=11,gap=30,h=None):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h or max(70,((n-1)//((w-label_w-40)//gap)+1)*gap+30)}" rx="10" fill="{"#eef8e4" if best else "#f3f5f8"}"/>'
    o+=f'<rect x="{x+20}" y="{y+22}" width="{label_w-40}" height="14" rx="7" fill="#9aa7b5"/><rect x="{x+20}" y="{y+44}" width="{label_w-70}" height="12" rx="6" fill="#c7d3df"/>'
    return o+dots(x+label_w+10,y+26,n,(w-label_w-40)//gap,r,gap,seed)
def board(x,y,w,h): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff"/></g>'

# ---------- header ----------
o=board(430,200,620,600)
for k,(n,best) in enumerate(((5,False),(9,True),(2,False),(6,False))):
    y=225+k*142
    o+=f'<rect x="455" y="{y}" width="570" height="118" rx="12" fill="{"#eef8e4" if best else "#f3f5f8"}"/><rect x="478" y="{y+40}" width="110" height="16" rx="8" fill="#9aa7b5"/><rect x="478" y="{y+66}" width="80" height="14" rx="7" fill="#c7d3df"/>'
    o+=dots(625,y+59,n,9,18,44,k+3)
    if best: o+=ok(1000,y+20,26)
o+=f'<circle cx="889" cy="{225+3*142+59}" r="18" fill="{R}" stroke="#fff" stroke-width="5"/>'
o+=person(1110,620,1.4,SKIN[0])+f'<path d="M1075 680 L905 {225+3*142+62}" {st(14,SKIN[0])}/>'
header('dot-voting-illustration',o)

# ---------- board panel ----------
o=board(60,40,1080,720)
counts=(14,5,22,9,2,12)
for k,n in enumerate(counts):
    col,row=k%2,k//2
    o+=optrow(90+col*530,70+row*230,500,n,k+11,170,n==max(counts),13,32,200)
    if n==max(counts): o+=ok(90+col*530+130,70+row*230+100,26)
panel('dot-voting-board',o)

# ---------- materials panel: in person and online ----------
o=''
# sheet of sticky dots
o+=f'<g filter="url(#sh)"><rect x="90" y="150" width="300" height="380" rx="14" fill="#fff"/></g>'
for k in range(20): o+=f'<circle cx="{150+(k%4)*60}" cy="{210+(k//4)*66}" r="22" fill="{DC[k//5]}"/>'
o+=marker(470,560,1.4,-25)
# options on cards
for k in range(3): o+=f'<g filter="url(#sh)"><rect x="520" y="{140+k*130}" width="180" height="100" rx="8" fill="{[Y,LG,BL][k]}"/></g><rect x="545" y="{170+k*130}" width="120" height="12" rx="6" fill="#00000030"/>'+dots(725,190+k*130,[3,1,2][k],3,14,32,k)
# online
o+=screen(820,170,320,240)+''.join(f'<rect x="850" y="{200+k*60}" width="130" height="40" rx="6" fill="{[Y,LG,BL][k]}"/>' for k in range(3))+dots(1000,220,3,3,13,34,5)+dots(1000,340,2,3,13,34,8)
o+=f'<rect x="900" y="410" width="160" height="40" fill="{B}"/><rect x="860" y="450" width="240" height="18" rx="9" fill="{B}"/>'
panel('dot-voting-materials',o)

# ---------- stages ----------
def mini_board(x,y,w,rows,ns,best=None,sc=1):
    o=board(x,y,w,rows*44*sc+16)
    for k in range(rows):
        yy=y+10+k*44*sc
        o+=f'<rect x="{x+12}" y="{yy+12}" width="{50*sc:.0f}" height="10" rx="5" fill="#9aa7b5"/>'
        o+=dots(x+80*sc,yy+18,ns[k],8,8*sc,22*sc,k+2)
        if best==k: o+=ok(x+w-22,yy+17,15)
    return o
stage('dot-voting-prepare', mini_board(100,50,220,4,[0,0,0,0])+marker(340,200,.7,-25))
stage('dot-voting-explain', person(120,110,1.1,SKIN[0])+''.join(f'<circle cx="{220+k*50}" cy="130" r="20" fill="{DC[k]}"/>' for k in range(3)))
stage('dot-voting-vote', mini_board(70,50,240,4,[2,4,1,2])+person(340,120,.9,SKIN[1])+f'<circle cx="300" cy="150" r="12" fill="{R}" stroke="#fff" stroke-width="3"/>')
stage('dot-voting-count', ''.join(f'<rect x="{90+k*60}" y="{210-h}" width="42" height="{h}" rx="6" fill="{G if h==150 else B}"/>' for k,h in enumerate((70,150,40,95,55))))
stage('dot-voting-discuss', person(140,120,1.0,SKIN[0])+person(270,120,1.0,SKIN[2])+bub_ if False else person(140,130,1.0,SKIN[0])+person(270,130,1.0,SKIN[2])+speech(170,60,.8)+speech(300,60,.8))
stage('dot-voting-decide', mini_board(90,50,230,4,[2,6,1,3],best=1))
print('ok')
