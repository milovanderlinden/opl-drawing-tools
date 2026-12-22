import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
CA,CB=G,BL
def page(x,y,w,h,btn,hero):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{10*w/200:.0f}" fill="#fff"/></g><rect x="{x}" y="{y}" width="{w}" height="{h*.1:.0f}" rx="{8*w/200:.0f}" fill="#c7d3df"/>'
    cx,cy,r=x+w*.5,y+h*.36,h*.16
    o+=(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="{OR}"/>' if hero==0 else f'<path d="M{cx-r*1.1:.0f} {cy+r:.0f} L{cx:.0f} {cy-r:.0f} L{cx+r*1.1:.0f} {cy+r:.0f}Z" fill="{P}"/>')
    o+=f'<rect x="{x+w*.15:.0f}" y="{y+h*.6:.0f}" width="{w*.7:.0f}" height="{h*.05:.0f}" rx="3" fill="#dde4ec"/>'
    bx,by,bw,bh=x+w*.25,y+h*.74,w*.5,h*.13
    o+=f'<rect x="{bx:.0f}" y="{by:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="{bh/2 if btn else 5:.0f}" fill="{CB if btn else CA}"/>'
    return o
def grid(x,y,w,h,gap,dim=()):
    o=''
    for i in range(2):
        for j in range(2):
            p=page(x+j*(w+gap),y+i*(h+gap),w,h,j,i)
            o+=(f'<g opacity=".25">{p}</g>' if (i,j) in dim else p)
    return o
def crowd(x,y,s=1):
    return ''.join(person(x+(k%3)*44*s-44*s,y+(k//3)*60*s,.55*s,[SKIN[0],SKIN[2],SKIN[1],SKIN[3],SKIN[2],SKIN[0]][k]) for k in range(6))
def bars(x,y,hs,s=1):
    cs=[CA,CB,CA,CB]
    o=f'<path d="M{x-10*s:.0f} {y} H{x+(len(hs)*50+10)*s:.0f}" {st(5*s,B)}/>'
    for k,hh in enumerate(hs): o+=f'<rect x="{x+k*50*s+4*s:.0f}" y="{y-hh*s:.0f}" width="{40*s:.0f}" height="{hh*s:.0f}" rx="{5*s:.0f}" fill="{cs[k]}"/>'
    return o
# header
o=crowd(500,450,1.0)
for yy in (330,430,560,660): o+=f'<path d="M565 490 Q600 {yy} 630 {yy}" {st(6,B)}/>'
o+=grid(640,250,150,200,30)
o+=bars(1000,680,[70,120,95,230],.7)+ok(1123,505,20)
header('multivariate-testing-illustration',safe(o,1.0,820,480))
# stages
s1=page(60,50,120,160,0,0)+f'<circle cx="120" cy="108" r="40" fill="none" stroke="{R}" stroke-width="5" stroke-dasharray="10 7"/><circle cx="120" cy="190" r="28" fill="none" stroke="{R}" stroke-width="5" stroke-dasharray="10 7"/>'+f'<circle cx="250" cy="90" r="22" fill="{OR}"/><path d="M290 112 L314 70 L338 112Z" fill="{P}"/><rect x="226" y="160" width="50" height="24" rx="5" fill="{CA}"/><rect x="290" y="160" width="50" height="24" rx="12" fill="{CB}"/>'
s2=grid(110,20,80,105,14)
s3=crowd(100,100,.8)+''.join(f'<path d="M160 140 Q200 {yy} 240 {yy}" {st(5,B)}/>' for yy in (50,105,160,215))+''.join(f'<rect x="250" y="{yy-18}" width="60" height="36" rx="6" fill="#fff" stroke="#c7d3df" stroke-width="4"/>' for yy in (50,105,160,215))
s4=bars(110,210,[60,100,80,170],1.0)+f'<path d="M130 140 L330 40" stroke="{R}" stroke-width="5" stroke-dasharray="10 8"/>'
s5=page(130,30,140,190,1,1)+ok(290,50,28)
for n,b in (('factors',s1),('combine',s2),('split',s3),('analyse',s4),('best',s5)): stage('multivariate-testing-'+n,b)
# panel: full vs fractional
o=grid(110,150,170,230,30)+grid(720,150,170,230,30,dim=((0,1),(1,0)))
o+=f'<path d="M600 130 V700" stroke="#c7d3df" stroke-width="6" stroke-dasharray="14 12"/>'
o+=''.join(ok(x,y,20) for x,y in ((270,170),(470,170),(270,430),(470,430),(880,170),(1080,430)))
panel('multivariate-testing-factorial',o)
print('ok')
