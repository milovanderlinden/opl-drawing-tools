import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
AQ="#8fdbe8"; RED="#d9483b"
def act(x,y,w=100,h=90,c=AQ): return note(x,y,w,h,c)
def bar(x,y,w,c,h=14): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{c}"/>'
def row(x0,y,n,w,gap,cyc,wait,hot=None,c=AQ):
    o=''
    for k in range(n):
        x=x0+k*(w+gap)
        o+=act(x,y,w,w*.9,c)+bar(x+w/2-cyc[k]/2,y-30,cyc[k],B)
        if k<n-1: o+=bar(x+w+gap/2-wait[k]/2,y+w*.9+22,wait[k],RED if hot==k else "#9aa9b8")
    return o
# header
CY=[30,60,40,70,30,50]; WA=[40,110,30,50,40]
o=f'<path d="M440 300 H1150" {st(6,"#9aa9b8")} stroke-dasharray="16 12"/><path d="M1134 286 L1152 300 L1134 314" {st(6,"#9aa9b8")}/>'
o+=row(440,400,6,100,22,[c*1.2 for c in CY],[w*1.0 for w in WA],hot=1)
o+=f'<rect x="603" y="500" width="140" height="56" rx="14" fill="none" stroke="{RED}" stroke-width="7"/>'
o+=f'<path d="M673 570 V630" {st(7,RED)}/><path d="M656 614 L673 632 L690 614" {st(7,RED)}/>'+mag(673,690,44,B)+group(1000,650,SKIN[2],1.5)
header('rapid-value-stream-mapping-illustration',safe(o,1.0,795,490))
# stages
def tgt(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{R}" stroke-width="6"/><circle cx="{x}" cy="{y}" r="{r*.55:.0f}" fill="none" stroke="{R}" stroke-width="6"/><circle cx="{x}" cy="{y}" r="{r*.18:.0f}" fill="{R}"/>'
stage('rapid-value-stream-mapping-select',''.join(f'<path d="M40 {70+k*60} H{230+0}" {st(10,"#c7d3df" if k!=1 else B)}/>' for k in range(3))+f'<path d="M232 130 H262" {st(10,B)}/><path d="M250 116 L266 130 L250 144" {st(8,B)}/>'+tgt(320,130,46))
stage('rapid-value-stream-mapping-activities',''.join(act(30+k*88,100,70,64) for k in range(4))+f'<path d="M360 60 H60" {st(6,B)}/><path d="M76 46 L58 60 L76 74" {st(6,B)}/>'+flag(352,150,.45,G))
stage('rapid-value-stream-mapping-timing',row(30,130,4,70,22,[30,50,24,44],[24,70,30],hot=1)+ptimer(350,50,26,.3))
stage('rapid-value-stream-mapping-data',''.join(act(30+k*88,90,70,64) for k in range(4))+''.join(f'<circle cx="{50+k*88+dx}" cy="{180}" r="9" fill="{c}"/>' for k,(dx,c) in enumerate(((0,G),(20,RED),(10,OR),(0,BL))))+''.join(f'<path d="M{100+k*88} 122 H{118+k*88}" {st(4,B)}/><path d="M{110+k*88} 114 L{120+k*88} 122 L{110+k*88} 130" {st(4,B)}/>' for k in range(3))+f'<circle cx="160" cy="180" r="9" fill="{RED}"/>')
stage('rapid-value-stream-mapping-constraint',''.join(act(30+k*88,100,70,64) for k in range(4))+f'<rect x="108" y="86" width="94" height="92" rx="10" fill="none" stroke="{RED}" stroke-width="6"/>'+f'<path d="M155 50 V78" {st(6,RED)}/><path d="M144 66 L155 80 L166 66" {st(6,RED)}/>')
# panel: work backward
o=''.join(act(90+k*175,360,140,126) for k in range(6))
o+=f'<path d="M1060 250 H160" {st(8,B)}/><path d="M184 228 L156 250 L184 272" {st(8,B)}/>'+flag(1030,580,.9,G)+f'<path d="M1020 500 Q1040 520 1020 540" {st(0)}/>'
o+=''.join(qmark(160+k*175,610,.8,"#9aa9b8") for k in range(5))
panel('rapid-value-stream-mapping-work-backward',o)
# panel: timing with hotspot
o=row(90,330,6,140,36,[60,110,80,140,60,100],[70,250,50,80,60],hot=1)
o+=f'<rect x="{424-150}" y="{330+126+6}" width="300" height="56" rx="14" fill="none" stroke="{RED}" stroke-width="6"/>'
o+=ptimer(1050,170,60,.3)+f'<path d="M90 650 H1080" {st(8,B)}/><path d="M90 630 V670 M1080 630 V670" {st(8,B)}/>'
panel('rapid-value-stream-mapping-timing-map',o)
print('ok')
