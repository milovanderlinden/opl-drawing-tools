import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
K="#1f2d3d"; RED="#c2410c"
# header: a fan of six cards, one red, and people around
o=''
for k in range(6):
    o+=f'<g transform="rotate({-37+k*15} 800 640)">'+pcard(730,330,140,210,RED if k==4 else K)+'</g>'
o+=person(520,560,1.5,SKIN[0])+speech(520,390,1.4)+qmark(520,376,.7,B)
o+=person(1080,560,1.5,RED)+speech(1080,390,1.4)+excl(1080,378,30,RED)
header('dissent-cards-illustration',o)
# the deal: face-down deck to six people, one red
o=''
for k in range(5): o+=pcard(80+k*6,300-k*6,170,250,"#5d7a99",0,True)
for i in range(6):
    x=470+(i%3)*240; y=150+(i//3)*330
    red=(i==4)
    o+=arrow(300,410,400,410+(y+60-410)*.45,"#9aa7b5",8) if i%3==0 else ""
    o+=person(x+50,y+40,1.3,SKIN[i%4])+pcard(x+100,y+60,70,100,RED if red else K,8)
panel('dissent-cards-deal',o)
# curious, not compelling: dissenter with ! and others asking questions
o=person(600,380,1.9,RED)+speech(600,170,1.8)+excl(600,155,40,RED)+pcard(680,430,80,115,RED,10)
for k,x in enumerate((130,320,880,1070)):
    o+=person(x,520,1.4,SKIN[k])+speech(x,380,1.1)+qmark(x,370,.55,B)
o+=f'<path d="M100 700 H1100" {st(8,"#dfe5ec")}/>'
panel('dissent-cards-curious',o)
stage('dissent-cards-deal-stage',''.join(pcard(110+k*40,60,80,120,RED if k==3 else K,-15+k*8) for k in range(5)))
stage('dissent-cards-option',f'<circle cx="200" cy="130" r="70" fill="{Y}"/><path d="M180 212 H220 M184 228 H216" {st(8,B)}/>'+''.join(person(70+k*260,150,.8,SKIN[k]) for k in range(2)))
stage('dissent-cards-dissent',person(150,110,1.2,RED)+pcard(200,140,50,72,RED,10)+speech(280,70,1.0)+excl(280,62,22,RED))
stage('dissent-cards-curious-stage',person(110,120,1.0,SKIN[0])+speech(150,60,.8)+qmark(150,52,.4,B)+person(290,120,1.0,SKIN[2])+speech(330,60,.8)+qmark(330,52,.4,B))
print('ok')
