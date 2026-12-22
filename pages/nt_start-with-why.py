import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def heart(x,y,s=1,c=R): return f'<path d="M{x} {y+30*s:.0f} C{x-60*s:.0f} {y-10*s:.0f} {x-40*s:.0f} {y-50*s:.0f} {x} {y-24*s:.0f} C{x+40*s:.0f} {y-50*s:.0f} {x+60*s:.0f} {y-10*s:.0f} {x} {y+30*s:.0f}Z" fill="{c}"/>'
def circles(cx,cy,R0,icons=True):
    o=f'<circle cx="{cx}" cy="{cy}" r="{R0}" fill="#fff" stroke="{B}" stroke-width="{R0*.035:.0f}" filter="url(#sh)"/>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="{R0*.66:.0f}" fill="#fdf3e3" stroke="{B}" stroke-width="{R0*.035:.0f}"/>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="{R0*.33:.0f}" fill="{R}"/>'
    if icons:
        k=R0/300
        o+=heart(cx,cy,1.4*k,"#fff")
        o+=gear(cx,cy+R0*.5,int(40*k),G)+gear(cx-R0*.43,cy-R0*.25,int(36*k),G)+gear(cx+R0*.43,cy-R0*.25,int(36*k),G)
        for a,(dx,dy) in enumerate(((0,.84),(-.74,.4),(.74,.4),(-.6,-.58),(.6,-.58),(0,-.84))):
            o+=pbox(cx+R0*dx-34*k,cy+R0*dy-26*k,62*k,50*k,12*k,star=False,feat=False)
    return o
o=circles(800,500,300)
header('start-with-why-illustration',safe(o,1.0,800,500))
# stages
stage('start-with-why-why',f'<circle cx="200" cy="130" r="95" fill="{R}"/>'+heart(200,130,1.6,"#fff"))
stage('start-with-why-how',f'<circle cx="200" cy="130" r="95" fill="#fdf3e3" stroke="{B}" stroke-width="6"/>'+gear(170,110,40,G)+gear(240,160,30,G))
stage('start-with-why-what',f'<circle cx="200" cy="130" r="95" fill="#fff" stroke="{B}" stroke-width="6"/>'+pbox(130,90,70,56,16,star=False,feat=False)+pbox(210,100,64,50,14,front=BL,side="#6fb3d6",top="#cfe8f7",star=False,feat=False))
# drive stages
stage('start-with-why-autonomy',person(150,80,1.3,SKIN[2])+f'<circle cx="280" cy="130" r="60" fill="#fff" stroke="{B}" stroke-width="7"/><path d="M280 84 L296 130 L280 176 L264 130Z" fill="{R}"/><path d="M280 130 L296 130 L280 176 L264 130Z" fill="#c7d3df"/>')
stage('start-with-why-mastery',''.join(f'<rect x="{90+k*60}" y="{200-k*40}" width="60" height="{k*40+20}" fill="{["#c7d3df","#a9bccd","#8aa3ba","#6b8aa7"][k]}"/>' for k in range(4))+person(300,30,.9,SKIN[1])+star_ if False else ''.join(f'<rect x="{90+k*60}" y="{190-k*40}" width="60" height="{k*40+30}" rx="4" fill="{["#c7d3df","#a9bccd","#8aa3ba","#6b8aa7"][k]}"/>' for k in range(4))+person(300,40,.9,SKIN[1]))
stage('start-with-why-purpose',heart(200,140,2.4,R)+''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{Y}"/>' for x,y in ((100,60),(300,60),(80,170),(320,170))))
# panel: drill to feeling
o=''
xs=[150,450,750,1050]
# drill
x=xs[0];y=400
o+=f'<rect x="{x-80}" y="{y-40}" width="110" height="70" rx="16" fill="{OR}"/><rect x="{x-60}" y="{y+20}" width="40" height="90" rx="10" fill="{B}"/><rect x="{x+30}" y="{y-14}" width="26" height="18" fill="#9aa7b5"/><path d="M{x+56} {y-5} H{x+110}" stroke="#6b7c8d" stroke-width="10"/><path d="M{x+60} {y-12} l8 14 m8 -14 l8 14 m8 -14 l8 14 m8 -14 l8 14" stroke="#fff" stroke-width="3"/>'
# hole in wall
x=xs[1]
o+=f'<rect x="{x-90}" y="{y-110}" width="180" height="220" rx="10" fill="#e9e2d6"/><circle cx="{x}" cy="{y}" r="16" fill="#3a3a3a"/>'
# shelf with things
x=xs[2]
o+=f'<rect x="{x-90}" y="{y-110}" width="180" height="220" rx="10" fill="#e9e2d6"/><rect x="{x-80}" y="{y+10}" width="160" height="14" rx="4" fill="#a8835e"/><rect x="{x-60}" y="{y-60}" width="24" height="70" rx="3" fill="{BL}"/><rect x="{x-32}" y="{y-50}" width="24" height="60" rx="3" fill="{G}"/><rect x="{x-4}" y="{y-66}" width="24" height="76" rx="3" fill="{R}"/><circle cx="{x+52}" cy="{y-14}" r="22" fill="{LG}"/><rect x="{x+38}" y="{y-6}" width="28" height="16" rx="3" fill="{OR}"/>'
# feeling
x=xs[3]
o+=person(x,y-50,1.4,SKIN[2])+heart(x+70,y-110,.8,R)
for i in range(3): o+=f'<path d="M{xs[i]+120} {y} H{xs[i+1]-120}" {st(8,B)}/><path d="M{xs[i+1]-138} {y-16} L{xs[i+1]-118} {y} L{xs[i+1]-138} {y+16}" {st(8,B)}/>'
panel('start-with-why-drill',o)
print('ok')
