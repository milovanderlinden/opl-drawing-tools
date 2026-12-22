import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
header('cynefin-framework-illustration',cyn(800,500,320,op=.35)+cynicons(800,500,320,1.3)+qmark(800,490,1.1,"#5d7a99"))
panel('cynefin-framework-domains',cyn(600,400,360,op=.3)+cynicons(600,400,360,1.6)+qmark(600,390,1.25,"#5d7a99"))
# workshop board
o=person(90,330,1.5,SKIN[1])+person(1110,330,1.5,SKIN[2])
o+=card(200,60,800,680)+cyn(600,400,320,op=.22,center=False)
notes=[(430,200,Y,-3),(470,330,OR,2),(450,520,PK,-2),(760,210,BL,2),(770,560,LG,-2),(600,400,Y,3)]
for x,y,c,r in notes: o+=f'<g filter="url(#sh)"><rect x="{x-60}" y="{y-45}" width="120" height="90" rx="5" fill="{c}" transform="rotate({r} {x} {y})"/></g>'
panel('cynefin-framework-workshop',o)
stage('cynefin-framework-confusion',f'<circle cx="200" cy="125" r="80" fill="#fff"/>'+qmark(200,115,1.3,"#5d7a99")+f'<path d="M60 90 Q85 50 110 80 M290 175 Q315 200 340 170" {st(6,"#9aa7b5")}/>')
print('ok')