import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; MG="#2f9e44"; MY="#f5b800"; MR="#d6334a"
def jar(x,y,s=1,marbles=()):
    o=f'<rect x="{x-80*s:.0f}" y="{y-170*s:.0f}" width="{160*s:.0f}" height="{36*s:.0f}" rx="{10*s:.0f}" fill="#9aa7b5"/>'
    o+=f'<path d="M{x-70*s:.0f} {y-134*s:.0f} V{y-110*s:.0f} Q{x-120*s:.0f} {y-90*s:.0f} {x-120*s:.0f} {y-40*s:.0f} V{y+110*s:.0f} Q{x-120*s:.0f} {y+150*s:.0f} {x-80*s:.0f} {y+150*s:.0f} H{x+80*s:.0f} Q{x+120*s:.0f} {y+150*s:.0f} {x+120*s:.0f} {y+110*s:.0f} V{y-40*s:.0f} Q{x+120*s:.0f} {y-90*s:.0f} {x+70*s:.0f} {y-110*s:.0f} V{y-134*s:.0f}" fill="#eef6fb" stroke="{D}" stroke-width="{10*s:.0f}" stroke-linejoin="round"/>'
    for (dx,dy,c) in marbles: o+=f'<circle cx="{x+dx*s:.0f}" cy="{y+dy*s:.0f}" r="{30*s:.0f}" fill="{c}"/><circle cx="{x+dx*s-9*s:.0f}" cy="{y+dy*s-10*s:.0f}" r="{8*s:.0f}" fill="#fff" opacity=".5"/>'
    return o
M=[(-62,110,MG),(0,112,MG),(62,110,MY),(-32,56,MG),(30,56,MG),(-62,4,MG),(4,2,MY)]
def face(x,y,r,c,mood):
    m={1:f'M{x-r*.45:.0f} {y+r*.18:.0f} Q{x} {y+r*.6:.0f} {x+r*.45:.0f} {y+r*.18:.0f}',0:f'M{x-r*.4:.0f} {y+r*.3:.0f} H{x+r*.4:.0f}',-1:f'M{x-r*.45:.0f} {y+r*.45:.0f} Q{x} {y+r*.05:.0f} {x+r*.45:.0f} {y+r*.45:.0f}'}[mood]
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x-r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.11:.0f}" fill="#fff"/><circle cx="{x+r*.35:.0f}" cy="{y-r*.2:.0f}" r="{r*.11:.0f}" fill="#fff"/><path d="{m}" {st(max(3,r*.1),"#fff")}/>'
# header: a jar of mostly green marbles, a yellow one and a red one dropping in
o=jar(700,520,1.2,M)+f'<circle cx="800" cy="245" r="36" fill="{MR}"/>'+f'<path d="M800 290 V310" {st(6,"#c7d3df")} stroke-dasharray="8 8"/>'
o+=face(960,400,50,MG,1)+face(960,520,50,MY,0)+face(960,640,50,MR,-1)
header('mood-marbles-illustration',safe(o,1.05,820,490))
# panel: three marbles, three moods
o=''
for k,(c,mood) in enumerate(((MG,1),(MY,0),(MR,-1))):
    x=220+k*380
    o+=f'<g filter="url(#sh)"><rect x="{x-160}" y="160" width="320" height="480" rx="24" fill="#fff"/></g>'+f'<circle cx="{x}" cy="330" r="100" fill="{c}"/><circle cx="{x-30}" cy="295" r="24" fill="#fff" opacity=".5"/>'+face(x,520,60,c,mood)
panel('mood-marbles-colours',o)
# stages
stage('mood-marbles-jar', jar(200,140,.6,M[:3]))
fitstage('mood-marbles-colours-stage', ''.join(f'<rect x="{90+k*80}" y="90" width="60" height="60" rx="6" fill="{c}"/>' for k,c in enumerate((MG,MY,MR)))+person(330,200,.7,"#7c4dff"))
stage('mood-marbles-anytime', jar(140,140,.55,M[:4])+f'<circle cx="290" cy="80" r="22" fill="{MY}"/>'+arrow(270,95,190,90,"#9aa7b5",5)+ptimer(320,180,30,.6,"#ec6624"))
stage('mood-marbles-watch', jar(130,140,.55,M[:4]+[(0,0,MR)])+f'<path d="M240 130 Q290 90 340 130 Q290 170 240 130Z" fill="#fff" stroke="{B}" stroke-width="6"/><circle cx="290" cy="130" r="14" fill="{B}"/>')
stage('mood-marbles-address', group(130,170,B,.9)+speech(270,90,.9,"#fff",B)+f'<circle cx="270" cy="86" r="14" fill="{MR}"/>')
print('ok')
