import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#1f2d3d"
def blk(x,y,w,h,c): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/></g>'
def comp(x,y,c=PK,w=120,h=70): return blk(x-w/2,y-h/2,w,h,c)+f'<rect x="{x-w/2+16:.0f}" y="{y-8}" width="{w-50}" height="12" rx="6" fill="#00000028"/>'

# ---------- header: architecture growing sprint by sprint ----------
o=f'<path d="M430 760 H1170" {st(10,"#9aa7b5")}/>'
stacks=[(520,[(B,)]),(700,[(B,),(BL,)]),(880,[(B,),(BL,),(G,)]),(1060,[(B,),(BL,),(G,),(OR,)])]
for x,bl in stacks:
    for k,(c,) in enumerate(bl):
        w=120 if k%2==0 else 90
        o+=blk(x-w/2,690-k*82,w,70,c)
for x in (610,790,970): o+=arrow(x-20,725,x+20,725,R,8)
o+=f'<path d="M1060 444 V340" {st(8,D)}/>'+f'<path d="M1060 340 L1115 358 L1060 376Z" fill="{G}"/>'
header('emerging-architecture-illustration',o)

# ---------- sprints panel ----------
o=''
# components discovered in Event Storming
for k in range(10): o+=f'<g filter="url(#sh)"><rect x="{40+(k%2)*80}" y="{150+(k//2)*90}" width="70" height="70" rx="4" fill="{[PK,PK,Y,PK,PK,Y,PK,Y,PK,PK][k]}"/></g>'
o+=f'<path d="M220 120 V760 M650 120 V760" stroke="#c7d3df" stroke-width="10" stroke-dasharray="40 30"/>'
# sprint 1: SSO <-> front end
o+=comp(430,280,PK,170,90)+f'<circle cx="495" cy="250" r="14" fill="{B}"/>'
o+=comp(430,520,PK,170,90)
o+=arrow(410,470,410,330,D,7)+arrow(450,330,450,470,D,7)
# sprint 2: + course services with databases
o+=comp(1030,280,PK,170,90)+f'<circle cx="1095" cy="250" r="14" fill="{B}"/>'
o+=comp(1030,520,PK,170,90)
o+=arrow(1010,470,1010,330,D,7)+arrow(1050,330,1050,470,D,7)
o+=comp(790,380,PK,160,84)+dbase(790,260,1.0)
o+=comp(790,640,PK,160,84)+dbase(790,520,1.0)
o+=arrow(945,500,875,400,D,7)+arrow(945,560,875,620,D,7)
panel('emerging-architecture-sprints',o)

# ---------- group-think panel ----------
o=f'<g filter="url(#sh)"><rect x="250" y="60" width="700" height="400" rx="14" fill="#fff"/></g>'
for k,(x,y,c) in enumerate(((330,120,Y),(470,150,PK),(610,110,BL),(750,140,LG),(380,280,BL),(540,300,Y),(700,290,PK),(830,250,Y))):
    o+=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="90" height="90" rx="4" fill="{c}" transform="rotate({(k*7)%11-5} {x+45} {y+45})"/></g>'
o+=f'<path d="M420 165 L470 195 M560 195 L610 155 M700 155 L750 185 M470 325 L540 345 M630 345 L700 335 M790 335 L830 295" {st(6,"#9aa7b5")}/>'
for k,(x,c) in enumerate(((240,SKIN[0]),(420,SKIN[2]),(600,P),(780,SKIN[1]),(960,SKIN[3]))):
    o+=person(x,560,1.25,c)
panel('emerging-architecture-groupthink',o)

# ---------- stages ----------
stage('emerging-architecture-just-enough', blk(140,150,120,60,B)+blk(160,90,80,56,BL)+f'<path d="M200 80 V40" {st(6,D)}/><path d="M200 40 L240 52 L200 64Z" fill="{G}"/>')
stage('emerging-architecture-together', ''.join(person(90+k*75,120,.8,[SKIN[0],SKIN[2],P,SKIN[1]][k]) for k in range(4))+''.join(f'<rect x="{80+k*75}" y="40" width="40" height="40" rx="3" fill="{[Y,PK,BL,LG][k]}"/>' for k in range(4)))
stage('emerging-architecture-automate', gear(150,130,58,B,9,"#e3e9f0")+arrow(220,130,262,130,R,7)+person(310,110,1.0,SKIN[2]))
stage('emerging-architecture-data', dbase(120,130,1.4)+arrow(175,130,230,130,R,7)+f'<rect x="250" y="90" width="90" height="80" rx="10" fill="#fff" stroke="{B}" stroke-width="7"/>'+spark(262,105,66,50,[.1,.4,.3,.7,.9],G))
stage('emerging-architecture-iterate', ''.join(blk(70+k*72,210-(k+1)*38,56,(k+1)*38,[B,BL,G,OR][k]) for k in range(4)))
print('ok')
