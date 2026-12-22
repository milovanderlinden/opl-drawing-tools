import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def sheet_(x,y,w,h,c="#fff",lines=5,r=0):
    o=f'<g transform="rotate({r} {x+w/2} {y+h/2})"><g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}"/></g>'
    o+=''.join(f'<rect x="{x+w*.12:.0f}" y="{y+h*(.18+k*.15):.0f}" width="{w*[.76,.6,.7,.5,.66,.4][k%6]:.0f}" height="{max(3,h*.04):.0f}" rx="2" fill="#c7d3df"/>' for k in range(lines))
    return o+'</g>'
def star(x,y,r,c=Y): 
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(math.radians(k*36)):.0f},{y-(r if k%2==0 else r*.45)*math.cos(math.radians(k*36)):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
# header: individuals' sheets converge into one statement with a star
o=''
for k,(x,y,c) in enumerate([(520,330,SKIN[2]),(520,620,R),(1080,330,SKIN[0]),(1080,620,OR)]):
    o+=person(x,y-40,1.0,c)+sheet_(x-40 if x<800 else x-40,y+50,80,100,"#fff",4,[-6,5,4,-5][k])
    o+=f'<path d="M{x+(70 if x<800 else -70)} {y+90} Q{800 if True else 0} {y+90} {800+(-90 if x<800 else 90)} {500}" {st(5,"#9aa9b8")} stroke-dasharray="10 8"/>'
o+=sheet_(700,390,200,250,"#fff",6)+star(800,370,40)
header('raison-detre-illustration',safe(o,1.1,800,490))
# stages
stage('raison-detre-write',person(110,110,1,SKIN[2])+sheet_(200,70,100,130,"#fff",5,4)+marker(320,170,.8)+qmark(110,55,.55))
stage('raison-detre-read',person(90,120,1,SKIN[2])+sheet_(130,120,60,76,"#fff",3,-6)+speech(220,70,1.2,"#fff",B)+person(330,160,.6,SKIN[0])+person(270,190,.5,R))
stage('raison-detre-again',sheet_(80,60,110,140,"#fff",5,-6)+f'<path d="M210 130 Q240 90 270 130" {st(6,R)}/><path d="M256 118 L272 132 L276 112" {st(6,R)}/>'+sheet_(270,60,110,140,"#fff",3,5)+marker(380,180,.7))
stage('raison-detre-unite',f'<ellipse cx="200" cy="170" rx="140" ry="50" fill="#d8c3a0"/>'+sheet_(160,130,80,70,"#fff",3,0)+''.join(person(x,y,.6,c) for x,y,c in ((70,90,SKIN[2]),(150,60,R),(250,60,SKIN[0]),(330,90,OR)))+star(200,145,14))
# panel: poster on the wall
o=f'<rect x="0" y="640" width="1200" height="160" fill="#e3ebf2"/>'+f'<rect x="390" y="90" width="420" height="520" rx="8" fill="{B}"/>'+sheet_(420,120,360,460,"#fff",5)+star(600,170,42)
o+=group(220,500,SKIN[2],1.6)+group(990,500,SKIN[0],1.6)+f'<path d="M560 90 V60 H640 V90" {st(5,"#9aa9b8")}/>'
panel('raison-detre-poster',o)
print('ok')
