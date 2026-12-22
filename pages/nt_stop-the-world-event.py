import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def globe(x,y,r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BL}" filter="url(#sh)"/><path d="M{x-r*.55:.0f} {y-r*.5:.0f} q{r*.3:.0f} {-r*.2:.0f} {r*.5:.0f} {r*.1:.0f} t{r*.2:.0f} {r*.4:.0f} q{-r*.3:.0f} {r*.2:.0f} {-r*.6:.0f} {r*.05:.0f}Z" fill="{LG}"/><path d="M{x+r*.15:.0f} {y+r*.1:.0f} q{r*.4:.0f} {-r*.1:.0f} {r*.55:.0f} {r*.2:.0f} q{-r*.1:.0f} {r*.4:.0f} {-r*.4:.0f} {r*.45:.0f} q{-r*.2:.0f} {-r*.3:.0f} {-r*.15:.0f} {-r*.65:.0f}Z" fill="{LG}"/>'
def pause(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{R}" stroke="#fff" stroke-width="{r*.1:.0f}" filter="url(#sh)"/><rect x="{x-r*.38:.0f}" y="{y-r*.45:.0f}" width="{r*.26:.0f}" height="{r*.9:.0f}" rx="{r*.06:.0f}" fill="#fff"/><rect x="{x+r*.12:.0f}" y="{y-r*.45:.0f}" width="{r*.26:.0f}" height="{r*.9:.0f}" rx="{r*.06:.0f}" fill="#fff"/>'
def hand_up(x,y,s,c):  # person with one arm raised
    return person(x,y,s,c)+f'<path d="M{x+26*s:.0f} {y+44*s:.0f} L{x+46*s:.0f} {y-30*s:.0f}" {st(14*s,c)}/><circle cx="{x+48*s:.0f}" cy="{y-38*s:.0f}" r="{10*s:.0f}" fill="{c}"/>'
# header
o=globe(800,430,190)+pause(960,290,80)
o+=hand_up(540,640,1.6,SKIN[2])+person(700,690,1.3,SKIN[1])+person(900,690,1.3,SKIN[3])+person(1060,640,1.6,SKIN[0])
header('stop-the-world-event-illustration',safe(o,1.0,800,500))
# stages
s1=person(160,90,1.3,SKIN[2])+excl(290,110,44,R)
s2=hand_up(150,90,1.3,SKIN[2])+pause(290,110,50)
s3=group(200,110,SKIN[1],1.5)+speech(120,60,.8,"#fff",B)+speech(290,60,.8,"#fff",B)
s4=group(200,110,SKIN[1],1.5)+ok(290,70,30)
s5=f'<rect x="90" y="50" width="170" height="170" rx="12" fill="#fff" filter="url(#sh)"/>'+''.join(check(120,90+k*44,.8,G,7)+f'<rect x="146" y="{82+k*44}" width="{[80,60,72][k]}" height="14" rx="7" fill="#c7d3df"/>'+f'<circle cx="240" cy="{90+k*44}" r="12" fill="{[SKIN[0],SKIN[2],SKIN[3]][k]}"/>' for k in range(3))+person(320,100,.9,SKIN[1])
for n,b in (('notice',s1),('stop',s2),('talk',s3),('agree',s4),('act',s5)): stage('stop-the-world-event-'+n,b)
print('ok')
