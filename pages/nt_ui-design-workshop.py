import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def screen_note(x,y,w,s,k=0,c=Y,rot=0):
    h=w*1.6
    o=f'<g transform="rotate({rot} {x+w/2:.0f} {y+h/2:.0f})"><rect x="{x}" y="{y}" width="{w:.0f}" height="{h:.0f}" fill="{c}" filter="url(#sh)"/>'
    p=w*.12; L=f'stroke="{B}" stroke-width="{max(2,3*s):.1f}" fill="none"'
    o+=f'<rect x="{x+p:.0f}" y="{y+p:.0f}" width="{w-2*p:.0f}" height="{h*.08:.0f}" {L}/>'
    if k%3==0:
        o+=f'<rect x="{x+p:.0f}" y="{y+h*.18:.0f}" width="{w-2*p:.0f}" height="{h*.3:.0f}" {L}/><path d="M{x+p:.0f} {y+h*.18:.0f} L{x+w-p:.0f} {y+h*.48:.0f} M{x+w-p:.0f} {y+h*.18:.0f} L{x+p:.0f} {y+h*.48:.0f}" {L}/>'
        o+=''.join(f'<path d="M{x+p:.0f} {y+h*(.56+j*.07):.0f} H{x+w*(.8-j*.15):.0f}" {L}/>' for j in range(3))
    elif k%3==1:
        o+=''.join(f'<circle cx="{x+p+w*.08:.0f}" cy="{y+h*(.24+j*.16):.0f}" r="{w*.07:.0f}" {L}/><path d="M{x+p+w*.22:.0f} {y+h*(.24+j*.16):.0f} H{x+w-p:.0f}" {L}/>' for j in range(4))
    else:
        o+=''.join(f'<rect x="{x+p+(j%2)*(w-2*p)/2:.0f}" y="{y+h*(.2+(j//2)*.24):.0f}" width="{(w-2*p)/2-4*s:.0f}" height="{h*.2:.0f}" {L}/>' for j in range(4))
    o+=f'<rect x="{x+w*.3:.0f}" y="{y+h*.84:.0f}" width="{w*.4:.0f}" height="{h*.08:.0f}" rx="{h*.04:.0f}" {L}/></g>'
    return o
def dot(x,y,r,c=B): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
o=''
for k,(x,y,r) in enumerate(((460,300,-4),(640,280,3),(820,300,-2),(1000,290,4))):
    o+=screen_note(x,y,140,1.0,k,[Y,Y,Y,Y][k],r)
    if k<3: o+=arrow(x+150,y+110,x+178,y+110,B,6)
o+=dot(700,560,14,R)+dot(730,575,14,R)+dot(520,570,14,G)+dot(1060,565,14,R)+dot(1090,560,14,G)+dot(880,580,14,R)
header('ui-design-workshop-illustration',safe(o,1.0,800,450))
pz=''
for k in range(3):
    x=180+k*300
    pz+=screen_note(x,140,200,1.4,k,Y,(-3,2,-2)[k])
    if k<2: pz+=arrow(x+215,300,x+275,300,B,8)
pz+=note(190,640,90,70,LG,-3,0)+note(300,650,90,70,PK,3,0)+''.join(dot(560+k*36,680,15,R) for k in range(4))+dot(860,680,15,R)+dot(896,680,15,R)
panel('ui-design-workshop-flow',pz)
def stg(n,b): stage('ui-design-workshop-'+n,b)
stg('brief',person(120,120,1.0,P)+speech(210,60,.9,"#fff",B)+screen_note(260,60,70,.5,0,Y,3))
stg('sketch',ptimer(110,130,55,.25)+screen_note(200,40,70,.5,1,Y,-4)+screen_note(290,50,70,.5,2,Y,4))
stg('playback',''.join(screen_note(60+k*70,40,56,.4,k,Y,(-3,2,-2)[k]) for k in range(3))+person(320,150,.9,SKIN[1]))
stg('feedback',screen_note(80,40,80,.55,0,Y,-3)+note(200,60,70,60,LG,3,0)+note(280,130,70,60,PK,-3,0))
stg('again',screen_note(90,40,70,.5,2,Y,-3)+screen_note(190,40,70,.5,0,Y,3)+f'<path d="M300 70 A40 40 0 1 1 290 160" {st(7,G)}/><path d="M276 150 L292 164 L276 178" {st(7,G)}/>')
stg('vote',''.join(screen_note(60+k*100,40,70,.5,k,Y,(-3,2,-2)[k]) for k in range(3))+dot(95,215,11,R)+dot(195,215,11,R)+dot(220,215,11,R)+dot(245,215,11,R)+dot(305,215,11,R))
print('ok')
