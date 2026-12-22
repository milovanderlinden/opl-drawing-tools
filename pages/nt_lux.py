import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; UC="#e3a21a"; DC="#d6177a"; VC="#1f6fd1"
def brick(x,y,w,h,c,studs=None):
    n=studs or max(1,int(w//34))
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/></g>'
    g=w/n
    for i in range(n): o+=f'<rect x="{x+i*g+g*.2:.0f}" y="{y-9}" width="{g*.6:.0f}" height="10" rx="3" fill="{c}"/>'
    return o
def plate(x,y,w,c="#8bc34a"): return f'<rect x="{x}" y="{y}" width="{w}" height="18" rx="4" fill="{c}"/>'
def proto(x,y,s=1):
    o=plate(x-150*s,y,300*s,"#7cb342")
    o+=brick(x-120*s,y-50*s,100*s,50*s,"#e53935")+brick(x-10*s,y-50*s,70*s,50*s,"#fdd835")+brick(x-90*s,y-100*s,140*s,50*s,"#1e88e5")+brick(x+70*s,y-50*s,60*s,50*s,"#43a047")
    return o
# header: user (yellow), designer (pink), developer (blue) around a table with a brick prototype
o=f'<rect x="470" y="600" width="660" height="30" rx="10" fill="#b07b45"/>'
o+=proto(800,600,1.1)
o+=person(560,470,1.5,UC)+person(1040,470,1.5,VC)+person(800,330,1.2,DC)
o+=speech(650,300,.9,"#fff",UC)+qmark(650,292,.45,UC)
header('lean-ux-workshop-illustration',safe(o,1.22,800,470))
# stages
stage('lean-ux-workshop-trios', person(110,110,.9,UC)+person(200,110,.9,DC)+person(290,110,.9,VC))
stage('lean-ux-workshop-interview', person(120,110,1.0,DC)+speech(200,70,.7,"#fff",DC)+qmark(200,64,.35,DC)+person(290,110,1.0,UC)+ptimer(200,190,26,.05,"#ec6624"))
stage('lean-ux-workshop-prototype', proto(200,200,.75)+person(80,100,.7,DC)+person(330,100,.7,VC))
stage('lean-ux-workshop-test', proto(150,200,.55)+person(310,110,1.0,UC)+speech(240,60,.55,"#fff",G)+check(240,56,.9,G,6))
stage('lean-ux-workshop-refine', proto(170,200,.6)+f'<path d="M320 130 A50 50 0 1 1 295 87" fill="none" stroke="{G}" stroke-width="12"/><path d="M282 66 L310 90 L276 106z" fill="{G}"/>')
stage('lean-ux-workshop-share', f'<rect x="120" y="30" width="180" height="120" rx="10" fill="#fff" stroke="{D}" stroke-width="6"/>'+proto(210,130,.4)+group(210,200,B,.6))
# tips panel: open question, ladder of whys, rating slider
o=''
o+=f'<g filter="url(#sh)"><rect x="70" y="160" width="320" height="480" rx="20" fill="#fff"/></g>'+speech(230,330,1.8,"#fff",UC)+qmark(230,316,.9,UC)+f'<path d="M150 520 H310" {st(14,"#c7d3df")}/><path d="M150 570 H260" {st(14,"#c7d3df")}/>'
o+=f'<g filter="url(#sh)"><rect x="440" y="160" width="320" height="480" rx="20" fill="#fff"/></g>'
o+=f'<path d="M540 600 V200 M660 600 V200" {st(12,D)}/>'+''.join(f'<path d="M540 {y} H660" {st(10,D)}/>' for y in (560,480,400,320,240))+qmark(600,300,.55,DC)+qmark(600,460,.55,DC)
o+=f'<g filter="url(#sh)"><rect x="810" y="160" width="320" height="480" rx="20" fill="#fff"/></g>'
o+=f'<path d="M860 420 H1080" {st(16,"#c7d3df")}/><path d="M860 420 H1010" {st(16,VC)}/><circle cx="1010" cy="420" r="26" fill="#fff" stroke="{VC}" stroke-width="10"/>'
o+=''.join(f'<circle cx="{860+i*22}" cy="480" r="5" fill="{D}"/>' for i in range(11))
o+=''.join(star_(970,300) for _ in [0]) if 'star_' in globals() else ''
panel('lean-ux-workshop-tips',o)
print('ok')
