import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
# header: two people disagree (bubbles), but carry one arrow towards a flag
o=person(560,470,1.5,SKIN[0])+person(780,470,1.5,SKIN[2])
o+=speech(540,330,1.2)+bad(540,322,22)+speech(800,330,1.2)+ok(800,322,22)
o+=f'<path d="M470 640 H1010" {st(26,R)}/><path d="M1000 600 L1060 640 L1000 680Z" fill="{R}"/>'
o+=flag(1120,560,1.6,G)
header('disagree-and-commit-illustration',o)
# compliance vs commitment
o=f'<rect x="30" y="60" width="550" height="680" rx="24" fill="#eef2f6"/><rect x="620" y="60" width="550" height="680" rx="24" fill="#eef2f6"/>'
o+=person(150,300,1.6,P)+f'<path d="M210 300 L270 270 V350 L210 320Z" fill="{P}"/>'+''.join(f'<g transform="rotate(12 {340+k*80} 420)">{person(340+k*80,380,1.0,"#b8c4d0")}</g>' for k in range(3))
o+=''.join(f'<circle cx="{340+k*80}" cy="330" r="16" fill="#b8c4d0"/>' for k in range(3))
o+=arrow(150,620,330,620,"#b8c4d0",10)
cols=[SKIN[0],SKIN[1],SKIN[2],SKIN[3]]
marks=[ok(0,0,18),bad(0,0,18),qmark(0,0,.45,B),ok(0,0,18)]
for k in range(4):
    x=700+k*115
    o+=person(x,330,1.1,cols[k])+speech(x,250,.8)+f'<g transform="translate({x} 244)">{marks[k]}</g>'
o+=f'<path d="M680 560 H1060" {st(24,G)}/><path d="M1050 520 L1110 560 L1050 600Z" fill="{G}"/>'+flag(1100,660,1.0,G)
panel('disagree-and-commit-commitment',o)
# short loops with review points
o=f'<rect x="30" y="60" width="1140" height="300" rx="24" fill="#eef2f6"/><rect x="30" y="440" width="1140" height="300" rx="24" fill="#eef2f6"/>'
o+=f'<rect x="90" y="170" width="900" height="80" rx="14" fill="#c7d3df"/>'+diamond(1060,210,44,"#dfe5ec")
o+=f'<path d="M110 150 Q300 120 500 150 T980 150" {st(8,P)} stroke-dasharray="4 16"/>'
for k in range(4):
    x=90+k*265
    o+=f'<rect x="{x}" y="550" width="190" height="80" rx="14" fill="{BL}"/>'+diamond(x+227,590,34)
o+=f'<path d="M110 530 Q170 505 230 530" {st(8,P)} stroke-dasharray="4 16"/>'
panel('disagree-and-commit-review-points',o)
stage('disagree-and-commit-choice',''.join(person(110+k*90,130,1.0,SKIN[k])+f'<path d="M{110+k*90+30} 140 V90" {st(9,SKIN[k])}/>' for k in range(3))+ok(330,70,20))
stage('disagree-and-commit-review',diamond(130,130,55)+mag(270,120,40))
stage('disagree-and-commit-short',''.join(f'<rect x="{50+k*80}" y="110" width="60" height="45" rx="8" fill="{BL}"/>' for k in range(4))+''.join(diamond(120+k*80,132,13) for k in range(3)))
stage('disagree-and-commit-adapt',f'<path d="M230 80 A70 70 0 1 0 270 150" {st(14,G)}/><path d="M200 50 L236 80 L200 110" {st(14,G)}/>'+spark(150,100,110,60,[.2,.4,.3,.8],B))
print('ok')