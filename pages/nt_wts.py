import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
TEAL='#3fa796'
def venn(x,y,r,s=1):
    o=''
    for (dx,dy),c in zip(((0,-.55),(.55,0),(0,.55),(-.55,0)),(Y,TEAL,R,G)):
        o+=f'<circle cx="{x+dx*r:.0f}" cy="{y+dy*r:.0f}" r="{r:.0f}" fill="{c}" opacity=".55"/>'
    return o
def flagc(x,y,s=1): return f'<path d="M{x} {y+50*s:.0f} V{y-50*s:.0f}" {st(8*s,B)}/><path d="M{x} {y-50*s:.0f} L{x+60*s:.0f} {y-32*s:.0f} L{x} {y-14*s:.0f}Z" fill="#fff" stroke="{B}" stroke-width="{4*s:.0f}"/>'
H=venn(800,500,190)+f'<circle cx="800" cy="500" r="70" fill="#fff" filter="url(#sh)"/>'+flagc(790,505,.9)
H+=gear(800,290,34,B,9)
H+=f'<path d="M985 490 L997 476 H1023 L1035 490 L1010 524Z" fill="#fff" stroke="{B}" stroke-width="5" stroke-linejoin="round"/>'
H+=f'<path d="M812 680 L780 734 H806 L795 778 L838 718 H812 L828 680Z" fill="#fff" stroke="{B}" stroke-width="4" stroke-linejoin="round"/>'
H+=f'<path d="M565 510 H635" {st(6,B)}/>'+''.join(f'<circle cx="{x}" cy="510" r="9" fill="#fff" stroke="{B}" stroke-width="3"/>' for x in (575,600,625))
header('where-to-start-illustration',H)
stage('where-to-start-operation',gear(160,130,55,B,9)+arrow(225,130,265,130,B,8)+gear(310,130,40,BL,8))
stage('where-to-start-value',f'<path d="M160 116 L178 94 H222 L240 116 L200 170Z" fill="{BL}" stroke="{B}" stroke-width="6" stroke-linejoin="round"/>'.replace('160 116','130 106').replace('178 94','160 70').replace('H222','H240').replace('240 116','270 106').replace('200 170','200 200')+f'<path d="M130 106 H270" {st(5,B)}/>')
stage('where-to-start-pain',f'<path d="M210 40 L150 140 H200 L180 220 L260 110 H210 L240 40Z" fill="{R}" stroke="{B}" stroke-width="5" stroke-linejoin="round"/>')
stage('where-to-start-strategy',f'<path d="M70 170 H330" {st(8,B)}/>'+''.join(f'<circle cx="{x}" cy="170" r="14" fill="{c}"/>' for x,c in ((100,G),(180,Y),(260,BL)))+flagc(320,110,1.0))
print('ok')
