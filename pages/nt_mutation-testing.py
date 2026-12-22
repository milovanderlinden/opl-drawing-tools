import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; MU="#ec6624"; KILL="#d6334a"
def bug(x,y,s=1,c=MU):
    legs=''.join(f'<path d="M{x-14*s:.0f} {y+dy*s:.0f} L{x-34*s:.0f} {y+(dy+ddy)*s:.0f} M{x+14*s:.0f} {y+dy*s:.0f} L{x+34*s:.0f} {y+(dy+ddy)*s:.0f}" {st(4*s,D)}/>' for dy,ddy in ((-8,-10),(6,0),(18,10)))
    return legs+f'<ellipse cx="{x}" cy="{y+6*s:.0f}" rx="{20*s:.0f}" ry="{26*s:.0f}" fill="{c}"/><circle cx="{x}" cy="{y-24*s:.0f}" r="{12*s:.0f}" fill="{D}"/><path d="M{x} {y-18*s:.0f} V{y+30*s:.0f}" {st(3*s,"#00000040")}/>'
def code(x,y,w,n,hi=None,s=1):
    cols=("#7fd1ff","#ffd36b","#9bd37a","#ff9db0")
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{40*s+n*30*s:.0f}" rx="{12*s:.0f}" fill="#1e2a36"/>'
    for k in range(n):
        yy=y+24*s+k*30*s; ww=w*(.35+.12*((k*5)%4))
        if k==hi: o+=f'<rect x="{x+10*s:.0f}" y="{yy-6*s:.0f}" width="{w-20*s:.0f}" height="{24*s:.0f}" rx="{5*s:.0f}" fill="{MU}" opacity=".35"/>'
        o+=f'<rect x="{x+(24+(k%3)*18)*s:.0f}" y="{yy:.0f}" width="{ww:.0f}" height="{12*s:.0f}" rx="{6*s:.0f}" fill="{MU if k==hi else cols[k%4]}"/>'
    return o
def test(x,y,ok_=True,s=1): return f'<g filter="url(#sh)"><rect x="{x-50*s:.0f}" y="{y-34*s:.0f}" width="{100*s:.0f}" height="{68*s:.0f}" rx="{10*s:.0f}" fill="#fff"/></g>'+(ok(x,y,22*s) if ok_ else bad(x,y,22*s))
# header: a copy of the code with one line changed: the mutant; a failing test kills it
o=code(440,300,250,8)+arrow(705,420,745,420,"#9aa7b5",6)+code(760,300,250,8,hi=4)+bug(1085,430,1.5)
o+=test(820,690,True,1.0)+test(950,690,False,1.0)+f'<path d="M980 656 L1060 490" {st(5,KILL)} stroke-dasharray="10 8"/>'
header('mutation-testing-illustration',safe(o,1.0,785,510))
# panel: killed or survived
o=''
for k,(killed,x) in enumerate(((True,300),(False,900))):
    o+=code(x-170,100,340,6,hi=2,s=1.1)+bug(x+150,180,1.2)
    o+=''.join(test(x-120+j*120,480,not(killed and j==1),1.1) for j in range(3))
    if killed: o+=cross(x+150,180,3.2,KILL,12)
    else: o+=excl(x+150,330,30,MU)
    o+=f'<path d="M{x} 560 V610" {st(6,"#c7d3df")}/>'
o+=f'<path d="M600 100 V700" {st(4,"#d5dde6")}/>'+ok(300,660,40)+bad(900,660,40)
panel('mutation-testing-killed-survived',o)
# stages
stage('mutation-testing-mutate', code(80,50,160,5,hi=2,s=.8)+bug(300,130,1.1))
stage('mutation-testing-run', ''.join(test(90+j*110,130,j!=1,.9) for j in range(3)))
stage('mutation-testing-killed', bug(200,140,1.6)+cross(200,140,4.0,KILL,12))
stage('mutation-testing-survived', bug(150,140,1.4)+''.join(ok(260+j*45,140,18) for j in range(3)))
stage('mutation-testing-score', ''.join(f'<rect x="{60+j*30}" y="100" width="24" height="60" rx="4" fill="{KILL if j<7 else MU}"/>' for j in range(10))+f'<path d="M50 180 H360" {st(4,D)}/>')
print('ok')
