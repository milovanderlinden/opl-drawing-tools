import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
o=pbox(640,330,280,400,130)+marker(1080,600,1.4)+person(500,560,1.3,SKIN[0])+person(1150,420,1.0,SKIN[2]).replace('','')
header('design-the-box-illustration',o)
# front, side and back: three faces
o=''
o+=pbox(70,200,300,440,120,star=True,feat=False)
# side panel: feature list
o+=f'<g filter="url(#sh)"><rect x="560" y="200" width="220" height="440" fill="#e8945c"/></g>'+''.join(f'<circle cx="600" cy="{270+k*90}" r="16" fill="#fff"/><rect x="630" y="{262+k*90}" width="{[120,90,110,100][k]}" height="16" rx="8" fill="#fff"/>' for k in range(4))
# back panel: benefits with ticks
o+=f'<g filter="url(#sh)"><rect x="860" y="200" width="290" height="440" fill="{OR}"/></g>'+''.join(ok(910,280+k*100,24)+f'<rect x="950" y="{272+k*100}" width="{[160,130,150,120][k]}" height="16" rx="8" fill="#fff"/>' for k in range(4))
panel('design-the-box-faces',o)
# combine: box -> impact map, lean canvas, event storming
o=pbox(70,250,240,340,100)
for k in range(3):
    y=80+k*240
    o+=arrow(450,420,640,y+90,"#9aa7b5",10)+icard(660,y,460,190,None,'')
# impact map: goal circle with branches
o+=f'<circle cx="740" cy="170" r="34" fill="{R}"/>'+''.join(f'<path d="M774 170 L870 {120+j*50}" {st(6,"#9aa7b5")}/><rect x="870" y="{105+j*50}" width="70" height="30" rx="6" fill="{[BL,Y,LG][j]}"/><path d="M940 {120+j*50} L990 {120+j*50}" {st(5,"#9aa7b5")}/><rect x="990" y="{108+j*50}" width="90" height="24" rx="6" fill="#dfe5ec"/>' for j in range(3))
# lean canvas grid
o+=f'<g transform="translate(700 335)"><rect width="380" height="150" rx="6" fill="#fff" stroke="{B}" stroke-width="5"/>'+''.join(f'<path d="M{76*j} 0 V{110 if j in (2,3) else 150}" stroke="{B}" stroke-width="4"/>' for j in (1,2,3,4))+f'<path d="M76 75 H152 M228 75 H304 M0 110 H380" stroke="{B}" stroke-width="4"/></g>'
# event storming: orange notes on a timeline
o+=f'<path d="M690 650 H1090" {st(6,"#9aa7b5")}/>'+''.join(f'<rect x="{700+j*80}" y="{595 if j%2 else 610}" width="62" height="62" rx="4" fill="{OR if j!=3 else BL}"/>' for j in range(5))
panel('design-the-box-combine',o)
stage('design-the-box-imagine',person(130,110,1.1,SKIN[1])+f'<circle cx="190" cy="60" r="26" fill="{Y}"/>'+f'<rect x="230" y="70" width="110" height="140" rx="4" fill="none" stroke="#9aa7b5" stroke-width="6" stroke-dasharray="12 10"/>')
stage('design-the-box-design',pbox(130,90,120,150,55)+marker(330,190,.8))
stage('design-the-box-pitch',person(90,110,1.1,SKIN[0])+pbox(150,90,70,100,35,star=False,feat=False)+''.join(person(270+k*55,150+(k%2)*10,.7,SKIN[k+1]) for k in range(2)))
stage('design-the-box-harvest',''.join(f'<g filter="url(#sh)"><rect x="{60+(k%2)*85}" y="{50+(k//2)*85}" width="72" height="72" rx="4" fill="{[Y,PK,BL,LG][k]}"/></g>' for k in range(4))+arrow(245,130,290,130,R,9)+f'<circle cx="335" cy="130" r="36" fill="{R}"/><circle cx="335" cy="130" r="14" fill="#fff"/>')
print('ok')