import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def fire(x,y,s=1):
    """A campfire: two crossed logs and, on them, the fire-alert icon."""
    o=f'<path d="M{x-60*s:.0f} {y+20*s:.0f} L{x+60*s:.0f} {y-4*s:.0f} M{x-60*s:.0f} {y-4*s:.0f} L{x+60*s:.0f} {y+20*s:.0f}" {st(16*s,"#8a5a3b")}/>'
    return o+fire_alert(x,y-110*s,y)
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

# The two templates of the page, with their words (allowed_text), in vector (2026-12-28).
# Build: six boxes, each with its question: idea / message, objectives, target, data, obstacles and stories.
MONO_='font-family="DejaVu Sans Mono"'
BOX6=[("IDEA / MESSAGE",["What message should stick with people?"]),
      ("OBJECTIVES",["What is the expected outcome?","What do you want the audience to do?","Any call to action, change, learning?"]),
      ("TARGET",["Who is the audience?","Are you communicating in person, virtual, etc?"]),
      ("DATA",["What is the data that supports","your message?"]),
      ("OBSTACLES",["What are the challenges / obstacles","along the way?"]),
      ("STORIES",["Do you have a professional or personal story","or experience to share that illustrates your","message?"])]
o=card(20,20,1560,698,"#c7d3df",rx=10)
for k,(h,q) in enumerate(BOX6):
    x=32+(k%3)*516; y=32+(k//3)*343
    o+=f'<rect x="{x}" y="{y}" width="504" height="331" rx="6" fill="{"#e3e9f0" if k%3==1 else "#eef1f5"}"/>'+allowed_text(x+252,y+62,h,28,B,True)
    o+=''.join(allowed_text(x+252,y+96+i*22,l,14.5,"#5b7290",False,"middle",MONO_) for i,l in enumerate(q))
panel('storytelling-framework-build-template',o,1600,738,white=False)
# Telling: six columns, opening to closing, in three rows: sections, reactions (dots on a dotted line) and images.
HEADS=["Opening","Key Message","Change or Impact","Story","Data","Closing"]
XS_=[8,135,267,400,532,665,793]; ROWS_=[(8,262,"Sections"),(268,395,"Reactions"),(401,524,"Images")]
o=f'<rect width="800" height="529" rx="6" fill="#c7d3df"/>'
for y0,y1,l in ROWS_:
    for c in range(6):
        o+=f'<rect x="{XS_[c]+1}" y="{y0}" width="{XS_[c+1]-XS_[c]-2}" height="{y1-y0}" fill="{"#e3e9f0" if c==0 else "#eef1f5"}"/>'
    m=(y0+y1)/2
    o+=f'<g transform="rotate(-90 18 {m})">'+allowed_text(18,m+3,l,9,"#8aa0b8",False,"middle",MONO_)+'</g>'
    o+=f'<g transform="rotate(90 783 {m})">'+allowed_text(783,m+3,l,9,"#8aa0b8",False,"middle",MONO_)+'</g>'
o+=''.join(allowed_text((XS_[c]+XS_[c+1])/2,27,h,10,B,True,"middle",MONO_) for c,h in enumerate(HEADS))
cxs=[64,197,335,461,594,727]
o+=f'<path d="M{cxs[0]} 337 H{cxs[-1]}" stroke="#8aa0b8" stroke-width="1.5" stroke-dasharray="2 3"/>'+''.join(f'<circle cx="{x}" cy="337" r="13" fill="#8aa0b8"/>' for x in cxs)
panel('storytelling-framework-telling-template',f'<g transform="scale(2)">{o}</g>',1600,1058,white=False)
