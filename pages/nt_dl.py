import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
o=f'<path d="M800 260 L590 760 H1010Z" fill="#fff6d6" opacity=".95"/><g filter="url(#sh)"><path d="M755 210 H845 L870 265 H730Z" fill="{B}"/></g>'
for k,(x,y) in enumerate([(480,560),(520,680),(1080,560),(1120,680),(450,800),(1150,800)]): o+=person(x,y,1.2,"#9aa7b5" if k%2 else "#b8c4d0")
for k,(x,y) in enumerate([(700,640),(800,610),(900,640)]): o+=person(x,y,1.3,[R,BL,G][k])
o+=window(680,390,240,160)
header('dark-launches-illustration',o)
def bird(x,y,s=1): return f'<ellipse cx="{x}" cy="{y}" rx="{55*s:.0f}" ry="{40*s:.0f}" fill="{Y}"/><circle cx="{x+43*s:.0f}" cy="{y-35*s:.0f}" r="{26*s:.0f}" fill="{Y}"/><circle cx="{x+51*s:.0f}" cy="{y-40*s:.0f}" r="{5*s:.0f}" fill="{B}"/><path d="M{x+67*s:.0f} {y-33*s:.0f} L{x+87*s:.0f} {y-27*s:.0f} L{x+67*s:.0f} {y-21*s:.0f}Z" fill="{R}"/><path d="M{x-47*s:.0f} {y-5*s:.0f} Q{x-12*s:.0f} {y-35*s:.0f} {x+13*s:.0f} {y}" fill="none" stroke="#d9a400" stroke-width="{6*s:.0f}"/>'
# feature flag
o=window(40,290,300,210)
for k,on in enumerate((True,False,False)):
    y=180+k*220
    o+=arrow(360,395,500,y,G if on else "#c7d3df",10)+toggle(590,y,on,2.0)+arrow(700,y,860,y,G if on else "#c7d3df",10)+group(990,y-20,G if on else "#b8c4d0",1.5)
panel('dark-launches-feature-flag',o)
# decide
o=window(40,300,260,190)+arrow(320,395,380,395,"#9aa7b5",10)
o+=card(400,290,300,210)+spark(430,320,240,80,[.3,.4,.35,.6,.55,.8],G)+''.join(f'<rect x="{435+k*85}" y="430" width="65" height="45" rx="6" fill="{c}"/>' for k,c in enumerate((Y,PK,BL)))
for k,(c,ic) in enumerate(((G,ok(0,0,40)),(Y,f'<path d="M24 -26 A36 36 0 1 0 36 6" {st(10,"#d9a400")}/><path d="M10 -42 L28 -24 L8 -10" {st(10,"#d9a400")}/>'),(P,bad(0,0,40)))):
    y=150+k*245
    o+=arrow(720,395,820,y,"#9aa7b5",9)+icard(840,y-90,320,180,None,f'<rect x="840" y="{y-90}" width="18" height="180" rx="9" fill="{c}"/><g transform="translate(1000 {y})">{ic}</g>')
panel('dark-launches-decide',o)
# compare: three cards
o=''
for k,c in enumerate((G,BL,Y)):
    x=40+k*390; o+=icard(x,60,350,680,c)
o+=window(95,150,240,170)+''.join(person(150+j*70,560,1.0,G if j in (1,2) else "#b8c4d0") for j in range(4))
o+=window(450,150,140,120,True)+window(600,200,140,120,True).replace(Y,BL)+''.join(person(540+j*70,560,1.0,R if j<2 else BL) for j in range(4))
o+=bird(990,260,1.4)+server(930,430,190,160)+f'<rect x="1095" y="425" width="34" height="170" rx="8" fill="{Y}"/>'
panel('dark-launches-compare',o)
print('ok')