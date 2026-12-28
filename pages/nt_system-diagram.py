import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def arr(x1,y,x2,c=B,w=7): return f'<path d="M{x1} {y} H{x2}" {st(w,c)}/><path d="M{x2-16} {y-12} L{x2+2} {y} L{x2-16} {y+12}" {st(w,c)}/>'
def target(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{R}" stroke-width="{r*.16:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.55:.0f}" fill="none" stroke="{R}" stroke-width="{r*.16:.0f}"/><circle cx="{x}" cy="{y}" r="{r*.2:.0f}" fill="{R}"/>'
def system(x,y,w,h,s=1,parts=('in','out','sub','loop','purpose'),hl=None):
    o=''
    def H(k,body): return f'<g opacity="{1 if hl in (None,k) else .25}">{body}</g>'
    o+=H('boundary',f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{14*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{8*s:.0f}" filter="url(#sh)"/>')
    if 'sub' in parts:
        o+=H('sub',''.join(f'<rect x="{x+w*(.12+(k%2)*.44):.0f}" y="{y+h*(.14+(k//2)*.42):.0f}" width="{w*.32:.0f}" height="{h*.3:.0f}" rx="{8*s:.0f}" fill="{[BL,LG,Y,PK][k]}"/>' for k in range(4))+gear(x+w*.28,y+h*.29,int(20*s),"#fff")+gear(x+w*.72,y+h*.71,int(20*s),"#fff"))
    if 'in' in parts:
        o+=H('in',''.join(arr(x-110*s,y+h*(.2+k*.3),x-14*s,G,7*s) for k in range(3)))
    if 'out' in parts:
        o+=H('out',''.join(arr(x+w+14*s,y+h*(.3+k*.4),x+w+110*s,BL,8*s) for k in range(2)))
    if 'loop' in parts:
        o+=H('loop',f'<path d="M{x+w*.85:.0f} {y+h+20*s:.0f} C{x+w*.8:.0f} {y+h+110*s:.0f} {x+w*.2:.0f} {y+h+110*s:.0f} {x+w*.15:.0f} {y+h+24*s:.0f}" {st(8*s,P)}/><path d="M{x+w*.15-16*s:.0f} {y+h+44*s:.0f} L{x+w*.15:.0f} {y+h+22*s:.0f} L{x+w*.15+18*s:.0f} {y+h+42*s:.0f}" {st(8*s,P)}/>')
    if 'purpose' in parts:
        o+=H('purpose',target(x+w/2,y-70*s,48*s))
    return o
o=system(600,330,400,280,1.3)
header('system-diagram-illustration',safe(o,0.9,800,490))
sc=.62
for n in ('boundary','purpose','in','out','sub','loop'):
    stage('system-diagram-'+n,f'<g transform="translate(0,0)">'+system(125,88,150,88,sc,hl=n)+'</g>')
print('ok')

# The two example system diagrams, with their words (allowed_text), in vector (2026-12-28): the purpose above the
# system boundary with its parts, inputs on the left, outputs on the right, and the feedback loop underneath.
def sbox(x0,y0,x1,y1,lines,fs=13):
    return f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="4" fill="#fff" stroke="{B}" stroke-width="2"/>'+allowed_lines((x0+x1)/2,(y0+y1)/2,lines,fs,B,lh=1.45)
# The train ticket machine.
o=allowed_text(400,52,"Purpose: to sell train tickets to travellers",15,B)
o+=f'<rect x="200" y="75" width="398" height="298" rx="6" fill="#eef1f5" stroke="{B}" stroke-width="2.5"/>'+allowed_text(400,94,"System Boundary",13,B)
o+=sbox(249,124,349,174,["Video display"])+sbox(449,124,548,224,["Coin","processor","(slot and","storage)"])+sbox(249,274,349,324,["Ticket printer"])+sbox(449,274,548,324,["Keyboard"])
for k,l in enumerate(("Coins","Paper notes","Electricity","Rolls of ticket paper","Train schedule data")):
    o+=allowed_text(99,114+k*50,l,13,B)+arrow(25,124+k*50,170,124+k*50,B,2)
for k,l in enumerate(("Tickets","Receipts","Info on train schedules")):
    o+=allowed_text(698,114+k*50,l,13,B)+arrow(624,124+k*50,769,124+k*50,B,2)
o+=curve("M574 386 C574 480 226 480 226 392",B,2)+allowed_text(400,406,"Feedback loop: ticket paper and ink",13,B)+allowed_text(400,430,"monitoring",13,B)
panel('system-diagram-ticket-machine-example',f'<g transform="scale(2)">{o}</g>',1600,970)
# The interactive virtual world.
o=allowed_text(420,26,"Purpose: deliver an immersive experience of an interactive world",16,B)
o+=f'<rect x="244" y="60" width="360" height="275" rx="6" fill="#eef1f5" stroke="{B}" stroke-width="2.5"/>'
o+=sbox(261,78,345,317,["Computer"],10)+f'<rect x="380" y="78" width="87" height="239" rx="4" fill="#fff" stroke="{B}" stroke-width="2"/>'
o+=allowed_lines(423,140,["Graphics","Engine"],10,B,lh=1.4)+allowed_lines(423,262,["Scenario","Logic"],10,B,lh=1.4)
o+=sbox(500,78,586,317,["Audio/Visual","Output","Device","(Headset)"],9.5)
o+=arrow(345,197,497,197,B,1.6)
for k,(l,y) in enumerate(zip(("Keyboard","Mouse","Joypad","Kinect-style devices","Camera feed","Human voice","Custom treadmill","Networked peer data"),(75,109,143,178,212,246,280,316))):
    o+=allowed_text(158,y+4,l,11.5,B,False,"end")+arrow(166,y,258,y,B,1.6)
for l,y in (("3D/stereoscopic graphics",95),("Audio cues",160),("Network data",231),("Tactile feedback",297)):
    o+=arrow(586,y,672,y,B,1.6)+allowed_text(688,y+4,l,11.5,B,False,"start")
o+=curve("M598 366 Q420 330 250 360",B,1.8)+allowed_text(420,412,"Feedback loop: user-interaction",16,B)
panel('system-diagram-vr-example',f'<g transform="scale(2)">{o}</g>',1720,880)
