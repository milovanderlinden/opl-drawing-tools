import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#1f2d3d"
def actor(x,y,s=1,c=D): return person(x,y-40*s,1.3*s,c)
def bub(x,y,s=1,c=D): return f'<path d="M{x-40*s:.0f} {y-38*s:.0f} H{x+40*s:.0f} V{y+22*s:.0f} H{x-12*s:.0f} L{x-34*s:.0f} {y+44*s:.0f} V{y+22*s:.0f} H{x-40*s:.0f}Z" fill="#fff" stroke="{c}" stroke-width="{11*s:.1f}" stroke-linejoin="round"/>'
def pdoc(x,y,s=1,c=D): return f'<path d="M{x-34*s:.0f} {y-46*s:.0f} H{x+14*s:.0f} L{x+34*s:.0f} {y-26*s:.0f} V{y+46*s:.0f} H{x-34*s:.0f}Z" fill="{c}"/><rect x="{x-20*s:.0f}" y="{y-2*s:.0f}" width="{40*s:.0f}" height="{8*s:.0f}" fill="#fff"/><rect x="{x-20*s:.0f}" y="{y+16*s:.0f}" width="{40*s:.0f}" height="{8*s:.0f}" fill="#fff"/>'
def sysl(x,y,s=1,c=D): return f'<rect x="{x-50*s:.0f}" y="{y-40*s:.0f}" width="{100*s:.0f}" height="{66*s:.0f}" rx="{6*s:.0f}" fill="#fff" stroke="{c}" stroke-width="{11*s:.1f}"/><rect x="{x-66*s:.0f}" y="{y+30*s:.0f}" width="{132*s:.0f}" height="{12*s:.0f}" rx="{4*s:.0f}" fill="{c}"/>'
def info(x,y,s=1,c=D): return f'<circle cx="{x}" cy="{y}" r="{38*s:.0f}" fill="#fff" stroke="{c}" stroke-width="{10*s:.1f}"/><circle cx="{x}" cy="{y-16*s:.0f}" r="{6*s:.0f}" fill="{c}"/><rect x="{x-5*s:.0f}" y="{y-4*s:.0f}" width="{10*s:.0f}" height="{28*s:.0f}" fill="{c}"/>'
def ar(x1,y1,x2,y2,s=1): return arrow(x1,y1,x2,y2,D,6*s)
def mk(x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{20*s:.0f}" fill="{R}" stroke="#fff" stroke-width="{5*s:.0f}"/>'

def story(s=1,ox=0,oy=0):
    P=lambda x,y:(ox+x*s,oy+y*s)
    o=''
    C,K,S=P(150,400),P(600,400),P(1060,400)
    o+=actor(*C,s)+actor(*K,s)+sysl(*S,s)
    objs=[(bub,360,130),(bub,360,400),(bub,360,600),(bub,360,740),(pdoc,850,150),(pdoc,850,400),(info,870,660)]
    for f,x,y in objs: o+=f(*P(x,y),s)
    A=[((190,320),(310,160)),((410,160),(560,320)),          # 1 asks for reservation
       ((650,320),(800,170)),((900,170),(1030,330)),         # 2 finds seats in screen plan
       ((550,400),(420,400)),((300,400),(220,400)),          # 3 recommends available seats
       ((200,470),(310,580)),((410,580),(560,470)),          # 4 confirms offered seats
       ((650,400),(800,400)),((900,400),(990,400)),          # 5 marks seats as reserved
       ((1050,470),(920,630)),((820,630),(650,480)),         # 6 system generates number
       ((570,480),(410,720)),((300,720),(160,500))]          # 7 tells reservation number
    for (a,b) in A: o+=ar(*P(*a),*P(*b),s)
    for k in range(0,14,2):
        (x1,y1),(x2,y2)=A[k]; o+=mk(*P(x1+(x2-x1)*.3,y1+(y2-y1)*.3),s)
    return o

def mini(x,y,s=1):
    # actor -> bubble -> actor, then actor -> document -> system; positions from top-left x,y
    P=lambda a,b:(x+a*s,y+b*s)
    o=actor(*P(60,110),s)+bub(*P(220,80),s)+actor(*P(380,110),s)
    o+=ar(*P(105,70),*P(170,70),s)+ar(*P(270,70),*P(335,70),s)+mk(*P(130,70),s)
    o+=pdoc(*P(220,240),s)+sysl(*P(380,250),s)
    o+=ar(*P(370,150),*P(260,210),s)+ar(*P(260,250),*P(310,250),s)+mk(*P(330,165),s)
    return o
panel('domain-storytelling-story',story(1,0,-20))

# header: expert tells, moderator draws on a board
o=f'<g filter="url(#sh)"><rect x="740" y="210" width="440" height="330" rx="14" fill="#fff"/></g>'
o+=mini(745,225,.95)
o+=person(520,560,1.6,SKIN[0])+bub(560,380,1.3,B)
o+=''.join(f'<rect x="{528}" y="{356+k*18}" width="{[60,44][k]}" height="9" rx="4" fill="#9aa7b5"/>' for k in range(2))
o+=person(1060,640,1.5,P)+marker(1120,600,1.0,-20)
header('domain-storytelling-illustration',o)

# stages
stage('domain-storytelling-example', person(130,110,1.1,SKIN[0])+bub(250,100,1.0,B)+''.join(f'<rect x="222" y="{82+k*16}" width="{[56,40][k]}" height="8" rx="4" fill="#9aa7b5"/>' for k in range(2)))
stage('domain-storytelling-questions', ''.join(bub(110+k*95,130,.85,B)+qmark(110+k*95,122,.6,R) for k in range(3)))
stage('domain-storytelling-draw', f'<g filter="url(#sh)"><rect x="60" y="40" width="230" height="180" rx="10" fill="#fff"/></g>'+mini(72,48,.48)+marker(320,200,.8,-30))
stage('domain-storytelling-check', f'<g filter="url(#sh)"><rect x="150" y="40" width="200" height="160" rx="10" fill="#fff"/></g>'+mini(160,52,.42)+person(90,110,1.0,SKIN[0])+ok(330,200,26))
stage('domain-storytelling-next', f'<g filter="url(#sh)"><rect x="40" y="70" width="140" height="110" rx="10" fill="#fff"/></g>'+mini(45,77,.3)+arrow(195,125,240,125,R,7)+''.join(f'<g filter="url(#sh)"><rect x="{255+(k%2)*58}" y="{70+(k//2)*58}" width="50" height="50" rx="3" fill="{[OR,Y,OR,BL][k]}"/></g>' for k in range(4)))
print('ok')
