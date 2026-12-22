import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
D="#2b3a4a"; GR="#c7d3df"; OR2="#ec6624"; WALL="#f3ead8"
def drill(x,y,s=1):
    o=f'<path d="M{x-90*s:.0f} {y-40*s:.0f} H{x+40*s:.0f} Q{x+60*s:.0f} {y-40*s:.0f} {x+60*s:.0f} {y-20*s:.0f} V{y+10*s:.0f} Q{x+60*s:.0f} {y+30*s:.0f} {x+40*s:.0f} {y+30*s:.0f} H{x-90*s:.0f} Q{x-110*s:.0f} {y+30*s:.0f} {x-110*s:.0f} {y+10*s:.0f} V{y-20*s:.0f} Q{x-110*s:.0f} {y-40*s:.0f} {x-90*s:.0f} {y-40*s:.0f}Z" fill="{OR2}"/>'
    o+=f'<path d="M{x-60*s:.0f} {y+30*s:.0f} L{x-80*s:.0f} {y+130*s:.0f} H{x-20*s:.0f} L{x-10*s:.0f} {y+30*s:.0f}Z" fill="{D}"/>'
    o+=f'<rect x="{x+60*s:.0f}" y="{y-18*s:.0f}" width="{30*s:.0f}" height="{30*s:.0f}" rx="{4*s:.0f}" fill="{D}"/><path d="M{x+90*s:.0f} {y-3*s:.0f} H{x+150*s:.0f}" {st(10*s,"#8aa0b8")}/>'
    return o
def frame(x,y,w,h,s=1):
    o=f'<path d="M{x+w/2:.0f} {y-50*s:.0f} L{x+10*s:.0f} {y:.0f} M{x+w/2:.0f} {y-50*s:.0f} L{x+w-10*s:.0f} {y:.0f}" {st(4*s,D)}/><circle cx="{x+w/2:.0f}" cy="{y-50*s:.0f}" r="{7*s:.0f}" fill="{D}"/>'
    o+=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{6*s:.0f}" fill="#b07b45"/></g><rect x="{x+14*s:.0f}" y="{y+14*s:.0f}" width="{w-28*s:.0f}" height="{h-28*s:.0f}" fill="{BL}"/>'
    o+=f'<path d="M{x+14*s:.0f} {y+h-14*s:.0f} L{x+w*.38:.0f} {y+h*.45:.0f} L{x+w*.6:.0f} {y+h*.7:.0f} L{x+w*.75:.0f} {y+h*.55:.0f} L{x+w-14*s:.0f} {y+h-14*s:.0f}Z" fill="{G}"/><circle cx="{x+w*.72:.0f}" cy="{y+h*.3:.0f}" r="{14*s:.0f}" fill="{Y}"/>'
    return o
# header: drill -> hole -> picture
o=f'<rect x="430" y="210" width="740" height="580" rx="20" fill="{WALL}"/>'
o+=drill(590,470,1.3)
o+=arrow(800,466,850,466,G,12)
o+=f'<circle cx="890" cy="466" r="18" fill="{D}"/>'
o+=arrow(925,466,960,466,G,12)
o+=frame(972,390,188,170,1.2)
header('jobs-to-be-done-illustration',o)
# job story panel: three brackets with icons
def bracket(x,w,c,y=480): return f'<path d="M{x} {y-40} V{y} H{x+w} V{y-40}" {st(14,c)}/>'
def pin(x,y,s=1,c=OR2): return f'<path d="M{x} {y+60*s:.0f} L{x-36*s:.0f} {y+12*s:.0f} A{48*s:.0f} {48*s:.0f} 0 1 1 {x+36*s:.0f} {y+12*s:.0f}Z" fill="{c}"/><circle cx="{x}" cy="{y-12*s:.0f}" r="{18*s:.0f}" fill="#fff"/>'
def heart(x,y,s=1,c="#e3a21a"): return f'<path d="M{x} {y+50*s:.0f} C{x-90*s:.0f} {y-10*s:.0f} {x-50*s:.0f} {y-70*s:.0f} {x} {y-30*s:.0f} C{x+50*s:.0f} {y-70*s:.0f} {x+90*s:.0f} {y-10*s:.0f} {x} {y+50*s:.0f}Z" fill="{c}"/>'
o=bracket(70,320,OR2)+bracket(440,320,"#e3a21a")+bracket(810,320,"#2f7f7a")
o+=pin(230,330,1.6)+ptimer(320,280,34,.25,OR2)
o+=heart(600,350,1.7)
o+=flag(950,350,1.3,"#2f7f7a")
o+=arrow(395,380,435,380,GR,8)+arrow(765,380,805,380,GR,8)
panel('jobs-to-be-done-job-story',o)
# stages
stage('jobs-to-be-done-understand', group(150,90,B,1.0)+f'<circle cx="290" cy="130" r="50" fill="{P}"/><circle cx="290" cy="130" r="32" fill="#fff"/><circle cx="290" cy="130" r="16" fill="{P}"/>')
stage('jobs-to-be-done-discover', person(140,70,1.0,SKIN[1])+person(260,70,1.0,B)+speech(200,50,.5,"#fff",G)+mag(320,170,22,B))
stage('jobs-to-be-done-create', f'<circle cx="160" cy="120" r="44" fill="{Y}" stroke="#d9a400" stroke-width="6"/><rect x="144" y="162" width="32" height="24" rx="5" fill="#9aa7b5"/>'+person(280,80,1.0,SKIN[2]))
stage('jobs-to-be-done-deliver', pkg(110,90,110)+arrow(240,130,300,130,G,10)+ok(320,130,28))
print('ok')
