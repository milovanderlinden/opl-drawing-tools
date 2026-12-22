import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def screen_(x,y,w,h,s=1):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{10*s:.0f}" fill="{B}"/><rect x="{x+12*s:.0f}" y="{y+12*s:.0f}" width="{w-24*s:.0f}" height="{h-24*s:.0f}" rx="{6*s:.0f}" fill="#fff"/>'
    o+=f'<rect x="{x+30*s:.0f}" y="{y+30*s:.0f}" width="{w*.35:.0f}" height="{h*.5:.0f}" rx="{6*s:.0f}" fill="{BL}"/>'+''.join(f'<rect x="{x+w*.5:.0f}" y="{y+34*s+k*24*s:.0f}" width="{w*[.35,.25,.3][k]:.0f}" height="{10*s:.0f}" rx="5" fill="#c7d3df"/>' for k in range(3))
    o+=f'<rect x="{x+w*.5:.0f}" y="{y+h-50*s:.0f}" width="{w*.18:.0f}" height="{22*s:.0f}" rx="{6*s:.0f}" fill="{G}"/>'
    return o
o=screen_(560,220,480,290,1.2)+person(1110,500,1.3,R)+f'<path d="M1080 540 L1040 470" {st(10,R)}/>'
o+=''.join(person(500+k*110,640+(k%2)*30,1.1,SKIN[k%4]) for k in range(6))
o+=speech(610,550,1.4,Y,B)+speech(940,560,1.4,LG,B)
header('showcase-illustration',safe(o,1.0,810,490))
stage('showcase-prepare',f'<rect x="70" y="30" width="170" height="200" rx="10" fill="#fff"/>'+''.join(f'<rect x="90" y="{55+k*36}" width="{[120,90,110,80,100][k]}" height="16" rx="6" fill="#c7d3df"/>' for k in range(5))+ptimer(310,90,44,.3)+group(310,190,SKIN[2],.7))
stage('showcase-demo',screen_(110,30,230,150,.6)+person(70,140,.9,R))
stage('showcase-try',person(120,110,1.0,SKIN[0])+laptop(190,110,B)+f'<path d="M150 170 L190 150" {st(8,SKIN[0])}/>')
stage('showcase-feedback',person(90,130,.9,SKIN[1])+person(310,130,.9,SKIN[0])+speech(160,60,1.1,Y,B)+speech(250,60,1.1,LG,B))
stage('showcase-adapt',''.join(note(70,30+k*50,120,40,[Y,LG,BL,Y][k],0) for k in range(4))+note(240,50,90,40,LG,-4)+f'<path d="M240 90 Q210 110 195 130" {st(5,B)}/><path d="M195 116 L194 132 L210 128" {st(5,B)}/>')
print('ok')
