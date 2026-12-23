import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#2b3a4a"; CC=("#f5b800","#ec6624","#d6334a","#e8577a","#7c4dff","#1f6fd1","#3bb3c3","#2f9e44","#9bd37a","#8d6e63")
def mcard(x,y,k,s=1):
    c=CC[k%10]; o=f'<g filter="url(#sh)"><rect x="{x-34*s:.0f}" y="{y-46*s:.0f}" width="{68*s:.0f}" height="{92*s:.0f}" rx="{8*s:.0f}" fill="#fff"/></g><rect x="{x-34*s:.0f}" y="{y-46*s:.0f}" width="{68*s:.0f}" height="{16*s:.0f}" rx="{6*s:.0f}" fill="{c}"/>'
    shapes=[f'<circle cx="{x}" cy="{y+6*s:.0f}" r="{18*s:.0f}" fill="{c}"/>',
            f'<path d="M{x} {y-16*s:.0f} L{x+20*s:.0f} {y+24*s:.0f} H{x-20*s:.0f}Z" fill="{c}"/>',
            f'<rect x="{x-18*s:.0f}" y="{y-12*s:.0f}" width="{36*s:.0f}" height="{36*s:.0f}" rx="{4*s:.0f}" fill="{c}"/>',
            f'<path d="M{x} {y+26*s:.0f} C{x-30*s:.0f} {y+4*s:.0f} {x-18*s:.0f} {y-18*s:.0f} {x} {y-4*s:.0f} C{x+18*s:.0f} {y-18*s:.0f} {x+30*s:.0f} {y+4*s:.0f} {x} {y+26*s:.0f}Z" fill="{c}"/>',
            f'<path d="M{x-20*s:.0f} {y+20*s:.0f} V{y-4*s:.0f} L{x} {y-18*s:.0f} L{x+20*s:.0f} {y-4*s:.0f} V{y+20*s:.0f}Z" fill="{c}"/>']
    return o+shapes[k%5]
# header: a row of motivator cards, ordered by importance; some moved up, some down
off=(0,-110,0,100,-90,0,90,0)
o=f'<path d="M430 520 H1130" {st(4,"#c7d3df")}/>'
for k in range(8):
    x=480+k*88; y=520+off[k]
    o+=mcard(x,y,k,1.1)
    if off[k]<0: o+=f'<path d="M{x} {y+58} V{518}" {st(4,G)} stroke-dasharray="6 6"/>'
    if off[k]>0: o+=f'<path d="M{x} {y-58} V{522}" {st(4,P)} stroke-dasharray="6 6"/>'
o+=f'<path d="M1180 450 V380" {st(8,G)}/><path d="M1164 396 L1180 374 L1196 396" {st(8,G)}/><path d="M1180 590 V660" {st(8,P)}/><path d="M1164 644 L1180 666 L1196 644" {st(8,P)}/>'
header('moving-motivators-illustration',safe(o,1.0,815,520))
# panel: sort by importance, then move up or down for a change
o=f'<path d="M80 420 H1120" {st(5,D)}/><path d="M1100 404 L1124 420 L1100 436" {st(5,D)}/>'
o+=''.join(f'<circle cx="{110+i*28}" cy="470" r="{6+i*.0:.0f}" fill="#c7d3df"/>' for i in range(0))
for k in range(10):
    d=(0,-160,0,150,-130,0,0,160,0,-130)[k]
    x=140+k*102; y=420+d
    o+=mcard(x,y,k,1.25)
    if d<0: o+=arrow(x,410,x,y+70,G,6)
    if d>0: o+=arrow(x,430,x,y-70,P,6)
o+=f'<g transform="translate(70 150)">'+thumb(0,0,True,1.3,G)+'</g><g transform="translate(70 690)">'+thumb(0,0,False,1.3,P)+'</g>'
o+=''.join(f'<rect x="{1150-16}" y="{410-k*10}" width="0" height="0"/>' for k in range(0))
panel('moving-motivators-board',o)
# stages
stage('moving-motivators-cards', ''.join(mcard(110+k*45,130+(k%2)*10,k,.9) for k in range(6)))
fitstage('moving-motivators-alone', person(110,200,1.0,"#7c4dff")+mcard(230,120,0,.9)+mcard(290,120,3,.9))
stage('moving-motivators-sort', f'<path d="M50 130 H350" {st(4,"#c7d3df")}/>'+''.join(mcard(80+k*60,130,k,.75) for k in range(5))+arrow(300,210,80,210,D,5))
stage('moving-motivators-change', f'<path d="M50 130 H350" {st(4,"#c7d3df")}/>'+mcard(110,70,1,.75)+mcard(200,130,2,.75)+mcard(290,190,3,.75)+arrow(110,150,110,120,G,5))
fitstage('moving-motivators-share', group(140,185,B,.9)+speech(245,95,1.5,"#fff",B)+mcard(225,86,4,.42)+mcard(265,86,1,.42))
print('ok')
