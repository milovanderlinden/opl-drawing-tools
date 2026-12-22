import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
o=board2(500,230,520,330,3,{0:[Y,PK,BL],1:[OR,LG],2:[Y,LG,BL]},(1,0))+ptimer(1110,300,62,.7)
for i in range(5): o+=person(530+i*115,640+(i%2)*30,1.15,SKIN[i%4])
header('daily-standup-illustration',o)
# two ways
o=f'<rect x="30" y="40" width="540" height="720" rx="24" fill="#eef2f6"/><rect x="630" y="40" width="540" height="720" rx="24" fill="#eef2f6"/>'
icons=[(BL,f'<path d="M20 -30 A40 40 0 1 0 40 10" {st(11,B)}/><path d="M4 -48 L24 -30 L4 -12" {st(11,B)}/>'),(G,arrow(-40,0,40,0,B,12)),(P,excl(0,0,38))]
for k,(c,ic) in enumerate(icons):
    y=90+k*220; o+=icard(80,y,440,180,None,f'<rect x="80" y="{y}" width="18" height="180" rx="9" fill="{c}"/><g transform="translate(200 {y+90})">{ic}</g>'+person(400,y+50,1.0,SKIN[k]))
o+=board2(670,130,460,400,4,{0:[Y,PK],1:[OR,LG,BL],2:[LG],3:[BL,PK,LG]},(1,0))
o+=arrow(1110,620,700,620,R,14)
panel('daily-standup-two-ways',o)
# remote
o=f'<rect x="30" y="120" width="760" height="560" rx="24" fill="#1e2b3a"/>'
for k in range(6):
    x=60+(k%3)*240; y=150+(k//3)*260
    o+=f'<rect x="{x}" y="{y}" width="220" height="240" rx="14" fill="#3f5f80"/>'+person(x+110,y+80,1.2,"#c7d3df")
o+=ptimer(990,250,95,.75)+plist(840,420,320,260)
panel('daily-standup-remote',o)
stage('daily-standup-gather',board2(130,30,150,100,3,{0:[Y],1:[OR],2:[LG]})+person(110,160,1,SKIN[0])+person(200,170,1,SKIN[1])+person(290,160,1,SKIN[2]))
stage('daily-standup-park',plist(110,40,180,180))
print('ok')