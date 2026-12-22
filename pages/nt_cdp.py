import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
o=person(480,420,1.3,SKIN[0])+person(560,440,1.3,SKIN[2])
o+=arrow(615,480,665,480,"#9aa7b5",10)+icard(680,410,150,140,None,''.join(ok(718+k*38,480,17) for k in range(3)))
o+=arrow(840,480,880,480,"#9aa7b5",10)+f'<circle cx="935" cy="480" r="48" fill="{G}"/>'+gear(935,480,30,"#fff",9,G)
o+=arrow(990,480,1030,480,R,12)+screen(1040,400,150,160)+spark(1062,430,106,90,[.3,.5,.45,.7,.65,.8],G)
o+=f'<path d="M1110 590 Q1100 760 800 760 Q520 760 520 560" {st(9,"#9aa7b5")} stroke-dasharray="4 20"/><path d="M500 585 L520 548 L540 585Z" fill="#9aa7b5"/>'
header('continuous-deployment-illustration',o)
# loop: 5 icon circles
o=''; cx,cy,r=600,400,270
ics=[(R,code(0,0,1.3)),(B,gear(0,0,46,"#fff",9,B)),(G,flask(0,-56,.95,"#fff").replace(f'stroke="{B}"','stroke="#fff"').replace('fill="#fff" stroke','fill="none" stroke')),(B,rocket(0,0,1.2)),("#5d7a99",chart(0,0,1.2))]
pts=[(cx+r*math.cos(math.radians(-90+k*72)),cy+r*math.sin(math.radians(-90+k*72))) for k in range(5)]
for k in range(5):
    (x1,y1),(x2,y2)=pts[k],pts[(k+1)%5]
    a1=math.atan2(y2-y1,x2-x1); sx,sy=x1+130*math.cos(a1),y1+130*math.sin(a1); ex,ey=x2-130*math.cos(a1),y2-130*math.sin(a1)
    mx,my=(sx+ex)/2+(cx-(sx+ex)/2)*-.25,(sy+ey)/2+(cy-(sy+ey)/2)*-.25
    o+=f'<path d="M{sx:.0f} {sy:.0f} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}" {st(14,"#c7d3df")}/>'
    a=math.atan2(ey-my,ex-mx); o+=f'<path d="M{ex+16*math.cos(a):.0f} {ey+16*math.sin(a):.0f} L{ex-20*math.cos(a)+18*math.sin(a):.0f} {ey-20*math.sin(a)-18*math.cos(a):.0f} L{ex-20*math.cos(a)-18*math.sin(a):.0f} {ey-20*math.sin(a)+18*math.cos(a):.0f}Z" fill="#c7d3df"/>'
for (x,y),(c,ic) in zip(pts,ics): o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="100" fill="{c}"/><g transform="translate({x:.0f} {y:.0f})">{ic}</g>'
panel('continuous-deployment-loop',o,1200,800)
# monitoring
o=screen(40,60,1120,680)
for k,(c,v) in enumerate(((BL,[.3,.3,.32,.3,.3,.85,.9,.88,.3,.3,.32,.3]),(P,[.1,.1,.12,.1,.1,.8,.85,.82,.12,.1,.1,.1]))):
    o+=spark(90,120+k*300,780,220,v,c)
o+=f'<path d="M430 100 V700" stroke="{B}" stroke-width="7" stroke-dasharray="18 14"/><path d="M640 100 V700" stroke="{R}" stroke-width="7" stroke-dasharray="18 14"/>'
o+=f'<rect x="900" y="110" width="230" height="590" rx="14" fill="#f3f5f8"/>'+bell(1015,250,1.6,R)+arrow(1015,370,1015,500,R,12)+f'<path d="M985 560 A40 40 0 1 0 1015 530" {st(11,G)}/><path d="M1000 510 L1022 530 L1000 552" {st(11,G)}/>'
panel('continuous-deployment-monitoring',o)
print('ok')