import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
CA,CB=G,BL
def page(x,y,w,h,c,shape=0):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#fff"/></g><rect x="{x}" y="{y}" width="{w}" height="{h*.14:.0f}" rx="12" fill="#c7d3df"/><rect x="{x}" y="{y+h*.08:.0f}" width="{w}" height="{h*.06:.0f}" fill="#c7d3df"/>'
    o+=''.join(f'<rect x="{x+w*.1:.0f}" y="{y+h*(.26+k*.12):.0f}" width="{w*[.7,.55,.62][k]:.0f}" height="{h*.06:.0f}" rx="4" fill="#dde4ec"/>' for k in range(3))
    bx,by,bw,bh=x+w*.25,y+h*.7,w*.5,h*.16
    o+=f'<rect x="{bx:.0f}" y="{by:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="{bh/2 if shape else 6:.0f}" fill="{c}"/>'
    return o
def bars(x,y,hA,hB,s=1):
    return f'<path d="M{x-10*s:.0f} {y} H{x+130*s:.0f}" {st(5*s,B)}/><rect x="{x+10*s:.0f}" y="{y-hA*s:.0f}" width="{44*s:.0f}" height="{hA*s:.0f}" rx="{5*s:.0f}" fill="{CA}"/><rect x="{x+70*s:.0f}" y="{y-hB*s:.0f}" width="{44*s:.0f}" height="{hB*s:.0f}" rx="{5*s:.0f}" fill="{CB}"/>'
def crowd(x,y,s=1):
    return ''.join(person(x+(k%3)*44*s-44*s,y+(k//3)*60*s,.55*s,[SKIN[0],SKIN[2],SKIN[1],SKIN[3],SKIN[2],SKIN[0]][k]) for k in range(6))
# header
o=crowd(520,440,1.3)
o+=f'<path d="M600 480 Q680 480 700 360" {st(8,B)}/><path d="M600 520 Q680 520 700 640" {st(8,B)}/>'
o+=page(720,220,220,190,CA,0)+page(720,560,220,190,CB,1)
o+=f'<path d="M960 315 H1010" {st(6,B)}/><path d="M960 655 H1010" {st(6,B)}/>'
o+=bars(1030,560,90,210,1.0)+ok(1112,320,24)
header('split-testing-illustration',safe(o,1.0,800,480))
# stages
s1=page(70,50,120,150,CA,0)+page(210,50,120,150,CB,1)
s2=crowd(90,90,.8)+f'<path d="M150 130 Q200 130 220 80" {st(6,B)}/><path d="M150 150 Q200 150 220 200" {st(6,B)}/>'+f'<circle cx="250" cy="70" r="26" fill="{CA}"/><circle cx="250" cy="200" r="26" fill="{CB}"/>'
s3=page(50,60,110,140,CA,0)+ptimer(200,130,50,.4)+page(250,60,110,140,CB,1)
s4=bars(130,200,70,140,1.1)
s5=page(110,40,150,185,CB,1)+ok(280,60,30)+f'<g opacity=".35">'+page(40,90,90,110,CA,0)+'</g>'
s6=rocket(160,130,1.0,G)+f'<path d="M260 70 A70 70 0 1 1 250 200" {st(8,B)}/><path d="M236 186 L252 202 L232 218" {st(8,B)}/>'
for n,b in (('variants',s1),('split',s2),('run',s3),('measure',s4),('choose',s5),('repeat',s6)): stage('split-testing-'+n,b)
# panel: one change only
o=page(130,140,380,440,CA,0)+page(690,140,380,440,CB,1)
o+=f'<circle cx="320" cy="470" r="110" fill="none" stroke="{R}" stroke-width="7" stroke-dasharray="16 12"/><circle cx="880" cy="470" r="110" fill="none" stroke="{R}" stroke-width="7" stroke-dasharray="16 12"/>'
o+=f'<path d="M560 360 H640" {st(8,B)}/><path d="M560 390 H640" {st(8,B)}/>'
o+=f'<path d="M560 470 L640 470 M600 430 L600 510" {st(0,B)}/>'
o+=f'<path d="M568 448 L632 492 M632 448 L568 492" {st(8,R)}/>'
o+=f'<path d="M930 560 l0 70 l18 -16 l14 28 l12 -6 l-14 -28 l24 -2 Z" fill="{B}" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>'
panel('split-testing-one-change',o)
print('ok')
