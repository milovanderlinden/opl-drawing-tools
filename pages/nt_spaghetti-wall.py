import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
NC=[Y,PK,LG,BL,OR]
def bulb(x,y,s=1,c=Y):
    return f'<circle cx="{x}" cy="{y}" r="{30*s:.0f}" fill="{c}" stroke="{B}" stroke-width="{5*s:.1f}"/><rect x="{x-14*s:.0f}" y="{y+26*s:.0f}" width="{28*s:.0f}" height="{18*s:.0f}" rx="{4*s:.0f}" fill="{B}"/>'
def noodle(x1,y1,x2,y2,c="#e8b04a",w=5):
    mx,my=(x1+x2)/2,(y1+y2)/2
    return f'<path d="M{x1} {y1} Q{mx+40} {my-50} {mx} {my} T{x2} {y2}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def wallb(x,y,w,h): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff"/></g>'
# header: wall with idea clusters joined by noodles, person adding one
random.seed(4)
o=wallb(430,200,740,520)
cl=[(520,300),(760,280),(1000,320),(600,520),(880,540),(1080,560)]
for i,(a,b) in enumerate([(0,1),(1,2),(0,3),(1,4),(3,4),(2,5),(4,5),(1,3)]):
    o+=noodle(cl[a][0]+40,cl[a][1]+35,cl[b][0]+40,cl[b][1]+35)
for k,(x,y) in enumerate(cl):
    for j in range(3 if k!=5 else 1):
        o+=note(x+[0,34,10][j]-10,y+[0,20,50][j]-10,80,64,NC[(k+j)%5],random.choice([-5,-3,3,5]),2)
o+=bulb(820,430,1.3)
o+=person(1150,640,1.4,SKIN[1])+note(1060,470,80,64,OR,8,2)
header('spaghetti-wall-illustration',safe(o,1.0,800,480))
# stages
s1=wallb(70,40,260,180)+f'<rect x="70" y="40" width="260" height="22" rx="10" fill="{B}"/><rect x="70" y="52" width="260" height="10" fill="{B}"/>'+f'<path d="M100 220 V240 M300 220 V240" {st(8,B)}/>'
s2=wallb(150,40,220,180)+note(190,90,80,64,Y,-4,2)+bulb(240,60,.6)+person(80,110,1.1,SKIN[0])
s3=wallb(70,40,260,180)+noodle(130,110,230,110)+noodle(230,110,250,170)+note(90,70,80,64,Y,-4,2)+note(200,70,70,56,PK,3,2)+note(220,140,70,56,LG,-3,2)+qmark(310,100,.6,R)
s4=wallb(70,40,260,180)+''.join(note(90+k*80,90,64,56,NC[k],[-3,2,4][k],2) for k in range(3))+''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{R}"/>' for x,y in ((190,170),(210,170),(230,170),(110,170),(290,170),(200,190)))
s5=note(70,90,90,74,Y,-3,2)+arrow(180,128,250,128,B,8)+rocket(310,128,1.0,G) if True else ''
s6=wallb(70,40,260,180)+note(100,80,80,64,Y,-4,2)+f'<g opacity=".45">'+note(220,110,80,64,"#c7d3df",3,2)+'</g>'+bad(290,190,22)
for n,b in (('setup',s1),('add',s2),('build',s3),('vote',s4),('grow',s5),('prune',s6)): stage('spaghetti-wall-'+n,b)
# panel: three areas on the wall
o=wallb(80,60,1040,560)
o+=f'<path d="M720 120 V620" stroke="#c7d3df" stroke-width="6" stroke-dasharray="14 12"/>'
o+=f'<rect x="760" y="120" width="330" height="500" rx="12" fill="#eef2f6"/>'+flag(800,150,.8,R)
random.seed(9)
pts=[(150,170),(330,150),(520,190),(190,380),(420,360),(600,420),(260,520),(500,540)]
for a,b in [(0,1),(1,2),(0,3),(3,4),(4,5),(1,4),(4,7),(6,7)]:
    o+=noodle(pts[a][0]+50,pts[a][1]+40,pts[b][0]+50,pts[b][1]+40)
for k,(x,y) in enumerate(pts): o+=note(x,y,100,80,NC[k%5],random.choice([-5,-3,3,5]),2)
for k,(x,y) in enumerate([(820,260),(950,300),(830,430),(960,470)]): o+=note(x,y,100,80,[OR,OR,Y,LG][k],[-3,4,3,-4][k],2)
o+=person(400,690,.95,SKIN[2])+person(1000,690,.95,SKIN[3])+bulb(462,660,.7)
panel('spaghetti-wall-areas',f'<g transform="translate(0,-20)">'+o+'</g>')
print('ok')
