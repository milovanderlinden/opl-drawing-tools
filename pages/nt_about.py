import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def heart(x,y,s=1,c=R): return f'<path d="M{x} {y+30*s:.0f} C{x-60*s:.0f} {y-10*s:.0f} {x-40*s:.0f} {y-60*s:.0f} {x} {y-30*s:.0f} C{x+40*s:.0f} {y-60*s:.0f} {x+60*s:.0f} {y-10*s:.0f} {x} {y+30*s:.0f}Z" fill="{c}"/>'
def book(x,y,s=1):
    return (f'<path d="M{x} {y-60*s:.0f} Q{x-90*s:.0f} {y-90*s:.0f} {x-180*s:.0f} {y-60*s:.0f} V{y+80*s:.0f} Q{x-90*s:.0f} {y+50*s:.0f} {x} {y+80*s:.0f}Z" fill="#fff" stroke="{B}" stroke-width="{7*s:.0f}" stroke-linejoin="round"/>'
            f'<path d="M{x} {y-60*s:.0f} Q{x+90*s:.0f} {y-90*s:.0f} {x+180*s:.0f} {y-60*s:.0f} V{y+80*s:.0f} Q{x+90*s:.0f} {y+50*s:.0f} {x} {y+80*s:.0f}Z" fill="#fff" stroke="{B}" stroke-width="{7*s:.0f}" stroke-linejoin="round"/>'
            +''.join(f'<rect x="{x-150*s:.0f}" y="{y+(-40+k*30)*s:.0f}" width="{120*s:.0f}" height="{12*s:.0f}" rx="{6*s:.0f}" fill="#d5dde6"/><rect x="{x+30*s:.0f}" y="{y+(-40+k*30)*s:.0f}" width="{120*s:.0f}" height="{12*s:.0f}" rx="{6*s:.0f}" fill="#d5dde6"/>' for k in range(4)))
# history: an open book with practice cards flying up to a community of people
H=book(800,600,1.6)
for k,(x,y,c,r) in enumerate(((620,330,Y,-12),(800,280,BL,4),(980,330,PK,12),(710,200,LG,-6),(900,190,OR,8))):
    H+=f'<rect x="{x-50}" y="{y-36}" width="100" height="72" rx="8" fill="{c}" stroke="{B}" stroke-width="4" transform="rotate({r} {x} {y})"/>'
H+=person(420,560,1.0,SKIN[0])+person(1180,560,1.0,SKIN[1])+person(330,640,0.8,SKIN[2])+person(1270,640,0.8,SKIN[3])
panel('about-history',safe(H,1.0,800,430),1600,1000,white=False)
# values
stage('about-friendly',person(140,120,1.0,SKIN[0])+person(260,120,1.0,SKIN[2])+heart(200,70,0.7))
stage('about-trustworthy',f'<path d="M200 40 L290 75 V135 Q290 200 200 230 Q110 200 110 135 V75Z" fill="{G}"/>'+check(200,135,2.6,"#fff",16))
stage('about-inspiring',f'<path d="M60 230 L170 110 L230 170 L270 130 L350 230Z" fill="#c9d8e8" stroke="{B}" stroke-width="6" stroke-linejoin="round"/>'+flag(175,70,0.8,R)+f'<circle cx="320" cy="60" r="26" fill="{Y}"/>')
print('ok')
