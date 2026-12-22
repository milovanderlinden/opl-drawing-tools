import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
BLUE="#9ec9f0"; PINK=PK
def sn(x,y,c,s=1,r=0): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{46*s:.0f}" height="{46*s:.0f}" rx="3" fill="{c}" transform="rotate({r} {x+23*s:.0f} {y+23*s:.0f})"/></g>'
def zone(x,y,w,h,hc,icon):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#fff"/></g>'
    o+=f'<rect x="{x}" y="{y}" width="{w}" height="14" rx="7" fill="{hc}"/>'
    return o+icon
def darr(x1,y1,x2,y2,c="#1f2d3d",w=9): return arrow(x1,y1,x2,y2,c,w)+arrow(x2,y2,x1,y1,c,w)

# ---------- canvas panel ----------
o=''
o+=zone(40,140,230,330,G,flag(130,290,1.1,G))
o+=zone(330,90,380,330,B,mapicon(520,220,1.1))
o+=zone(790,90,370,330,R,group(975,210,SKIN[0],1.5))
o+=zone(450,480,520,290,P,gear(640,620,60,B,9,"#fff")+gear(745,585,40,B,8,"#fff"))
o+=arrow(275,300,325,300,"#1f2d3d",9)
o+=darr(725,250,775,250)+darr(600,430,640,470)+darr(870,430,830,470)
# challenges (blue) and bright spots (pink)
for x,y,c,r in ((380,320,BLUE,-4),(440,325,BLUE,3),(500,318,PINK,-2),(850,320,BLUE,2),(910,325,PINK,-3),(970,318,PINK,4),(520,690,BLUE,3),(830,680,BLUE,-3),(890,690,PINK,2)):
    o+=sn(x,y,c,1.25,r)
panel('dominating-forces-canvas',o)

# ---------- mindsets panel (redrawn from the Agile Alliance report) ----------
o=f'<rect x="150" y="60" width="900" height="680" rx="120" fill="#eef1f5" stroke="#c7d3df" stroke-width="5"/>'
o+=f'<rect x="420" y="150" width="360" height="500" rx="60" fill="#e2eefb" stroke="{B}" stroke-width="6"/>'
for x,y,c in ((450,190,G),(620,190,G),(450,430,G),(620,430,G)):
    o+=f'<rect x="{x}" y="{y}" width="130" height="180" rx="12" fill="{c}"/>'+check(x+65,y+90,1.5,"#fff",10)
for (cx,cy,dx) in ((150,260,1),(150,560,1),(1050,260,-1),(1050,560,-1)):
    ax0=cx+dx*90; ax1=cx+dx*255
    o+=f'<path d="M{ax0} {cy-60} H{ax1} V{cy-110} L{cx+dx*330} {cy} L{ax1} {cy+110} V{cy+60} H{ax0}Z" fill="#c9d6ea"/>'
    o+=''.join(f'<circle cx="{cx+dx*(130+k*0)}" cy="{cy-30+k*30}" r="8" fill="{R}"/><rect x="{min(cx+dx*150,cx+dx*230)}" y="{cy-36+k*30}" width="80" height="12" rx="6" fill="#8fa3bf"/>' for k in range(3))
    o+=f'<g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="95" fill="{B}"/></g>'
o+=person(150,240,.9,"#fff")+f'<path d="M112 590 L140 560 L162 578 L192 536" {st(10,"#fff")}/><path d="M172 532 H194 V554" {st(10,"#fff")}/>'+gear(1050,260,40,"#fff",9,B)+f'<circle cx="1050" cy="560" r="42" fill="none" stroke="#fff" stroke-width="10"/><path d="M1050 528 V592 M1032 542 Q1050 526 1066 542 Q1050 560 1034 578 Q1050 594 1068 578" {st(8,"#fff")}/>'
panel('dominating-forces-mindsets',o)

# ---------- header ----------
o=''
o+=f'<g filter="url(#sh)"><circle cx="520" cy="320" r="85" fill="#fff"/></g>'+flag(505,320,1.05,G)
o+=f'<g filter="url(#sh)"><circle cx="800" cy="320" r="95" fill="#fff"/></g>'+mapicon(800,320,.95)
o+=f'<g filter="url(#sh)"><circle cx="1070" cy="320" r="95" fill="#fff"/></g>'+group(1070,300,SKIN[0],1.15)
o+=f'<g filter="url(#sh)"><circle cx="935" cy="610" r="95" fill="#fff"/></g>'+gear(915,605,46,B,9,"#fff")+gear(985,575,30,B,8,"#fff")
o+=arrow(615,320,695,320,"#1f2d3d",9)+darr(905,320,965,320)+darr(850,410,890,520)+darr(1030,410,990,520)
for x,y,c,r in ((470,560,BLUE,-6),(560,580,PINK,5),(500,660,BLUE,4),(600,680,PINK,-5),(700,620,BLUE,3)):
    o+=sn(x,y,c,1.6,r)
header('dominating-forces-illustration',o)

# ---------- stages ----------
stage('dominating-forces-goals', flag(185,140,1.1,G))
stage('dominating-forces-strategies', mapicon(130,130,.9)+''.join(sn(220+(k%3)*52,70+(k//3)*60,[Y,LG,OR][k%3],1.0,(k*7)%9-4) for k in range(6)))
stage('dominating-forces-challenges', group(110,120,SKIN[0],.9)+''.join(sn(190+(k%3)*55,60+(k//3)*65,BLUE,1.05,(k*5)%7-3) for k in range(6)))
stage('dominating-forces-bright', group(110,120,SKIN[2],.9)+''.join(sn(190+(k%3)*55,60+(k//3)*65,PINK,1.05,(k*5)%7-3) for k in range(5))+f'<circle cx="335" cy="190" r="22" fill="{Y}"/>')
stage('dominating-forces-mitigate', ''.join(sn(80+k*30,90+k*10,BLUE,1.0,k*4-4) for k in range(3))+arrow(200,130,250,130,R,7)+shield(300,130,.9,G))
print('ok')
