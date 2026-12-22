import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def smile(x,y,r,c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x-r*.33:.0f}" cy="{y-r*.2:.0f}" r="{r*.1:.0f}" fill="{B}"/><circle cx="{x+r*.33:.0f}" cy="{y-r*.2:.0f}" r="{r*.1:.0f}" fill="{B}"/><path d="M{x-r*.45:.0f} {y+r*.2:.0f} Q{x} {y+r*.65:.0f} {x+r*.45:.0f} {y+r*.2:.0f}" {st(max(2,r*.1),B)}/>'
def cube(x,y,s,c=BL):
    d=14*s; w=56*s
    return f'<path d="M{x} {y} l{d:.0f} {-d:.0f} h{w:.0f} l{-d:.0f} {d:.0f}Z" fill="#cfe8f7" stroke="{B}" stroke-width="{3*s:.0f}"/><path d="M{x+w:.0f} {y} l{d:.0f} {-d:.0f} v{w*.8:.0f} l{-d:.0f} {d:.0f}Z" fill="#6fb4dd" stroke="{B}" stroke-width="{3*s:.0f}"/><rect x="{x}" y="{y}" width="{w:.0f}" height="{w*.8:.0f}" fill="{c}" stroke="{B}" stroke-width="{3*s:.0f}"/>'
def bigpic(x,y,w,h,s=1,step=6):
    o=''
    # platform frame in red tape
    o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{R}" stroke-width="{12*s:.0f}"/>'
    if step>=2:
        o+=f'<rect x="{x+w*.2:.0f}" y="{y+h*.06:.0f}" width="{w*.5:.0f}" height="{h*.88:.0f}" fill="none" stroke="{B}" stroke-width="{7*s:.0f}"/>'
        o+=f'<rect x="{x+w*.74:.0f}" y="{y+h*.06:.0f}" width="{w*.22:.0f}" height="{h*.4:.0f}" fill="none" stroke="#9b59b6" stroke-width="{7*s:.0f}"/><rect x="{x+w*.74:.0f}" y="{y+h*.52:.0f}" width="{w*.22:.0f}" height="{h*.42:.0f}" fill="none" stroke={chr(34)}{G}{chr(34)} stroke-width="{7*s:.0f}"/>'
    if step>=3:
        lx=x-w*.2
        o+=f'<rect x="{lx:.0f}" y="{y+h*.2:.0f}" width="{w*.15:.0f}" height="{h*.6:.0f}" fill="#fff" stroke="{Y}" stroke-width="{7*s:.0f}"/>'
        o+=''.join(f'<circle cx="{lx+w*.075:.0f}" cy="{y+h*(.32+k*.18):.0f}" r="{h*.06:.0f}" fill="{[G,BL,P][k]}"/>' for k in range(3))
    if step>=4:
        for k in range(4): o+=gear(x+w*(.27+k*.12),y+h*.2,int(h*.07),[B,P,G,R][k],8,'#fff')
    if step>=5:
        for row in range(2):
            yy=y+h*(.5+row*.25)
            o+=f'<path d="M{x+w*.24:.0f} {yy:.0f} H{x+w*.74:.0f}" {st(5*s,"#9aa7b5")}/>'
            for k in range(4): o+=note(x+w*(.23+k*.12),yy-h*.06,w*.08,h*.12,[Y,PK][row],(-3,2,-2,3)[k],0)
            o+=arrow(int(x+w*.66),int(yy),int(x+w*.76),int(y+h*(.26 if row==0 else .73)),B,int(5*s))
        o+=cube(x+w*.79,y+h*.26,s*.9,BL)+cube(x+w*.79,y+h*.73,s*.9,LG)
    if step>=6:
        o+=smile(x+w*1.1,y+h*.5,h*.1,Y)+arrow(int(x+w*.99),int(y+h*.5),int(x+w*1.04),int(y+h*.5),G,int(6*s))
    return o
o=bigpic(560,250,520,360,1.0)
header('the-big-picture-illustration',safe(o,1.15,800,450))
panel('the-big-picture-layout',bigpic(240,140,720,520,1.4))
for k,n in enumerate(['frame','segments','local','tooling','pipeline']):
    stage('the-big-picture-'+n,bigpic(120,40,220,170,.45,k+2 if k else 1))
print('ok')
