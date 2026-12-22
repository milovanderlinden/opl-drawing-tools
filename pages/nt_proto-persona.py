import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
PAPER="#fff6d6"
def face(x,y,s=1,hair="#7a5230"):
    return (f'<path d="M{x-46*s:.0f} {y+10*s:.0f} Q{x-50*s:.0f} {y-58*s:.0f} {x} {y-60*s:.0f} Q{x+50*s:.0f} {y-58*s:.0f} {x+46*s:.0f} {y+10*s:.0f} L{x+40*s:.0f} {y+40*s:.0f} H{x-40*s:.0f}Z" fill="{hair}"/>'
            f'<circle cx="{x}" cy="{y}" r="{36*s:.0f}" fill="#f3d2b5"/><circle cx="{x-12*s:.0f}" cy="{y-4*s:.0f}" r="{4*s:.0f}" fill="{B}"/><circle cx="{x+12*s:.0f}" cy="{y-4*s:.0f}" r="{4*s:.0f}" fill="{B}"/>'
            f'<path d="M{x-12*s:.0f} {y+14*s:.0f} Q{x} {y+24*s:.0f} {x+12*s:.0f} {y+14*s:.0f}" {st(3*s,B)}/>'
            f'<path d="M{x-52*s:.0f} {y+90*s:.0f} Q{x-52*s:.0f} {y+44*s:.0f} {x} {y+44*s:.0f} Q{x+52*s:.0f} {y+44*s:.0f} {x+52*s:.0f} {y+90*s:.0f}Z" fill="{BL}"/>')
def canvas(x,y,w,h,s=1,full=True):
    o=f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{10*s:.0f}" fill="{PAPER}"/></g>'
    o+=f'<path d="M{x+w/2:.0f} {y+20*s:.0f} V{y+h-20*s:.0f} M{x+20*s:.0f} {y+h/2:.0f} H{x+w-20*s:.0f}" {st(4*s,"#c9b98a")}/>'
    o+=face(x+w*.25,y+h*.22,.75*s)
    if full:
        o+=''.join(note(x+w*.56+k*w*.13,y+h*.08+0,w*.11,w*.11,BL,[-3,2,-2][k]) for k in range(3))
        o+=flag(x+w*.88,y+h*.72,.55*s,G)+''.join(note(x+w*.56+k*w*.13,y+h*.6,w*.11,w*.11,LG,[2,-3,3][k]) for k in range(2))
        o+=wall(x+w*.38,y+h*.74,.75*s)+''.join(note(x+w*.06+k*w*.13,y+h*.6,w*.11,w*.11,PK,[-2,3][k]) for k in range(2))
    return o
# header
o=canvas(470,200,660,520,1.6)+person(520,690,1.3,SKIN[2])+person(1080,690,1.3,R)
header('proto-persona-illustration',safe(o,1.0,800,480))
panel('proto-persona-canvas',canvas(140,80,920,640,2.0))
# stages
stage('proto-persona-list',''.join(note(40+k*90,40+(k%2)*90,70,70,[Y,BL,LG,PK][k])+person(75+k*90,58+(k%2)*90,.35,B) for k in range(4))+note(220,150,70,70,OR)+person(255,168,.35,B))
stage('proto-persona-focus',''.join(note(40+k*90,90,70,70,[Y,BL,LG,PK][k])+person(75+k*90,108,.35,B) for k in range(4))+f'<circle cx="165" cy="125" r="62" fill="none" stroke="{R}" stroke-width="6"/>')
stage('proto-persona-name',f'<g filter="url(#sh)"><rect x="120" y="20" width="160" height="220" rx="10" fill="{PAPER}"/></g>'+face(200,110,1.0)+f'<path d="M150 40 h100" {st(6,B)}/>')
stage('proto-persona-describe',canvas(90,15,220,230,.6))
stage('proto-persona-update',canvas(110,30,180,190,.5,False)+mag(320,190,30,B)+f'<path d="M90 200 Q40 120 100 60" {st(6,G)}/><path d="M84 70 L102 56 L108 78" {st(6,G)}/>')
print('ok')
