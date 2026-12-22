import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"
def star(x,y,r,c=Y):
    import math
    pts=' '.join(f'{x+(r if k%2==0 else r*.45)*math.sin(k*math.pi/5):.0f},{y-(r if k%2==0 else r*.45)*math.cos(k*math.pi/5):.0f}' for k in range(10))
    return f'<polygon points="{pts}" fill="{c}"/>'
def bars(x,y,w,n,h=12,c="#c7d3df",gap=24):
    return ''.join(f'<rect x="{x}" y="{y+k*gap:.0f}" width="{w*(.95 if k%3!=2 else .6):.0f}" height="{h}" rx="{h/2:.0f}" fill="{c}"/>' for k in range(n))
def mag(x,y,w,h,s=1):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{8*s:.0f}" fill="#fff"/></g>'
    o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h*.16:.0f}" rx="{8*s:.0f}" fill="{R}"/><rect x="{x}" y="{y+h*.1:.0f}" width="{w}" height="{h*.06:.0f}" fill="{R}"/>'
    o+=f'<rect x="{x+w*.12:.0f}" y="{y+h*.05:.0f}" width="{w*.5:.0f}" height="{h*.06:.0f}" rx="{4*s:.0f}" fill="#fff"/>'
    o+=f'<circle cx="{x+w/2:.0f}" cy="{y+h*.47:.0f}" r="{w*.26:.0f}" fill="{Y}" opacity=".35"/>'+star(x+w/2,y+h*.47,w*.2,Y)
    o+=bars(x+w*.12,y+h*.74,w*.76,3,h*.035,"#9aa7b5",h*.07)
    return o
# header: magazine cover with star, cheering group, quote bubble
o=mag(660,180,280,390)
def cheer(x,y,sc,c):
    return f'<path d="M{x-28*sc:.0f} {y+48*sc:.0f} L{x-58*sc:.0f} {y-14*sc:.0f} M{x+28*sc:.0f} {y+48*sc:.0f} L{x+58*sc:.0f} {y-14*sc:.0f}" {st(16*sc,c)}/>'+person(x,y,sc,c)
o+=cheer(580,660,1.25,SKIN[0])+cheer(800,680,1.25,SKIN[2])+cheer(1020,660,1.25,SKIN[1])
o+=speech(1110,300,1.4)+bars(1070,275,80,2,10,"#9aa7b5",22)+star(520,300,30,Y)+star(470,400,18,OR)+star(1150,440,22,OR)
header('news-headlines-illustration',safe(o,1.0,800,480))
# panel: the template, no words: cover, brainstorm head, quotes, headlines, images, sidebars
o=f'<rect x="60" y="50" width="1080" height="700" rx="18" fill="#fff" stroke="#c7d3df" stroke-width="6"/>'
o+=mag(110,90,240,320)
o+=f'<path d="M520 120 C440 120 410 200 430 260 C440 300 420 330 440 360 L470 360 L470 400 L560 400 Q640 400 640 300 Q680 120 520 120Z" fill="{LG}"/>'+bolt2(520,250,.8,Y,OR)
o+=speech(870,230,3.2,"#fff",B)+bars(780,165,170,3,14,"#9aa7b5",30)
o+=f'<g filter="url(#sh)"><rect x="110" y="470" width="420" height="240" rx="8" fill="#fff"/></g><path d="M320 470 V710" {st(4,"#c7d3df")}/>'+f'<rect x="135" y="495" width="160" height="22" rx="11" fill="{R}"/>'+bars(135,540,160,6,12,"#c7d3df",26)+bars(345,500,160,8,12,"#c7d3df",26)
for k in range(3): o+=f'<g filter="url(#sh)"><rect x="{600+k*170}" y="420" width="150" height="100" rx="8" fill="#e6eef6"/></g><path d="M{612+k*170} 505 L{650+k*170} 460 L{680+k*170} 490 L{700+k*170} 470 L{740+k*170} 505Z" fill="{(B,G,OR)[k]}"/><circle cx="{720+k*170}" cy="447" r="10" fill="{Y}"/>'
for k in range(2): o+=f'<g filter="url(#sh)"><rect x="{620+k*240}" y="560" width="220" height="150" rx="8" fill="#fff"/></g><rect x="{640+k*240}" y="578" width="12" height="12" rx="6" fill="{P}"/>'+bars(662+k*240,578,170,4,12,"#c7d3df",30)
panel('news-headlines-template',o)
# stages
stage('news-headlines-explain', mag(150,40,100,140,.5)+f'<path d="M270 110 H330" {st(5,"#c7d3df")}/>'+person(330,90,.9))
stage('news-headlines-groups', group(130,90,SKIN[0],1.1)+group(270,90,SKIN[2],1.1))
stage('news-headlines-imagine', person(200,110,1.2,SKIN[1])+''.join(star(200+dx,50+dy,r,c) for dx,dy,r,c in ((-80,10,16,Y),(70,-5,20,OR),(100,50,12,Y))))
stage('news-headlines-present', mag(110,50,110,150,.5)+person(290,90,1.0,SKIN[3])+f'<path d="M260 140 L225 120" {st(8,SKIN[3])}/>')
stage('news-headlines-themes', ''.join(note(90+k*80,70+(k%2)*20,66,66,(Y,PK,LG,Y)[k],(-4,3,-3,5)[k]) for k in range(3))+mag2 if False else ''.join(note(80+k*84,80+(k%2)*16,70,70,(Y,PK,Y)[k],(-4,3,-3)[k]) for k in range(3))+f'<ellipse cx="200" cy="140" rx="160" ry="85" fill="none" stroke="{R}" stroke-width="6" stroke-dasharray="14 10"/>')
print('ok')
