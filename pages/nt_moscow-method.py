import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; QC=("#3b3a72","#2a9d8f","#f39a1e","#e5604f")
def sn(x,y,s=1,c="#fff3a8",r=0): return f'<rect x="{x-24*s:.0f}" y="{y-24*s:.0f}" width="{48*s:.0f}" height="{48*s:.0f}" rx="{4*s:.0f}" fill="{c}" stroke="#00000022" stroke-width="2" transform="rotate({r} {x} {y})"/>'
def quads(x,y,size,notes=(5,3,2,2),s=1,icons=None):
    h=size/2; o=''
    pos=[(x,y),(x+h,y),(x,y+h),(x+h,y+h)]
    for k,(qx,qy) in enumerate(pos):
        o+=f'<rect x="{qx}" y="{qy}" width="{h}" height="{h}" fill="{QC[k]}"/>'
        if icons: o+=icons[k](qx+h/2,qy+h/2)
        else:
            for j in range(notes[k]): o+=sn(qx+h*(.25+.25*(j%3)),qy+h*(.3+.35*(j//3)),s,r=(-5,4,-2,6,-3)[j])
    return f'<g filter="url(#sh)">{o}</g>'
# header: the four quadrants, most notes in Must, a new note being sorted in
o=quads(560,280,440,(5,3,2,2),.8)+sn(1120,330,1.4,r=-8)+f'<path d="M1080 360 Q1050 430 990 450" fill="none" stroke="#9aa7b5" stroke-width="6" stroke-dasharray="12 10"/><path d="M1000 430 L984 452 L1012 458" {st(6,"#9aa7b5")}/>'
header('moscow-method-illustration',safe(o,1.0,820,500))
# panel: what each quadrant means
icons=[lambda x,y: f'<path d="M{x} {y-70} L{x+20} {y-22} L{x+72} {y-22} L{x+30} {y+10} L{x+46} {y+62} L{x} {y+30} L{x-46} {y+62} L{x-30} {y+10} L{x-72} {y-22} L{x-20} {y-22}Z" fill="#ffd36b"/>',
       lambda x,y: thumb(x,y+10,True,2.4,"#fff"),
       lambda x,y: f'<circle cx="{x}" cy="{y}" r="70" fill="#fff"/>'+ptimer(x,y+4,50,.35,QC[2]),
       lambda x,y: f'<circle cx="{x}" cy="{y}" r="64" fill="#fff"/>'+cross(x,y,2.6,QC[3],12)]
panel('moscow-method-categories',quads(320,120,560,icons=icons))
# stages
stage('moscow-method-stakeholders', group(200,150,B,1.2))
stage('moscow-method-requirements', ''.join(sn(90+(k%5)*55,90+(k//5)*60,.9,r=(-4,3,-2,5,-3)[k%5]) for k in range(10)))
stage('moscow-method-explain', quads(140,40,180,(0,0,0,0)))
stage('moscow-method-sort', quads(170,40,180,(3,2,1,1),.55)+sn(80,90,.9,r=-6)+arrow(105,100,160,110,D,5))
stage('moscow-method-validate', quads(100,40,180,(3,2,1,1),.55)+group(330,160,B,.7)+ok(320,70,24))
stage('moscow-method-review', f'<path d="M150 70 A70 70 0 1 1 90 160" {st(10,B)}/><path d="M78 140 L90 172 L118 152" {st(10,B)}/>'+quads(220,70,120,(0,0,0,0)))
print('ok')
