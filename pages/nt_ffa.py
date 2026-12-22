import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; GR="#c7d3df"; GA="#3c9a3c"; RA="#d9412b"
def farrow(x1,y,x2,w,c):
    d=1 if x2>x1 else -1; hw=w*1.6; hl=w*1.4
    return f'<path d="M{x1} {y-w/2:.0f} H{x2-d*hl:.0f} V{y-hw/2:.0f} L{x2} {y} L{x2-d*hl:.0f} {y+hw/2:.0f} V{y+w/2:.0f} H{x1}Z" fill="{c}"/>'
def dots(x,y,n,c,r=9): return ''.join(f'<circle cx="{x+k*24}" cy="{y}" r="{r}" fill="{c if k<n else "#fff"}" stroke="{c}" stroke-width="3"/>' for k in range(5))
def hub(x,y,s=1):
    o=''.join(f'<path d="M{x} {y} L{x+60*s*math.cos(a):.0f} {y+60*s*math.sin(a):.0f}" {st(5*s,B)}/>' for a in [k*math.pi/3 for k in range(6)])
    o+=''.join(f'<rect x="{x+60*s*math.cos(a)-12*s:.0f}" y="{y+60*s*math.sin(a)-12*s:.0f}" width="{24*s:.0f}" height="{24*s:.0f}" rx="4" fill="{BL}" stroke="{B}" stroke-width="3"/>' for a in [k*math.pi/3 for k in range(6)])
    return o+f'<rect x="{x-16*s:.0f}" y="{y-16*s:.0f}" width="{32*s:.0f}" height="{32*s:.0f}" rx="5" fill="{B}"/>'
import math
def balance(x,y,s=1,tilt=-8):
    o=f'<path d="M{x} {y-70*s:.0f} V{y+60*s:.0f} M{x-40*s:.0f} {y+60*s:.0f} H{x+40*s:.0f}" {st(8*s,D)}/>'
    o+=f'<g transform="rotate({tilt} {x} {y-60*s:.0f})"><path d="M{x-90*s:.0f} {y-60*s:.0f} H{x+90*s:.0f}" {st(8*s,D)}/><path d="M{x-90*s:.0f} {y-60*s:.0f} L{x-120*s:.0f} {y:.0f} H{x-60*s:.0f}Z M{x+90*s:.0f} {y-60*s:.0f} L{x+60*s:.0f} {y:.0f} H{x+120*s:.0f}Z" fill="none" stroke="{D}" stroke-width="{5*s:.1f}"/>'
    o+=f'<rect x="{x-110*s:.0f}" y="{y-14*s:.0f}" width="{40*s:.0f}" height="{14*s:.0f}" fill="{GA}"/><rect x="{x-110*s:.0f}" y="{y-30*s:.0f}" width="{40*s:.0f}" height="{14*s:.0f}" fill="{GA}"/><rect x="{x+70*s:.0f}" y="{y-14*s:.0f}" width="{40*s:.0f}" height="{14*s:.0f}" fill="{RA}"/></g>'
    return o
# header
o=f'<g filter="url(#sh)"><circle cx="800" cy="500" r="130" fill="#fff"/></g>'+flag(790,510,1.4,G)
for k,(y,w) in enumerate(((300,34),(420,52),(560,26),(690,44))): o+=farrow(440,y,660,w,GA)
for k,(y,w) in enumerate(((320,30),(460,40),(610,22),(720,30))): o+=farrow(1160,y,940,w,RA)
header('force-field-analysis-force-field-map-illustration',o)
# example canvas panel
o=f'<path d="M60 40 H1140" {st(4,GR)}/>'
for k,(y,n) in enumerate(((120,5),(230,3),(340,4),(450,5),(560,3))):
    o+=farrow(60,y,420,46,GA)+dots(90,y+52,n,GA)
for k,(y,n) in enumerate(((130,5),(250,1),(370,3),(490,4),(600,1))):
    o+=farrow(1140,y,780,46,RA)+dots(900,y+52,n,RA)
o+=f'<rect x="530" y="140" width="140" height="90" rx="8" fill="none" stroke="{B}" stroke-width="5"/>'+''.join(f'<rect x="{545+k*42}" y="190" width="30" height="26" rx="4" fill="{BL}"/>' for k in range(3))+f'<rect x="580" y="150" width="40" height="26" rx="4" fill="{B}"/>'
o+=arrow(600,250,600,330,D,7)+hub(600,430,1.2)
o+=f'<rect x="80" y="700" width="{20*16}" height="40" rx="10" fill="{GA}"/><rect x="800" y="700" width="{14*16}" height="40" rx="10" fill="{RA}"/>'
panel('force-field-analysis-force-field-map-example',o)
# stages
stage('force-field-analysis-force-field-map-prepare', farrow(60,90,170,26,GA)+farrow(60,170,170,26,GA)+farrow(340,90,230,26,RA)+farrow(340,170,230,26,RA)+flag(200,130,.5,G))
stage('force-field-analysis-force-field-map-for', person(110,90,1.0,SKIN[0])+''.join(f'<rect x="{180+(k%3)*56}" y="{70+(k//3)*56}" width="46" height="46" rx="4" fill="#b9e3a8"/>' for k in range(6)))
stage('force-field-analysis-force-field-map-against', person(110,90,1.0,SKIN[2])+''.join(f'<rect x="{180+(k%3)*56}" y="{70+(k//3)*56}" width="46" height="46" rx="4" fill="#f4b3a8"/>' for k in range(6)))
stage('force-field-analysis-force-field-map-score', ''.join(dots(140,70+k*50,n,GA if k<2 else RA,11) for k,n in enumerate((5,2,4,1))))
stage('force-field-analysis-force-field-map-cluster', ''.join(f'<rect x="{x}" y="{y}" width="40" height="40" rx="4" fill="#b9e3a8"/>' for x,y in ((70,60),(116,60),(70,106),(230,70),(276,70),(250,120)))+f'<ellipse cx="110" cy="105" rx="80" ry="75" fill="none" stroke="{B}" stroke-width="5" stroke-dasharray="12 8"/><ellipse cx="275" cy="110" rx="80" ry="70" fill="none" stroke="{B}" stroke-width="5" stroke-dasharray="12 8"/>')
stage('force-field-analysis-force-field-map-balance', balance(200,150,.9))
print('ok')
