import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
def pbx(x,y,w,h,c=BL,s=1):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{8*s:.0f}" fill="#fff" stroke="{B}" stroke-width="{5*s:.0f}" filter="url(#sh)"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h*.42:.0f}" rx="{8*s:.0f}" fill="{c}" stroke="{B}" stroke-width="{5*s:.0f}"/>'
            +''.join(f'<rect x="{x+w*.15:.0f}" y="{y+h*(.55+j*.17):.0f}" width="{w*[.7,.5][j]:.0f}" height="{h*.08:.0f}" rx="{3*s:.0f}" fill="#c7d3df"/>' for j in range(2)))
def tri(x,y,s=1,c=Y): return f'<path d="M{x} {y-26*s:.0f} L{x+26*s:.0f} {y+20*s:.0f} L{x-26*s:.0f} {y+20*s:.0f}Z" fill="{c}" stroke="{B}" stroke-width="{4*s:.0f}" stroke-linejoin="round"/>'
def dash(x1,y,x2,s=1): return f'<path d="M{x1} {y} H{x2-14*s:.0f}" stroke="{B}" stroke-width="{7*s:.0f}" stroke-dasharray="{12*s:.0f} {8*s:.0f}"/><path d="M{x2-16*s:.0f} {y-12*s:.0f} L{x2} {y} L{x2-16*s:.0f} {y+12*s:.0f}Z" fill="{B}"/>'
def timeline(xs,w,y,s=1,wait=(R,)*9):
    o=''
    for i,x in enumerate(xs):
        o+=f'<path d="M{x} {y+30*s:.0f} V{y} H{x+w} V{y+30*s:.0f}" {st(6*s,G)}/>'
        if i<len(xs)-1: o+=f'<path d="M{x+w} {y+30*s:.0f} H{xs[i+1]}" {st(6*s,wait[i])}/>'
    return o
def vmap(x0,y0,W,s=1,n=4,wait=None):
    gap=W/n; bw=gap*.62; bh=bw*.85
    xs=[x0+gap*i+(gap-bw)/2 for i in range(n)]
    o=building(x0+W/2,y0+50*s,1.1*s,P)
    o+=f'<path d="M{x0+W/2-50*s:.0f} {y0+50*s:.0f} H{xs[0]+bw/2:.0f} V{y0+170*s:.0f}" {st(5*s,"#9aa7b5")}/>'
    o+=f'<path d="M{xs[0]+bw/2-12*s:.0f} {y0+156*s:.0f} L{xs[0]+bw/2:.0f} {y0+172*s:.0f} L{xs[0]+bw/2+12*s:.0f} {y0+156*s:.0f}" {st(5*s,"#9aa7b5")}/>'
    o+=f'<path d="M{xs[-1]+bw/2:.0f} {y0+170*s:.0f} V{y0+50*s:.0f} H{x0+W/2+50*s:.0f}" {st(5*s,"#9aa7b5")}/>'
    o+=f'<path d="M{x0+W/2+64*s:.0f} {y0+38*s:.0f} L{x0+W/2+48*s:.0f} {y0+50*s:.0f} L{x0+W/2+64*s:.0f} {y0+62*s:.0f}" {st(5*s,"#9aa7b5")}/>'
    by=y0+190*s
    for i,x in enumerate(xs):
        o+=pbx(x,by,bw,bh,[BL,G,BL,G,BL][i],s)
        if i<n-1:
            o+=dash(x+bw+8*s,by+bh*.25,xs[i+1]-8*s,s)
            o+=tri((x+bw+xs[i+1])/2,by+bh*.78,.8*s)
    o+=timeline(xs,bw,by+bh+60*s,s,wait or (R,)*9)
    return o
header('value-stream-mapping-illustration',vmap(420,250,760,1.3))
pz=vmap(70,110,1060,1.5)
pz+=excl(70+1060/4,50+190*1.35+0) if False else ''
panel('value-stream-mapping-current-state',pz)
st1=person(150,150,1.1)+arrow(210,150,330,150,B,8)+''.join(f'<ellipse cx="{230+k*40}" cy="{215-(k%2)*16}" rx="10" ry="15" fill="{B}" opacity=".5"/>' for k in range(3))
stage('value-stream-mapping-walk',st1)
stage('value-stream-mapping-measure',ptimer(200,130,80,.3,R))
stage('value-stream-mapping-waste',tri(150,150,2.2)+mag(250,110,52,B))
fz=''.join(pbx(70+k*95,80,80,100,[BL,G,BL][k],.7) for k in range(3))
fz+=''.join(dash(150+k*95,105,165+k*95,.6) for k in range(2))+ok(330,200,34)
stage('value-stream-mapping-future',fz)
print('ok')
