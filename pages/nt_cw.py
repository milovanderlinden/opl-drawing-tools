import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
K=["plain","planet","ladybug","pizza","eye","button"]
o=''
for i,k in enumerate(K):
    x=480+(i%3)*230; y=300+(i//3)*230
    o+=card(x,y,190,190,"#fff")+circ_idea(k,x+95,y+95,52,B,7)
o+=f'<rect x="472" y="292" width="206" height="206" rx="18" fill="none" stroke="{R}" stroke-width="8"/>'
header('creativity-warmups-illustration',o)
# circles
o=f'<rect x="30" y="60" width="380" height="680" rx="24" fill="#eef2f6"/>'
o+=''.join(f'<circle cx="{110+(k%3)*110}" cy="{190+(k//3)*150}" r="44" fill="none" stroke="#9aa7b5" stroke-width="7"/>' for k in range(9))
o+=arrow(430,400,500,400,"#9aa7b5",11)
o+=f'<rect x="520" y="60" width="650" height="200" rx="24" fill="#e4e7eb"/>'
for i,k in enumerate(["sun","clock","face"]): o+=card(560+i*205,85,170,150)+circ_idea(k,645+i*205,160,46,"#9aa7b5",7)
for i,k in enumerate(["planet","glasses","pizza","ladybug","lens","wheel"]):
    x=540+(i%3)*210; y=300+(i//3)*220
    o+=card(x,y,180,190)+circ_idea(k,x+90 if k!="glasses" else x+55,y+95,46,B,7)
panel('creativity-warmups-circles',o)
# unfinished: three rows
exec(open('nt_cw_pairs.py').read())
o=''
for i,(stim,done) in enumerate(pairs):
    y=40+i*250
    o+=card(200,y+20,200,200)+f'<g transform="translate(250 {y+90}) scale(1.3)">{stim}</g>'
    o+=arrow(430,y+120,560,y+120,"#9aa7b5",11)
    o+=card(590,y,420,240)+f'<g transform="translate(730 {y+80}) scale(1.4)">{done}</g>'
panel('creativity-warmups-unfinished',o)
# uses: paper clip and icon notes
clipp='M560 520 V330 Q560 285 605 285 Q650 285 650 330 V500 Q650 535 685 535 Q720 535 720 500 V300 Q720 250 770 250 Q820 250 820 300 V520'
o=card(470,220,440,370)+ln(clipp,"#5d7a99",16)
def nt(x,y,c,ic,r=0): return f'<g filter="url(#sh)"><rect x="{x-95}" y="{y-80}" width="190" height="160" rx="6" fill="{c}" transform="rotate({r} {x} {y})"/></g><g transform="translate({x} {y})">{ic}</g>'
o+=nt(180,170,Y,f'<path d="M-40 -45 H40 V45 L0 20 L-40 45Z" fill="{B}"/>',-3)
o+=nt(200,450,BL,f'<circle r="40" fill="{R}"/><circle r="22" fill="#9b2f12"/><path d="M50 -50 L10 -10" {st(9,B)}/>',2)
o+=nt(180,680,PK,f'<path d="M0 -55 V55" {st(10,"#5d7a99")}/>'+''.join(f'<path d="M-22 {-45+k*22} H-4 M4 {-34+k*22} H22" {st(9,B)}/>' for k in range(5)),-2)
o+=nt(1020,160,LG,f'<rect x="-25" y="-50" width="50" height="90" rx="8" fill="{B}"/><rect x="-18" y="-40" width="36" height="64" rx="3" fill="#fff"/><path d="M-35 50 L0 20 L35 50" {st(8,"#5d7a99")}/>',3)
o+=nt(1030,440,OR,f'<path d="M-50 0 C-50 -40 50 -40 50 0 C50 40 -50 40 -50 0" {st(9,B)}/><path d="M-30 0 C-30 -24 30 -24 30 0 C30 24 -30 24 -30 0" {st(9,B)}/>',-2)
o+=nt(1010,690,Y,f'<path d="M0 -60 V-28" {st(7,"#5d7a99")}/><circle cy="10" r="40" fill="{R}"/><rect x="-12" y="-36" width="24" height="14" rx="3" fill="#d9a400"/>',2)
panel('creativity-warmups-uses',o)
stage('creativity-warmups-explain',person(120,110,1.1,SKIN[1])+f'<g filter="url(#sh)"><path d="M180 50 H360 V150 H230 L205 175 V150 H180Z" fill="#fff"/></g>'+circ_idea("sun",225,100,26,R,5)+circ_idea("planet",315,100,26,B,5))
stage('creativity-warmups-work',f'<g filter="url(#sh)"><rect x="70" y="60" width="200" height="150" rx="8" fill="#fff"/></g>'+''.join(circ_idea(k,110+(i%3)*60,100+(i//3)*70,20,B,4) for i,k in enumerate(["sun","planet","ladybug","eye","plain","plain"]))+ptimer(320,125,50,.35))
print('ok')