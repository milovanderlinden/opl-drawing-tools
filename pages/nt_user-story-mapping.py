import os; __lib=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib.py'); exec(compile(open(__lib).read(),__lib,'exec'))
import random
MAG="#d63aa8"
def storymap(x,y,w,h,s,cols=5,stories=True,slices=True,seed=3,hl=None,arrowtop=True):
    random.seed(seed)
    o=''
    cw=w/cols; nw=cw*.7
    if arrowtop: o+=arrow(int(x),int(y-24*s),int(x+w),int(y-24*s),B,int(6*s))
    for c in range(cols):
        cx=x+c*cw+(cw-nw)/2
        o+=f'<rect x="{cx:.0f}" y="{y:.0f}" width="{nw:.0f}" height="{nw*.55:.0f}" rx="{4*s:.0f}" fill="{MAG}" filter="url(#sh)"/>'
        if stories:
            n=random.randint(3,6)
            for k in range(n):
                sy=y+nw*.75+k*nw*.48
                if sy+nw*.4>y+h: break
                o+=f'<rect x="{cx+nw*.1:.0f}" y="{sy:.0f}" width="{nw*.8:.0f}" height="{nw*.38:.0f}" rx="{3*s:.0f}" fill="{BL}"/>'
    if slices:
        for k,c in enumerate((G,Y,"#9aa7b5")):
            ly=y+nw*.75+(2*k+2)*nw*.48-nw*.05
            if hl is not None and k==hl: o+=f'<rect x="{x:.0f}" y="{ly-nw*.48*2+nw*.02:.0f}" width="{w:.0f}" height="{nw*.48*2-nw*.04:.0f}" fill="{G}" opacity=".18"/>'
            o+=f'<path d="M{x:.0f} {ly:.0f} H{x+w:.0f}" stroke="{c}" stroke-width="{6*s:.0f}" stroke-dasharray="{16*s:.0f} {8*s:.0f}"/>'
    return o
o=storymap(450,260,700,420,1.0)+''.join(rocket(415,int(260+98*.75+(2*k+1)*98*.48),[.5,.42,.34][k],[G,Y,"#9aa7b5"][k]) for k in range(3))
header('user-story-mapping-illustration',safe(o,1.0,800,460))
panel('user-story-mapping-slices',storymap(120,110,960,640,1.3,6,True,True,4,0))
def stg(n,b): stage('user-story-mapping-'+n,b)
stg('backbone',storymap(60,80,280,150,.5,5,False,False))
stg('stories',storymap(60,60,280,190,.5,5,True,False))
stg('slice',storymap(60,60,280,190,.5,5,True,True))
stg('plan',storymap(60,60,280,190,.5,5,True,True,3,0))
print('ok')
