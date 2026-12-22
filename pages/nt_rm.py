import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import math
SC={'in':('#e3f3dc',G),'st':('#fdf0c8',Y),'out':('#eef0f3','#9aa7b5')}
def card(x,y,w,h,k,s=1,flag=False,crit=False):
    f,c=SC[k]
    dash='' if k=='in' else f' stroke-dasharray="{10*s:.0f} {7*s:.0f}"'
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{8*s:.0f}" fill="{f}" stroke="{R if crit else "#c3ccd6"}" stroke-width="{(5 if crit else 3)*s:.0f}"{dash} filter="url(#sh)"/>'
    o+=f'<rect x="{x}" y="{y}" width="{8*s:.0f}" height="{h}" rx="{3*s:.0f}" fill="{c}"/>'
    o+=''.join(f'<rect x="{x+22*s:.0f}" y="{y+h*(.25+j*.22):.0f}" width="{(w-50*s)*[.8,.6,.4][j]:.0f}" height="{9*s:.0f}" rx="{4*s:.0f}" fill="#b7c2ce"/>' for j in range(3))
    if flag: o+=f'<circle cx="{x+w-20*s:.0f}" cy="{y+h-20*s:.0f}" r="{10*s:.0f}" fill="{R}"/>'
    return o
def line(pts,kind,s=1,c=B):
    d='M'+' L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)
    da={'hard':'','soft':f' stroke-dasharray="{3*s:.0f} {8*s:.0f}" stroke-linecap="round"','par':f' stroke-dasharray="{16*s:.0f} {10*s:.0f}"'}[kind]
    col={'hard':B,'soft':BL,'par':'#9aa7b5'}[kind]
    (x1,y1),(x2,y2)=pts[-2],pts[-1]; a=math.atan2(y2-y1,x2-x1)
    o=f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{6*s:.0f}"{da}/>'
    o+=f'<path d="M{x2-20*s*math.cos(a-.45):.0f} {y2-20*s*math.sin(a-.45):.0f} L{x2} {y2} L{x2-20*s*math.cos(a+.45):.0f} {y2-20*s*math.sin(a+.45):.0f}Z" fill="{col}"/>'
    return o
def rmap(ox,oy,s=1):
    W,H=200*s,110*s
    P={'a':(ox,oy),'b':(ox+330*s,oy),'c':(ox,oy+220*s),'d':(ox+330*s,oy+220*s),'e':(ox+660*s,oy+220*s),'f':(ox+330*s,oy+440*s),'g':(ox+660*s,oy+440*s)}
    K={'a':'in','b':'in','c':'in','d':'in','e':'st','f':'st','g':'out'}
    o=''
    cx=lambda k:P[k][0]+W/2; cy=lambda k:P[k][1]+H/2
    o+=line([(P['a'][0]+W,cy('a')),(P['b'][0],cy('b'))],'par',s)
    o+=line([(cx('a'),P['a'][1]+H),(cx('c'),P['c'][1])],'hard',s)
    o+=line([(P['c'][0]+W,cy('c')),(P['d'][0],cy('d'))],'hard',s)
    o+=line([(cx('b'),P['b'][1]+H),(cx('d'),P['d'][1])],'hard',s)
    o+=line([(P['d'][0]+W,cy('d')),(P['e'][0],cy('e'))],'soft',s)
    o+=line([(cx('d'),P['d'][1]+H),(cx('f'),P['f'][1])],'hard',s)
    o+=line([(P['f'][0]+W,cy('f')),(P['g'][0],cy('g'))],'par',s)
    for k,(x,y) in P.items(): o+=card(x,y,W,H,K[k],s,flag=(k in 'eg'),crit=(k=='d'))
    return o
header('reliance-mapping-illustration',rmap(422,258,.88))
panel('reliance-mapping-dependencies',''.join(
    card(120,100+r*230,240,130,'in',1.1)+line([(400,165+r*230),(760,165+r*230)],kind,1.3)+card(800,100+r*230,240,130,['in','st','in'][r] if False else 'in',1.1)
    for r,kind in enumerate(('hard','soft','par'))))
stage('reliance-mapping-items',''.join(card(70+(k%3)*95,50+(k//3)*90,80,62,'out',.5) for k in range(6)))
stage('reliance-mapping-scope',card(60,70,85,110,'in',.6)+card(158,70,85,110,'st',.6)+card(256,70,85,110,'out',.6))
stage('reliance-mapping-lines',line([(80,60),(320,60)],'hard',1)+line([(80,130),(320,130)],'soft',1)+line([(80,200),(320,200)],'par',1))
bn=card(250,90,110,70,'in',.6,crit=True)
bn+=''.join(card(40,30+k*75,100,55,'in',.5) for k in range(3))
bn+=''.join(line([(140,58+k*75),(248,125)],'hard',.6) for k in range(3))
stage('reliance-mapping-bottleneck',bn)
print('ok')
