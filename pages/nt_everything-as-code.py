import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; GR="#c7d3df"
def cdoc(x,y,s=1,c=B):
    w,h=110*s,140*s
    o=f'<g filter="url(#sh)"><path d="M{x-w/2:.0f} {y-h/2:.0f} H{x+w/2-28*s:.0f} L{x+w/2:.0f} {y-h/2+28*s:.0f} V{y+h/2:.0f} H{x-w/2:.0f}Z" fill="#fff" stroke="{c}" stroke-width="{6*s:.1f}" stroke-linejoin="round"/></g>'
    return o+code(x,y+8*s,.75*s,c)
def rack(x,y,s=1,c=B,n=3):
    o=f'<g filter="url(#sh)"><rect x="{x-60*s:.0f}" y="{y-n*24*s:.0f}" width="{120*s:.0f}" height="{n*48*s:.0f}" rx="{8*s:.0f}" fill="{c}"/></g>'
    for k in range(n):
        yy=y-n*24*s+k*48*s
        o+=f'<rect x="{x-48*s:.0f}" y="{yy+10*s:.0f}" width="{96*s:.0f}" height="{28*s:.0f}" rx="{4*s:.0f}" fill="#ffffff22"/><circle cx="{x+34*s:.0f}" cy="{yy+24*s:.0f}" r="{5*s:.0f}" fill="{G}"/>'
    return o
def cloud(x,y,s=1,c=BL): return f'<path d="M{x-70*s:.0f} {y+30*s:.0f} Q{x-100*s:.0f} {y+30*s:.0f} {x-95*s:.0f} {y:.0f} Q{x-90*s:.0f} {y-30*s:.0f} {x-55*s:.0f} {y-25*s:.0f} Q{x-40*s:.0f} {y-65*s:.0f} {x:.0f} {y-60*s:.0f} Q{x+40*s:.0f} {y-60*s:.0f} {x+50*s:.0f} {y-25*s:.0f} Q{x+95*s:.0f} {y-25*s:.0f} {x+95*s:.0f} {y+5*s:.0f} Q{x+95*s:.0f} {y+30*s:.0f} {x+65*s:.0f} {y+30*s:.0f}Z" fill="{c}"/>'
def repo(x,y,s=1): return f'<g filter="url(#sh)"><rect x="{x-70*s:.0f}" y="{y-80*s:.0f}" width="{140*s:.0f}" height="{160*s:.0f}" rx="{14*s:.0f}" fill="{B}"/></g>'+gitline(x,y,s*1.0,"#fff")

# header
o=cdoc(560,500,2.0)
o+=arrow(690,500,790,330,R,9)+arrow(690,500,790,500,R,9)+arrow(690,500,790,670,R,9)
o+=cloud(940,310,1.1)+rack(900,500,.9,B,3)+gear(900,690,60,G)
o+=f'<rect x="1000" y="465" width="0" height="0"/>'
header('everything-as-code-illustration',o)

# stack panel
rows=[(OR,'net'),(B,'srv'),(G,'os'),(P,'build'),(BL,'app'),("#8a63c8",'deploy')]
o=''
for k,(c,kind) in enumerate(rows[::-1]):
    y=90+k*120
    o+=f'<g filter="url(#sh)"><rect x="220" y="{y}" width="460" height="96" rx="14" fill="{c}"/></g>'
    o+=cdoc(900,y+48,.62)+f'<path d="M690 {y+48} H850" stroke="{GR}" stroke-width="6" stroke-dasharray="14 10"/>'
icons=['<path d="M{x0} {y0} h0"/>']
# simple glyphs inside layers
for k,(c,kind) in enumerate(rows[::-1]):
    y=90+k*120+48
    if kind=='net': o+=''.join(f'<rect x="{280+i*60}" y="{y-12}" width="36" height="24" rx="4" fill="#fff"/>' for i in range(6))
    if kind=='srv': o+=''.join(f'<rect x="{270+i*130}" y="{y-26}" width="110" height="52" rx="6" fill="#ffffff55"/><circle cx="{360+i*130}" cy="{y}" r="7" fill="{G}"/>' for i in range(3))
    if kind=='os': o+=f'<rect x="300" y="{y-28}" width="80" height="56" rx="6" fill="#fff"/><rect x="310" y="{y-18}" width="60" height="36" fill="{c}"/>'+''.join(f'<rect x="{420+i*70}" y="{y-8}" width="50" height="16" rx="8" fill="#ffffff88"/>' for i in range(3))
    if kind=='build': o+=gear(330,y,28,"#fff",hole=c)+gear(400,y,20,"#fff",hole=c)+''.join(f'<rect x="{460+i*60}" y="{y-8}" width="44" height="16" rx="8" fill="#ffffff88"/>' for i in range(3))
    if kind=='app': o+=''.join(toggle(310+i*120,y,i!=1,1.0) for i in range(3))
    if kind=='deploy': o+=rocket(330,y+6,.6)+''.join(f'<rect x="{400+i*80}" y="{y-14}" width="56" height="28" rx="6" fill="#fff"/>' for i in range(3))
o+=f'<path d="M1050 90 V770" stroke="{GR}" stroke-width="8"/>'+''.join(f'<circle cx="1050" cy="{y}" r="26" fill="#fff" stroke="{B}" stroke-width="10"/>' for y in (170,330,490,650))
panel('everything-as-code-stack',o)

# phoenix
o=rack(260,420,1.5,"#8aa0b8",4)+bad(330,280,46)
o+=cdoc(600,420,1.3)+arrow(700,420,820,420,R,10)
o+=rack(960,420,1.5,B,4)+ok(1030,280,46)
o+=f'<path d="M380 420 H500" stroke="{GR}" stroke-width="6" stroke-dasharray="14 10"/>'
panel('everything-as-code-phoenix',o)

# repeatable
o=cdoc(220,400,1.6)+''.join(arrow(330,400,600,y,R,9) for y in (130,310,490,670))
for y,c in ((130,BL),(310,"#b8c7f5"),(490,LG)): o+=cloud(800,y+10,1.2,c)+rack(800,y+15,.5,B,2)
o+=f'<g filter="url(#sh)"><rect x="710" y="610" width="180" height="130" rx="12" fill="#fff"/></g>'+building(800,675,1.1,B)
panel('everything-as-code-repeatable',o)

# stages
stage('everything-as-code-trace', gitline(150,130,1.1,B)+person(320,90,.9,SKIN[1]))
stage('everything-as-code-repeat', cdoc(120,130,.8)+arrow(175,130,215,130,R,6)+rack(290,110,.5,B,2)+rack(290,180,.5,B,2) if False else cdoc(110,130,.8)+arrow(170,130,210,130,R,6)+cloud(290,90,.55,BL)+cloud(290,180,.55,LG))
stage('everything-as-code-tested', flask(200,130,1.1,G)+ok(270,80,26))
stage('everything-as-code-phoenix-step', rack(130,140,.7,"#8aa0b8",3)+bad(160,70,20)+arrow(185,140,225,140,R,6)+rack(285,140,.7,B,3)+ok(315,70,20))
stage('everything-as-code-shared', group(140,90,SKIN[0],1.1)+group(270,90,SKIN[2],1.1)+cdoc(205,150,.6))
print('ok')
