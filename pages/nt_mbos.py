import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; RD="#d6334a"
def target(x,y,r,c=RD):
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r*f:.0f}" fill="{c if k%2==0 else "#fff"}"/>' for k,f in enumerate((1,.78,.56,.34)))
def coin(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{Y}" stroke="#d9a400" stroke-width="{r*.14:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.55:.0f}" fill="none" stroke="#d9a400" stroke-width="{r*.1:.0f}"/>'
# header: one company target cascades into individual targets, each with a person
o=target(600,500,115)
for y,c in ((380,"#ec6624"),(500,"#1f6fd1"),(620,"#2f9e44")):
    o+=f'<path d="M725 500 Q790 {y} 850 {y}" {st(8,"#c7d3df")}/>'
    o+=target(900,y,46)+person(1000,y+30,.8,c)
header('mbos-illustration',safe(o,1.15,770,500))
# panel: four objective examples, each rising
def up(x,y): return f'<path d="M{x} {y+40} V{y-30}" {st(10,G)}/><path d="M{x-22} {y-10} L{x} {y-36} L{x+22} {y-10}" {st(10,G)}/>'
o=''
cards=[
 (lambda x,y: chart(x,y,1.6,B)),
 (lambda x,y: thumb(x,y,True,2.6,"#1f6fd1")),
 (lambda x,y: f'<circle cx="{x}" cy="{y}" r="62" fill="{Y}"/><circle cx="{x-22}" cy="{y-14}" r="8" fill="{D}"/><circle cx="{x+22}" cy="{y-14}" r="8" fill="{D}"/><path d="M{x-30} {y+16} Q{x} {y+44} {x+30} {y+16}" {st(8,D)}/>'),
 (lambda x,y: building(x-40,y,1.6,B)+person(x+60,y+40,1.0,"#ec6624")),
]
for i,f in enumerate(cards):
    x=60+(i%2)*560; y=90+(i//2)*330
    o+=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="520" height="290" rx="22" fill="#fff"/></g>'
    o+=f(x+200,y+150)+up(x+400,y+150)
panel('mbos-examples',o)
# stages
stage('mbos-company', target(150,130,70)+speech(300,100,1.0,"#fff",B)+group(300,200,B,.6))
fitstage('mbos-individual', person(150,190,1.2,"#1f6fd1")+target(260,110,50)+lock(330,170,.8,D))
fitstage('mbos-autonomy', person(90,190,1.0,"#2f9e44")+f'<path d="M130 140 Q200 40 300 120 M130 160 Q220 230 300 140" fill="none" stroke="#c7d3df" stroke-width="8" stroke-dasharray="14 10"/>'+target(320,130,44))
stage('mbos-reward', target(150,130,66)+ok(200,80,22)+coin(290,120,40)+coin(320,170,34))
print('ok')
