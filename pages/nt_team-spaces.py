import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
def wallnotes(x,y,w,h,seed=1,cols=(Y,PK,LG,BL,OR)):
    random.seed(seed); o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="#c7d3df" stroke-width="3"/>'
    n=max(1,int(w//34)); m=max(1,int(h//34))
    for i in range(n):
        for j in range(m):
            if random.random()<.75: o+=f'<rect x="{x+6+i*(w-6)/n:.0f}" y="{y+6+j*(h-6)/m:.0f}" width="{(w-6)/n-6:.0f}" height="{(h-6)/m-6:.0f}" fill="{random.choice(cols)}"/>'
    return o
def desk(x,y,w,h,ppl=True,c=OR):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}" stroke="{B}" stroke-width="4"/>'
    if ppl:
        n=int(w//70)
        for i in range(n):
            cx=x+(i+.5)*w/n
            o+=f'<circle cx="{cx:.0f}" cy="{y-22}" r="16" fill="{SKIN[i%4]}"/><circle cx="{cx:.0f}" cy="{y+h+22}" r="16" fill="{SKIN[(i+2)%4]}"/>'
            o+=f'<rect x="{cx-14:.0f}" y="{y+6}" width="28" height="18" rx="3" fill="{B}"/><rect x="{cx-14:.0f}" y="{y+h-24}" width="28" height="18" rx="3" fill="{B}"/>'
    return o
def plant(x,y,s=1): return f'<circle cx="{x}" cy="{y}" r="{26*s:.0f}" fill="{G}"/><circle cx="{x-14*s:.0f}" cy="{y-10*s:.0f}" r="{16*s:.0f}" fill="#6aa84f"/><circle cx="{x+12*s:.0f}" cy="{y+10*s:.0f}" r="{14*s:.0f}" fill="#93c47d"/>'
def sofa(x,y,w,h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{BL}" stroke="{B}" stroke-width="4"/><rect x="{x+12}" y="{y+12}" width="{w-24}" height="{h*.45:.0f}" rx="10" fill="#fff" opacity=".5"/>'
def plan(x,y,w,h):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#f7f9fb" stroke="{B}" stroke-width="10"/>'
    o+=wallnotes(x+20,y+16,w*.62,46,3)+wallnotes(x+16,y+90,46,h*.6,4)
    o+=desk(x+w*.17,y+h*.36,w*.42,h*.16)+desk(x+w*.17,y+h*.7,w*.42,h*.13)
    # breakout area right
    bx=x+w*.68
    o+=f'<path d="M{bx:.0f} {y} V{y+h*.45:.0f} M{bx:.0f} {y+h*.62:.0f} V{y+h}" stroke="{B}" stroke-width="8"/>'
    o+=sofa(bx+30,y+30,w*.26,h*.13)+f'<circle cx="{bx+w*.16:.0f}" cy="{y+h*.36:.0f}" r="34" fill="{OR}" stroke="{B}" stroke-width="4"/>'+plant(x+w-40,y+h*.5,.9)
    o+=f'<rect x="{bx+30:.0f}" y="{y+h*.68:.0f}" width="{w*.26:.0f}" height="{h*.24:.0f}" rx="8" fill="{LG}" stroke="{B}" stroke-width="4"/><circle cx="{bx+w*.16:.0f}" cy="{y+h*.8:.0f}" r="18" fill="{SKIN[1]}"/>'
    o+=f'<rect x="{x+w*.66-14:.0f}" y="{y+h*.3:.0f}" width="12" height="{h*.4:.0f}" rx="4" fill="{B}"/>'
    return o
header('team-spaces-illustration',safe(plan(450,190,700,620),1.0,800,500))
panel('team-spaces-zones',plan(120,70,960,660))
def stg(n,b): stage('team-spaces-'+n,b)
stg('open',desk(80,90,240,70))
stg('walls',wallnotes(50,30,300,110,7)+person(150,170,.8,SKIN[1])+person(250,170,.8,SKIN[2]))
stg('flexible',f'<rect x="90" y="80" width="220" height="70" rx="8" fill="{OR}" stroke="{B}" stroke-width="4"/><path d="M110 150 V185 M290 150 V185" {st(6,B)}/><circle cx="110" cy="200" r="14" fill="{B}"/><circle cx="290" cy="200" r="14" fill="{B}"/><path d="M330 110 H370 M355 95 L372 110 L355 125 M70 110 H30 M45 95 L28 110 L45 125" {st(6,G)}/>')
stg('breakout',sofa(70,110,180,80)+f'<circle cx="300" cy="150" r="34" fill="{OR}" stroke="{B}" stroke-width="4"/>'+plant(330,70,.9)+speech(160,60,.8,"#fff",B))
stg('meeting',f'<rect x="100" y="80" width="200" height="110" rx="50" fill="{OR}" stroke="{B}" stroke-width="4"/>'+''.join(f'<circle cx="{130+k*47}" cy="60" r="16" fill="{SKIN[k%4]}"/><circle cx="{130+k*47}" cy="210" r="16" fill="{SKIN[(k+1)%4]}"/>' for k in range(4))+f'<rect x="330" y="80" width="14" height="110" rx="4" fill="{B}"/>')
stg('quiet',f'<rect x="120" y="40" width="160" height="180" rx="12" fill="{LG}" stroke="{B}" stroke-width="5"/><circle cx="200" cy="120" r="22" fill="{SKIN[0]}"/><path d="M164 200 Q164 152 200 152 Q236 152 236 200Z" fill="{SKIN[0]}"/><path d="M310 70 Q330 90 310 110 M330 60 Q360 90 330 120" {st(5,"#c7d3df")}/><path d="M300 60 L350 130" {st(6,P)}/>')
stg('tech',f'<rect x="80" y="40" width="160" height="100" rx="8" fill="{B}"/><rect x="92" y="52" width="136" height="76" rx="4" fill="{BL}"/><path d="M110 115 L140 90 L165 105 L210 65" {st(5,G)}/><path d="M160 140 V170 M130 172 H190" {st(6,B)}/>'+''.join(f'<path d="M{300} {150-k*24} m-{20+k*18} 0 a{20+k*18} {20+k*18} 0 0 1 {2*(20+k*18)} 0" {st(6,B)}/>' for k in range(3))+'<circle cx="300" cy="152" r="8" fill="'+B+'"/>')
stg('environment',f'<path d="M130 100 H230 V170 Q230 200 200 200 H160 Q130 200 130 170Z" fill="#fff" stroke="{B}" stroke-width="6"/><path d="M230 120 Q270 120 270 150 Q270 175 230 175" {st(6,B)}/><path d="M160 80 Q150 60 165 45 M195 80 Q185 60 200 45" {st(5,"#9aa7b5")}/>'+plant(310,150,1.1))
print('ok')
