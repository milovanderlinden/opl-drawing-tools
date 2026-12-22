import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
def face(x,y,r,c,mood):
    m={1:f'M{x-r*.45:.0f} {y+r*.2:.0f} Q{x} {y+r*.65:.0f} {x+r*.45:.0f} {y+r*.2:.0f}',0:f'M{x-r*.4:.0f} {y+r*.35:.0f} H{x+r*.4:.0f}',-1:f'M{x-r*.45:.0f} {y+r*.5:.0f} Q{x} {y+r*.05:.0f} {x+r*.45:.0f} {y+r*.5:.0f}'}[mood]
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x-r*.33:.0f}" cy="{y-r*.22:.0f}" r="{r*.1:.0f}" fill="{B}"/><circle cx="{x+r*.33:.0f}" cy="{y-r*.22:.0f}" r="{r*.1:.0f}" fill="{B}"/><path d="{m}" {st(max(2,r*.1),B)}/>'
GM="#5cb85c"; RM="#e2463b"
def jar(x,y,s,cols,seed=1):
    random.seed(seed)
    w,h=150*s,170*s
    o=f'<rect x="{x-w*.38:.0f}" y="{y-h/2-26*s:.0f}" width="{w*.76:.0f}" height="{24*s:.0f}" rx="{6*s:.0f}" fill="{B}"/>'
    o+=f'<path d="M{x-w*.34:.0f} {y-h/2:.0f} Q{x-w/2:.0f} {y-h/2+16*s:.0f} {x-w/2:.0f} {y-h/2+50*s:.0f} V{y+h/2-16*s:.0f} Q{x-w/2:.0f} {y+h/2:.0f} {x-w/2+16*s:.0f} {y+h/2:.0f} H{x+w/2-16*s:.0f} Q{x+w/2:.0f} {y+h/2:.0f} {x+w/2:.0f} {y+h/2-16*s:.0f} V{y-h/2+50*s:.0f} Q{x+w/2:.0f} {y-h/2+16*s:.0f} {x+w*.34:.0f} {y-h/2:.0f}Z" fill="#eef6fb" stroke="{B}" stroke-width="{6*s:.0f}"/>'
    r=17*s; k=0
    for row in range(len(cols)):
        for col in range(3):
            if k>=len(cols): break
            cx=x-w*.27+col*w*.27+(row%2)*w*.06; cy=y+h/2-r-8*s-row*r*1.8
            o+=f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="{cols[k]}"/><circle cx="{cx-r*.35:.0f}" cy="{cy-r*.35:.0f}" r="{r*.25:.0f}" fill="#fff" opacity=".6"/>'; k+=1
    return o
o=jar(600,450,1.6,[GM]*8,2)+face(600,230,40,GM,1)+jar(1000,450,1.6,[RM]*3,3)+face(1000,230,40,RM,-1)
o+=person(800,560,1.6,SKIN[1])+f'<circle cx="740" cy="610" r="22" fill="{GM}"/><path d="M745 585 Q790 250 680 270" stroke="{B}" stroke-width="5" fill="none" stroke-dasharray="10 8"/><path d="M698 256 L678 270 L698 286" {st(5,B)}/>'
header('team-sentiment-illustration',safe(o,1.0,800,450))
stage('team-sentiment-introduce',person(130,110,1.1,P)+speech(220,60,.9,"#fff",B)+group(300,150,SKIN[2],1.0))
stage('team-sentiment-place',jar(130,140,.75,[],1)+jar(270,140,.75,[],1)+f'<rect x="80" y="215" width="250" height="10" rx="5" fill="{B}"/>'+face(130,40,18,GM,1)+face(270,40,18,RM,-1))
stage('team-sentiment-add',jar(200,150,.85,[GM]*4,1)+f'<circle cx="290" cy="40" r="15" fill="{GM}"/><path d="M280 58 Q260 80 240 80" {st(4,B)} stroke-dasharray="7 6"/>')
stage('team-sentiment-change',jar(130,150,.65,[GM]*3,1)+jar(280,150,.65,[RM]*2,1)+f'<path d="M180 60 Q205 20 240 60" {st(5,B)}/><path d="M228 48 L242 62 L246 44" {st(5,B)}/>'+f'<circle cx="205" cy="90" r="13" fill="{RM}"/>')
stage('team-sentiment-discuss',group(200,110,SKIN[1],1.4)+face(110,60,30,RM,-1)+speech(290,60,.8,"#fff",B))
# panel: mood over time
pz=f'<rect x="100" y="100" width="1000" height="600" rx="20" fill="#fff" stroke="{B}" stroke-width="5" filter="url(#sh)"/>'
pz+=face(170,220,34,GM,1)+face(170,400,34,Y,0)+face(170,580,34,RM,-1)
for yy in (220,400,580): pz+=f'<path d="M230 {yy} H1060" stroke="#d6e0ea" stroke-width="3"/>'
vals=[1,1,0,1,-1,-1,0,1,1,1]
xs=[290+k*84 for k in range(10)]
ys=[400-v*180 for v in vals]
pz+=f'<polyline points="{" ".join(f"{a},{b}" for a,b in zip(xs,ys))}" {st(8,B)}/>'
for a,b,v in zip(xs,ys,vals): pz+=f'<circle cx="{a}" cy="{b}" r="20" fill="{ {1:GM,0:Y,-1:RM}[v] }" stroke="#fff" stroke-width="5"/>'
pz+=excl(640,700-90,0,R) if False else ''
pz+=f'<rect x="600" y="140" width="190" height="530" rx="14" fill="{RM}" opacity=".08"/>'
pz+=group(700,830-200,SKIN[2],0) if False else ''
panel('team-sentiment-trend',pz)
print('ok')
