import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
RED="#d9483b"
CA,CB=SKIN[2],R
def fail(x,y,r=22): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED}"/>'+cross(x,y,r/24,"#fff",max(3,r/4))
def scr(x,y,w=150,h=100): return card(x-w//2,y-h//2,w,h)+''.join(f'<rect x="{x-w//2+16}" y="{y-h//2+16+k*20}" width="{[70,100,54,84][k]}" height="8" rx="4" fill="#c7d3df"/>' for k in range(4))
def ball(x,y,r=14): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{R}" stroke-width="4"/>'
def bounce(x1,x2,y,h,c=R): return f'<path d="M{x1} {y} Q{(x1+x2)/2} {y-h} {x2} {y}" {st(5,c)} stroke-dasharray="12 9"/>'
# header: two developers, one screen, ball bouncing between with red/green
o=person(570,470,1.5,CA)+person(1030,470,1.5,CB)+scr(800,560,220,140)
o+=f'<rect x="770" y="630" width="60" height="30" fill="#c7d3df"/>'
o+=bounce(600,1000,400,250)+ball(800,272,18)
o+=fail(680,320,30)+ok(920,320,30)
o+=f'<path d="M1000 650 Q800 750 600 650" {st(5,B)} stroke-dasharray="12 9"/><path d="M614 636 L596 652 L620 662" {st(5,B)}/>'
header('ping-pong-programming-illustration',safe(o,1.2,800,490))
def two(active,mark):
    o=person(80,110,.95,CA if active=='A' else '#c7d3df')+person(320,110,.95,CB if active=='B' else '#c7d3df')+scr(200,150,130,90)
    return o+mark
stage('ping-pong-programming-red',two('A',fail(80,40,24)))
stage('ping-pong-programming-green',two('B',ok(320,40,24)))
stage('ping-pong-programming-next',two('B',fail(320,40,24)))
def ref():
    return person(80,110,.95,CA)+person(320,110,.95,CB)+scr(200,150,130,90)+gear(200,60,30,G)
stage('ping-pong-programming-refactor',ref())
# panel: mob variant, people in a ring passing the ball
cx,cy,Rr=600,420,250
o=''
cols=[CA,CB,SKIN[0],SKIN[1],"#9b6fc0"]
pts=[(cx+Rr*math.cos(math.radians(-90+k*72)),cy+Rr*math.sin(math.radians(-90+k*72))) for k in range(5)]
for k in range(5):
    x1,y1=pts[k]; x2,y2=pts[(k+1)%5]
    mx,my=(x1+x2)/2,(y1+y2)/2; dx,dy=mx-cx,my-cy; f=1.25
    o+=f'<path d="M{x1:.0f} {y1+20:.0f} Q{cx+dx*f:.0f} {cy+dy*f+20:.0f} {x2:.0f} {y2+20:.0f}" {st(5,R)} stroke-dasharray="12 9"/>'
for k,(x,y) in enumerate(pts): o+=person(x,y-30,1.0,cols[k])
o+=scr(cx,cy+20,200,130)
o+=fail(pts[1][0]+70,pts[1][1]-60,22)+ok(pts[2][0]+60,pts[2][1]-60,22)+fail(pts[3][0]-60,pts[3][1]-60,22)
panel('ping-pong-programming-mob',o)
print('ok')
