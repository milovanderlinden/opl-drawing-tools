import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def fire(x,y,s=1):
    o=f'<path d="M{x-60*s:.0f} {y+20*s:.0f} L{x+60*s:.0f} {y-4*s:.0f} M{x-60*s:.0f} {y-4*s:.0f} L{x+60*s:.0f} {y+20*s:.0f}" {st(16*s,"#8a5a3b")}/>'
    o+=f'<path d="M{x} {y-110*s:.0f} C{x+50*s:.0f} {y-60*s:.0f} {x+50*s:.0f} {y} {x} {y} C{x-50*s:.0f} {y} {x-50*s:.0f} {y-60*s:.0f} {x-10*s:.0f} {y-80*s:.0f} C{x-10*s:.0f} {y-60*s:.0f} {x} {y-60*s:.0f} {x} {y-110*s:.0f}Z" fill="{R}"/>'
    o+=f'<path d="M{x} {y-60*s:.0f} C{x+26*s:.0f} {y-34*s:.0f} {x+24*s:.0f} {y} {x} {y} C{x-24*s:.0f} {y} {x-24*s:.0f} {y-30*s:.0f} {x} {y-60*s:.0f}Z" fill="{Y}"/>'
    return o
def face(x,y,r,kind,c=Y):
    o=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#e0a800" stroke-width="{r*.06:.0f}"/>'
    e=r*.32; o+=f'<circle cx="{x-e:.0f}" cy="{y-r*.2:.0f}" r="{r*.1:.0f}" fill="{B}"/><circle cx="{x+e:.0f}" cy="{y-r*.2:.0f}" r="{r*.1:.0f}" fill="{B}"/>'
    if kind=='happy': o+=f'<path d="M{x-r*.45:.0f} {y+r*.2:.0f} Q{x} {y+r*.7:.0f} {x+r*.45:.0f} {y+r*.2:.0f}" {st(r*.1,B)}/>'
    if kind=='sad': o+=f'<path d="M{x-r*.4:.0f} {y+r*.5:.0f} Q{x} {y+r*.1:.0f} {x+r*.4:.0f} {y+r*.5:.0f}" {st(r*.1,B)}/>'
    if kind=='wow': o+=f'<ellipse cx="{x}" cy="{y+r*.38:.0f}" rx="{r*.16:.0f}" ry="{r*.22:.0f}" fill="{B}"/>'
    if kind=='flat': o+=f'<path d="M{x-r*.35:.0f} {y+r*.38:.0f} H{x+r*.35:.0f}" {st(r*.1,B)}/>'
    if kind=='curious': o+=f'<path d="M{x-r*.35:.0f} {y+r*.4:.0f} Q{x} {y+r*.25:.0f} {x+r*.35:.0f} {y+r*.45:.0f}" {st(r*.1,B)}/>'+qmark(x+r*1.1,y-r*.6,r/90,R)
    return o
# header: people around a campfire, one telling with a speech bubble containing an emotion line
o=fire(800,620,1.6)
o+=person(560,560,1.5,SKIN[0])+person(1040,560,1.5,SKIN[3])+person(660,470,1.2,SKIN[1])+person(940,470,1.2,SKIN[2])
o+=speech(800,300,2.2,"#fff",B)+f'<polyline points="730,300 760,270 790,310 830,250 870,290" {st(8,R)}/>'
header('storytelling-framework-illustration',safe(o,1.0,800,480))
# stages
s1=''.join(f'<rect x="{80+(k%3)*84}" y="{40+(k//3)*90}" width="76" height="82" rx="6" fill="#fff" stroke="#c7d3df" stroke-width="4"/>' for k in range(6))+''.join(note(92+(k%3)*84,52+(k//3)*90,40,32,Y,[-3,2,4,-2,3,-4][k],0) for k in range(6))
s2=''.join(f'<rect x="{60+k*48}" y="50" width="42" height="160" rx="6" fill="#fff" stroke="#c7d3df" stroke-width="4"/>'+note(64+k*48,58,34,28,OR if k in (0,5) else Y,0,0) for k in range(6))
s3=''.join(face(80+k*60,[130,90,150,80,120,70][k],24,kk) for k,kk in enumerate(('curious','wow','sad','happy','flat','happy')))
s3=f'<polyline points="80,130 140,90 200,150 260,80 320,120" fill="none" stroke="#c7d3df" stroke-width="5"/>'+''.join(face(80+k*60,[130,90,150,80,120][k],26,kk) for k,kk in enumerate(('curious','wow','sad','happy','flat')))
def picture(x,y,w,h,c):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff" stroke="{B}" stroke-width="4"/><path d="M{x+6} {y+h-6} L{x+w*.4:.0f} {y+h*.45:.0f} L{x+w*.6:.0f} {y+h*.7:.0f} L{x+w*.75:.0f} {y+h*.55:.0f} L{x+w-6} {y+h-6}Z" fill="{c}"/><circle cx="{x+w*.75:.0f}" cy="{y+h*.28:.0f}" r="{h*.1:.0f}" fill="{Y}"/>'
s4=picture(70,50,120,90,LG)+picture(210,50,120,90,BL)+picture(140,140,120,90,PK)
s5=laptop(70,60,B)+f'<rect x="230" y="50" width="100" height="70" rx="8" fill="{R}"/><path d="M270 70 L300 85 L270 100Z" fill="#fff"/>'+f'<rect x="250" y="140" width="22" height="40" rx="11" fill="{B}"/><path d="M240 165 Q261 200 282 165 M261 185 V205" {st(5,B)}/>'+doc(120,150,.6)
for n,b in (('build',s1),('design',s2),('emotions',s3),('tangible',s4),('format',s5)): stage('storytelling-framework-'+n,b)
# panel: emotional journey across six sections
o=''
ys=[270,180,370,290,140,210]
kinds=['curious','wow','sad','flat','happy','happy']
for k in range(6):
    x=130+k*188
    o+=f'<rect x="{x-80}" y="100" width="160" height="600" rx="12" fill="#fff" filter="url(#sh)"/>'+note(x-50,120,100,70,OR if k in (0,5) else Y,0,2)
o+=f'<polyline points="{" ".join(f"{130+k*188},{ys[k]+150}" for k in range(6))}" fill="none" stroke="{R}" stroke-width="7" stroke-linejoin="round"/>'
for k in range(6): o+=face(130+k*188,ys[k]+150,40,kinds[k])
for k in range(6): o+=picture(130+k*188-55,590,110,80,[LG,BL,PK,Y,LG,BL][k])
panel('storytelling-framework-journey',o)
print('ok')
