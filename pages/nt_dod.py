import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def snote2(x,y,w,h,c,r=0): return note(x,y,w,h,c,r,3)
o=snote2(440,430,190,140,OR,-3)+arrow(645,500,690,500,"#9aa7b5",10)+clip(710,330,180,300,["","","","",""],22)+arrow(905,500,950,500,R,11)+snote2(970,430,190,140,LG,3)+ok(1150,430,36)
header('definition-of-done-illustration',o)
# vs acceptance criteria
o=''
for k,c in enumerate((Y,PK,BL)):
    y=80+k*230
    o+=note(50,y,280,190,c,0,2)+''.join(f'<circle cx="{90+j*40}" cy="{y+160}" r="10" fill="#fff"/>' for j in range(k+2))
    o+=arrow(340,y+95,470,400,"#c7d3df",9)
o+=clip(490,140,300,520,["","","","",""],34)+arrow(810,400,920,400,R,13)+ok(1040,400,80)
panel('definition-of-done-vs-acceptance-criteria',o)
# create together
o=card(330,90,540,600)+f'<rect x="530" y="80" width="140" height="34" rx="9" fill="{B}"/>'
for k,c in enumerate((Y,PK,BL,LG,OR,Y)):
    o+=note(380+(k%2)*240,150+(k//2)*175,200,140,c,(k%3)-1,2)
for k,(x,up) in enumerate(((110,True),(230,True),(970,True),(1090,False))):
    o+=person(x,540,1.4,SKIN[k])+thumb(x,410,up,1.3,G if up else P)
panel('definition-of-done-create',o)
print('ok')