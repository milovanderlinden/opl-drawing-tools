import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
RED="#f06b72"
ICON=[lambda x,y,s: ok(x,y,int(22*s)), lambda x,y,s: person(x,y-24*s,.6*s,SKIN[2]), lambda x,y,s: thumb(x,y,True,.7*s), lambda x,y,s: shield(x,y,.6*s,G)]
def roam(x,y,w,h,s=1,notes=True,un=3,qc='#e9eef3'):
    lw=w*.28; qw=(w-lw)/2; qh=h/2
    o=f'<rect x="{x}" y="{y}" width="{lw:.0f}" height="{h}" rx="{10*s:.0f}" fill="{RED}" opacity=".85"/>'
    for i in range(2):
        for j in range(2):
            qx=x+lw+8*s+j*qw; qy=y+i*qh
            o+=f'<rect x="{qx:.0f}" y="{qy+(4*s if i else 0):.0f}" width="{qw-8*s:.0f}" height="{qh-4*s:.0f}" rx="{10*s:.0f}" fill="{qc}"/>'
            o+=ICON[i*2+j](qx+30*s,qy+34*s,s)
    if notes:
        o+=''.join(note(round(x+lw/2-30*s),round(y+60*s+k*90*s),round(60*s),round(56*s),Y,[-3,3,-2][k%3]) for k in range(un))
        spots=[(0,0,1),(0,1,2),(1,0,1),(1,1,1)]
        for i,j,n in spots:
            qx=x+lw+8*s+j*qw; qy=y+i*qh
            o+=''.join(note(round(qx+qw*.35+k*70*s),round(qy+qh*.35),round(56*s),round(52*s),Y,[2,-3][k%2]) for k in range(n))
    return o
o=roam(450,220,700,500,1.3,True,3,'#fff')
o+=f'<path d="M640 330 Q760 250 860 300" {st(6,B)} stroke-dasharray="12 8"/><path d="M846 284 L862 300 L842 312" {st(6,B)}/>'
header('roam-boards-illustration',safe(o,1.08,800,470))
panel('roam-boards-board',roam(100,80,1000,640,1.8,True,3))
stage('roam-boards-brainwrite',''.join(person(80+k*120,120,.8,SKIN[k])+note(60+k*120,180,46,42,Y,[-4,3,-2][k]) for k in range(3))+ptimer(360,50,26,.4))
stage('roam-boards-readout',note(60,40,70,64,Y,-3)+note(90,70,70,64,Y,3)+note(250,50,70,64,Y,-2)+note(270,90,70,64,Y,4)+note(140,160,70,64,Y,0)+f'<ellipse cx="115" cy="90" rx="90" ry="70" fill="none" stroke="{B}" stroke-width="4" stroke-dasharray="10 8"/><ellipse cx="292" cy="100" rx="82" ry="70" fill="none" stroke="{B}" stroke-width="4" stroke-dasharray="10 8"/>')
stage('roam-boards-sort',roam(40,20,320,220,.55,False,3,'#fff')+note(55,60,50,46,Y,-3)+f'<path d="M110 80 Q180 40 220 70" {st(5,B)}/><path d="M206 58 L222 70 L206 82" {st(5,B)}/>')
def plan():
    o=''.join(f'<rect x="{60+(k%2)*20}" y="{30+k*40}" width="{[220,180,240,160,200][k]}" height="26" rx="6" fill="{c}"/>' for k,c in enumerate((BL,LG,BL,"#c7d3df",LG)))
    return o+f'<path d="M330 200 Q360 120 320 60" {st(6,G)}/><path d="M314 82 L320 58 L342 70" {st(6,G)}/>'
stage('roam-boards-plan',plan())
print('ok')
