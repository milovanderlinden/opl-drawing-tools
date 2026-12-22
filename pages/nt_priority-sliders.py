import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
COLS=[G,PK,BL,OR,"#c3a6e8",Y]
def slider(x,y,w,pos,c,s=1,knob=True):
    o=f'<path d="M{x} {y} H{x+w}" {st(8*s,"#9aa9b8")}/><path d="M{x} {y-14*s:.0f} V{y+14*s:.0f} M{x+w} {y-14*s:.0f} V{y+14*s:.0f}" {st(5*s,"#9aa9b8")}/>'
    o+=f'<circle cx="{x-30*s:.0f}" cy="{y}" r="{12*s:.0f}" fill="{c}"/>'
    if knob: o+=f'<g filter="url(#sh)"><rect x="{x+w*pos-22*s:.0f}" y="{y-22*s:.0f}" width="{44*s:.0f}" height="{44*s:.0f}" rx="{8*s:.0f}" fill="{c}"/></g>'
    return o
# header
o=f'<rect x="440" y="200" width="720" height="520" rx="24" fill="#fff" opacity=".8"/>'
for k,p in enumerate([.75,.3,.9,.15,.55]): o+=slider(560,270+k*100,520,p,COLS[k],1.2)
o+=person(1150,650,1.4,SKIN[2])
header('priority-sliders-illustration',safe(o,1.0,800,500))
# stages
stage('priority-sliders-choose',''.join(note(60+k%3*100,40+k//3*100,80,70,COLS[k]) for k in range(6)))
stage('priority-sliders-explain',''.join(slider(140,50+k*55,220,.5,COLS[k],.7,False) for k in range(4))+person(50,110,.9,SKIN[2])+f'<path d="M80 150 L110 130" {st(7,SKIN[2])}/>')
def silent():
    o=''.join(person(80+k*120,140,.8,SKIN[k]) for k in range(3))
    o+=''.join(note(100+k*120,170,50,44,Y,[-6,4,-3][k]) for k in range(3))
    return o+lock(200,50,.8)
stage('priority-sliders-vote',silent())
def agree():
    o=''
    for k,(pos,spread) in enumerate([(.7,[.5,.65,.85]),(.3,[.15,.3,.45]),(.85,[.75,.9,.95])]):
        y=60+k*70; o+=slider(80,y,280,pos,COLS[k],.8,False)
        o+=''.join(f'<rect x="{80+280*p-8:.0f}" y="{y-26}" width="16" height="14" rx="2" fill="{Y}"/>' for p in spread)
        o+=f'<g filter="url(#sh)"><rect x="{80+280*pos-16:.0f}" y="{y-16}" width="32" height="32" rx="6" fill="{COLS[k]}"/></g>'
    return o
stage('priority-sliders-agree',agree())
# panel: decision making with the top slider
o=f'<rect x="80" y="100" width="560" height="560" rx="24" fill="#f4f7fa"/>'
for k,p in enumerate([.9,.6,.35,.15]): o+=slider(180,190+k*120,400,p,COLS[k],1)
o+=f'<rect x="120" y="150" width="500" height="80" rx="16" fill="none" stroke="{R}" stroke-width="6" stroke-dasharray="14 10"/>'
o+=f'<path d="M640 190 H720" {st(6,R)}/>'
for j,(good) in enumerate((True,False)):
    y=230+j*260
    o+=card(760,y-110,320,220)+''.join(f'<rect x="790" y="{y-80+k*30}" width="{[170,120,150][k]}" height="12" rx="6" fill="#c7d3df"/>' for k in range(3))
    o+=f'<circle cx="790" cy="{y+60}" r="12" fill="{COLS[0]}"/>'
    o+=(ok(1020,y+40,40) if good else bad(1020,y+40,40))
panel('priority-sliders-decision',o)
print('ok')
