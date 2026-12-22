import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
D="#1f2d3d"
QC=("#fde0d6","#dbe8f6","#fff1c9","#e9edf2")   # do, schedule, delegate, delete
def flame(x,y,s=1): return f'<path d="M{x} {y-60*s:.0f} C{x+40*s:.0f} {y-20*s:.0f} {x+52*s:.0f} {y+10*s:.0f} {x+38*s:.0f} {y+36*s:.0f} C{x+24*s:.0f} {y+60*s:.0f} {x-24*s:.0f} {y+60*s:.0f} {x-38*s:.0f} {y+36*s:.0f} C{x-52*s:.0f} {y+8*s:.0f} {x-30*s:.0f} {y-14*s:.0f} {x-12*s:.0f} {y-26*s:.0f} C{x-8*s:.0f} {y-10*s:.0f} {x+4*s:.0f} {y-4*s:.0f} {x+6*s:.0f} {y-10*s:.0f} C{x+10*s:.0f} {y-26*s:.0f} {x+6*s:.0f} {y-44*s:.0f} {x} {y-60*s:.0f}Z" fill="{R}"/><path d="M{x} {y+4*s:.0f} C{x+20*s:.0f} {y+20*s:.0f} {x+20*s:.0f} {y+44*s:.0f} {x} {y+46*s:.0f} C{x-20*s:.0f} {y+44*s:.0f} {x-20*s:.0f} {y+22*s:.0f} {x} {y+4*s:.0f}Z" fill="{Y}"/>'
def cal(x,y,s=1):
    o=f'<g filter="url(#sh)"><rect x="{x-60*s:.0f}" y="{y-50*s:.0f}" width="{120*s:.0f}" height="{110*s:.0f}" rx="{10*s:.0f}" fill="#fff"/></g><rect x="{x-60*s:.0f}" y="{y-50*s:.0f}" width="{120*s:.0f}" height="{28*s:.0f}" rx="{10*s:.0f}" fill="{B}"/><rect x="{x-60*s:.0f}" y="{y-34*s:.0f}" width="{120*s:.0f}" height="{12*s:.0f}" fill="{B}"/>'
    for k in range(12):
        cx,cy=x+(-40+(k%4)*27)*s,y+(-4+(k//4)*24)*s
        o+=f'<rect x="{cx-8*s:.0f}" y="{cy-7*s:.0f}" width="{16*s:.0f}" height="{14*s:.0f}" rx="{3*s:.0f}" fill="{B if k==6 else "#c7d3df"}"/>'
    return o
def handoff(x,y,s=1): return person(x-50*s,y-30*s,.8*s,SKIN[0])+arrow(x-14*s,y+6*s,x+20*s,y+6*s,D,7*s)+person(x+52*s,y-30*s,.8*s,SKIN[2])
def bin_(x,y,s=1): return f'<path d="M{x-34*s:.0f} {y-30*s:.0f} L{x-26*s:.0f} {y+46*s:.0f} H{x+26*s:.0f} L{x+34*s:.0f} {y-30*s:.0f}Z" fill="#9aa7b5"/><path d="M{x-46*s:.0f} {y-40*s:.0f} H{x+46*s:.0f} M{x-12*s:.0f} {y-52*s:.0f} H{x+12*s:.0f}" {st(9*s,"#6b7a8c")}/>'+''.join(f'<path d="M{x+d*s:.0f} {y-16*s:.0f} V{y+32*s:.0f}" {st(5*s,"#fff")}/>' for d in (-14,0,14))
ICON=(flame,cal,handoff,bin_)
def matrix(x,y,w,h,s=1,icons=True,notes=None):
    o=''
    for k in range(4):
        qx,qy=x+(k%2)*w/2,y+(k//2)*h/2
        o+=f'<rect x="{qx+6:.0f}" y="{qy+6:.0f}" width="{w/2-12:.0f}" height="{h/2-12:.0f}" rx="{14*s:.0f}" fill="{QC[k]}"/>'
        if icons: o+=ICON[k](qx+w/4,qy+h/4,s)
    return o

o=matrix(480,180,640,640,1.25)
header('eisenhower-box-or-urgent-important-matrix-illustration',o)

# panel: brain dump sorted into the matrix
def note_(x,y,c,r=0,icon=''): return f'<g transform="rotate({r} {x+45} {y+45})"><g filter="url(#sh)"><rect x="{x}" y="{y}" width="90" height="90" rx="4" fill="{c}"/></g>{icon}</g>'
def bug(x,y): return f'<ellipse cx="{x}" cy="{y+4}" rx="18" ry="24" fill="{D}"/><circle cx="{x}" cy="{y-24}" r="11" fill="{D}"/>'+''.join(f'<path d="M{x-16} {y+d} L{x-32} {y+d-6} M{x+16} {y+d} L{x+32} {y+d-6}" {st(5,D)}/>' for d in (-6,6,18))
def mapi(x,y): return f'<path d="M{x-30} {y-22} L{x-10} {y-30} L{x+10} {y-22} L{x+30} {y-30} V{y+24} L{x+10} {y+32} L{x-10} {y+24} L{x-30} {y+32}Z" fill="#fff" stroke="{D}" stroke-width="5" stroke-linejoin="round"/><path d="M{x-10} {y-30} V{y+24} M{x+10} {y-22} V{y+32}" {st(4,D)}/>'
def env(x,y): return f'<rect x="{x-30}" y="{y-20}" width="60" height="42" rx="4" fill="#fff" stroke="{D}" stroke-width="5"/><path d="M{x-28} {y-18} L{x} {y+4} L{x+28} {y-18}" fill="none" stroke="{D}" stroke-width="5" stroke-linejoin="round"/>'
def ph(x,y): return f'<rect x="{x-18}" y="{y-30}" width="36" height="62" rx="7" fill="{D}"/><rect x="{x-12}" y="{y-22}" width="24" height="40" rx="3" fill="#9ec9f0"/>'
o=''
# brain dump pile on the left
pile=((60,180,Y,-8,bug(105,225)),(150,230,Y,6,mapi(195,275)),(70,330,Y,4,env(115,375)),(160,400,Y,-5,ph(205,445)))
for x,y,c,r,i in pile: o+=note_(x,y,c,r,i)
o+=arrow(300,400,400,400,R,10)
o+=matrix(430,100,720,600,.7,icons=False)
for k,ic in enumerate((bug,mapi,env,ph)):
    qx,qy=430+(k%2)*360,100+(k//2)*300
    o+=note_(qx+135,qy+105,Y,(k*5)%9-4,ic(qx+180,qy+150))
    o+=ICON[k](qx+300,qy+60,.45)
panel('eisenhower-box-or-urgent-important-matrix-example',o)

# stages
S='eisenhower-box-or-urgent-important-matrix-'
stage(S+'list', ''.join(note_(110+(k%3)*65,50+(k//3)*75,Y,(k*7)%11-5) .replace('width="90" height="90"','width="56" height="56"') for k in range(6)))
stage(S+'draw', matrix(120,35,190,190,.4,icons=False)+marker(330,220,.7,-25))
stage(S+'ask', ptimer(130,140,58,.35,R)+f'<circle cx="275" cy="140" r="60" fill="#fff" stroke="{B}" stroke-width="10"/><circle cx="275" cy="140" r="34" fill="none" stroke="{B}" stroke-width="10"/><circle cx="275" cy="140" r="10" fill="{R}"/>')
stage(S+'act', matrix(110,20,220,220,.42))
print('ok')
