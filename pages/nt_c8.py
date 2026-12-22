import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
o=sheet2(440,330,560,340,7)+marker(930,580,1.3)+ptimer(1080,330,80,.2)
header('crazy-8s-illustration',o)
# minutes: 2 rows of 4 cards, dot colours from orange to green
o=f'<path d="M80 730 H1120" {st(10,"#c7d3df")}/>'
cl=[R,R,Y,Y,Y,G,G,G]
for k in range(8):
    x=70+(k%4)*275; y=60+(k//4)*310
    o+=icard(x,y,240,240,None,sketch(SK[k],x+30,y+30,180,180,B,9))
    o+=f'<circle cx="{150+k*130}" cy="730" r="24" fill="{cl[k]}"/>'
panel('crazy-8s-minutes',o)
# folding
o=''
def paper(x,y,w,h,fold=False): return f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff"/></g>'+(f'<path d="M{x+w} {y+10} Q{x+w+24} {y+h/2} {x+w} {y+h-10}" {st(9,R)}/>' if fold else '')
o+=paper(80,90,240,300)+arrow(350,240,410,240,"#9aa7b5",10)
o+=paper(470,90,120,300,True)+arrow(640,240,700,240,"#9aa7b5",10)
o+=paper(760,165,120,150,True)+arrow(910,300,500,500,"#9aa7b5",10)
o+=paper(300,500,60,150,True)+arrow(400,575,500,575,"#9aa7b5",10)
o+=sheet2(560,450,560,300,0)
panel('crazy-8s-folding',o)
# vote: four sheets with dots and authors
o=f'<rect x="30" y="80" width="1140" height="640" rx="24" fill="#eef2f6"/>'
dots=[{1:1,4:2},{2:2,5:1},{0:1,7:3},{3:1}]
for k in range(4):
    x=60+(k%2)*560; y=120+(k//2)*300
    o+=sheet2(x,y,360,210,8,6,dots[k])+person(x+450,y+70,1.1,SKIN[k])
panel('crazy-8s-vote',o)
stage('crazy-8s-sketch',sheet2(40,70,250,150,5,4)+ptimer(330,120,50,.6))
print('ok')