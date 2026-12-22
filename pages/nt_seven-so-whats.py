import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def bulb(x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{40*s:.0f}" fill="{Y}"/><path d="M{x-18*s:.0f} {y+30*s:.0f} V{y+52*s:.0f} H{x+18*s:.0f} V{y+30*s:.0f}" fill="#c7d3df"/><path d="M{x-16*s:.0f} {y+60*s:.0f} H{x+16*s:.0f}" {st(6*s,"#9aa9b8")}/><path d="M{x-10*s:.0f} {y+10*s:.0f} L{x} {y-10*s:.0f} L{x+10*s:.0f} {y+10*s:.0f}" {st(4*s,OR)}/>'
def cascade(x,y,n,dx,dy,w,h,s=1,answers=True):
    cols=[R,"#ef7a3a",OR,"#f4a64a","#f2b84a","#e9c44a",Y]
    o=''
    for k in range(n):
        cx=x+k*dx; cy=y+k*dy
        if k: o+=f'<path d="M{cx-dx+14*s:.0f} {cy-dy+h:.0f} V{cy+h/2:.0f} H{cx:.0f}" {st(4*s,B)}/>'
        o+=f'<rect x="{cx:.0f}" y="{cy:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{8*s:.0f}" fill="{cols[k%7]}"/>'+qmark(cx+w/2,cy+h*.62,.32*s*h/50,"#fff")
        if answers: o+=f'<rect x="{cx+w+12*s:.0f}" y="{cy:.0f}" width="{w*1.6:.0f}" height="{h:.0f}" rx="{8*s:.0f}" fill="#fff"/><rect x="{cx+w+28*s:.0f}" y="{cy+h/2-5*s:.0f}" width="{w*1.0:.0f}" height="{10*s:.0f}" rx="5" fill="#c7d3df"/>'
    return o
o=bulb(520,260,2.0)+cascade(620,260,7,72,76,120,62,1.2,False)
header('seven-so-whats-illustration',safe(o,1.0,810,500))
o=f'<rect x="80" y="40" width="1040" height="70" rx="14" fill="{G}"/>'+bulb(140,75,.6)+f'<rect x="200" y="68" width="400" height="14" rx="7" fill="#fff" opacity=".7"/>'
o+=cascade(100,140,7,70,86,140,68,1.3,True)
panel('seven-so-whats-cascade',o)
stage('seven-so-whats-idea',bulb(200,110,1.5))
stage('seven-so-whats-ask',bulb(100,100,.9)+f'<path d="M150 110 H200" {st(6,B)}/><path d="M188 98 L202 110 L188 122" {st(6,B)}/>'+speech(280,100,1.4,OR,OR)+qmark(280,104,.5,"#fff"))
stage('seven-so-whats-repeat',cascade(60,20,7,36,30,60,26,.5,False)+''.join(f'<circle cx="{330}" cy="{50+k*26}" r="0"/>' for k in range(0)))
print('ok')
