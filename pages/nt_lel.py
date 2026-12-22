import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; LEAD="#ec6624"
def plate(x,y,s=1,food=True):
    o=f'<ellipse cx="{x}" cy="{y}" rx="{34*s}" ry="{10*s}" fill="#fff" stroke="#9aa7b5" stroke-width="{3*s}"/>'
    if food: o+=f'<ellipse cx="{x}" cy="{y-6*s}" rx="{18*s}" ry="{8*s}" fill="#e3a21a"/>'
    return o
def pot(x,y,s=1): return f'<path d="M{x-70*s} {y} H{x+70*s} V{y+70*s} Q{x+70*s} {y+90*s} {x+50*s} {y+90*s} H{x-50*s} Q{x-70*s} {y+90*s} {x-70*s} {y+70*s}Z" fill="#7d8b99"/><rect x="{x-80*s}" y="{y-10*s}" width="{160*s}" height="16" rx="6" fill="#5f6d7b"/><path d="M{x-20*s} {y-30*s} q10 -20 0 -40 M{x+20*s} {y-30*s} q10 -20 0 -40" {st(5*s,"#c7d3df")}/>'
def umbrella(x,y,s=1,c=LEAD): return f'<path d="M{x-170*s} {y} Q{x} {y-170*s} {x+170*s} {y} Q{x+128*s} {y-24*s} {x+85*s} {y} Q{x+42*s} {y-24*s} {x} {y} Q{x-42*s} {y-24*s} {x-85*s} {y} Q{x-128*s} {y-24*s} {x-170*s} {y}Z" fill="{c}"/><path d="M{x} {y} V{y+170*s} q0 26 -26 26" fill="none" stroke="{D}" stroke-width="{9*s}" stroke-linecap="round"/>'
# header: leader behind pot serving, line of team members holding plates
o=person(1060,400,1.4,LEAD)
o+=pot(1030,490,1.0)
o+=f'<rect x="430" y="580" width="740" height="26" rx="8" fill="#b07b45"/>'
o+=f'<path d="M1000 440 L960 500" {st(10,D)}/><ellipse cx="955" cy="506" rx="22" ry="10" fill="{D}"/>'
for i,x in enumerate((500,620,740,860)):
    o+=person(x,450,1.1,SKIN[i%4])+plate(x+30,540,1.0,food=(i==3))
header('leaders-eat-last-illustration',safe(o,1.08,800,480))
# umbrella panel
o=umbrella(600,330,1.9)
o+=group(600,560,B,2.0)
for i in range(9):
    x=140+i*110
    if 260<x<940: continue
    o+=''.join(f'<path d="M{x+k*30} {130+k*70} l-10 30" {st(6,"#7cc4f2")}/>' for k in range(5))
o+=''.join(f'<path d="M{x} {120} l-10 30" {st(6,"#7cc4f2")}/>' for x in (300,420,780,900))
panel('leaders-eat-last-umbrella',o)
# five habit stages
stage('leaders-eat-last-early', ptimer(150,130,62,.9,LEAD)+person(290,110,1.0,LEAD)+check(150,240,1,G,0))
stage('leaders-eat-last-drink', f'<path d="M150 70 H240 L228 200 H162Z" fill="#fff" stroke="{D}" stroke-width="6"/><path d="M240 100 q36 0 36 30 q0 30 -40 30" fill="none" stroke="{D}" stroke-width="6"/><path d="M180 50 q10 -14 0 -28 M210 50 q10 -14 0 -28" {st(5,"#9aa7b5")}/>'+group(320,140,B,.6))
stage('leaders-eat-last-help', person(120,90,1.0,LEAD)+speech(230,80,1.0,"#fff",LEAD)+qmark(230,78,.36,LEAD)+group(320,150,B,.6))
stage('leaders-eat-last-extra-hour', f'<circle cx="160" cy="130" r="70" fill="#fff" stroke="{D}" stroke-width="8"/><path d="M160 130 V80 M160 130 L200 150" {st(8,D)}/><path d="M160 60 A70 70 0 0 1 220 95" fill="none" stroke="{LEAD}" stroke-width="16"/>'+person(300,110,1.0,LEAD))
stage('leaders-eat-last-credit', f'<path d="M120 60 H200 V100 Q200 150 160 150 Q120 150 120 100Z" fill="{Y}" stroke="#d99a00" stroke-width="5"/><rect x="148" y="150" width="24" height="30" fill="#d99a00"/><rect x="126" y="180" width="68" height="16" rx="5" fill="#d99a00"/>'+arrow(220,130,260,130,G,9)+group(320,140,B,.65))
print('ok')
