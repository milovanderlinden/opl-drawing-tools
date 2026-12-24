# Writes the HTML Lean Canvas for content/practice/lean-canvas.md: each box has
# its icon (inline SVG, drawn with the same shapes as nt_lc.py), its step number and its name.
# The words live in the HTML, not in the image. Run from the website root; it replaces the
# block between the lean-canvas markers in the page.
import os,re
__lc=os.path.join(os.path.dirname(os.path.abspath(__file__)),'nt_lc.py')
src=open(__lc).read().split('# header:')[0]          # icon shapes and colours only, no rendering
exec(compile(src,__lc,'exec'))
boxes=[ # fill order: (modifier, step, name, prompt, colour, icon)
 ('problem',1,'Problem','Top three problems, and the existing alternatives',CP,warn),
 ('customers',2,'Customer segments','Target customers and early adopters',CC,ppl),
 ('uvp',3,'Unique value proposition','Why it is different and worth buying',CU,gift),
 ('solution',4,'Solution','Key features, one for each problem',CS,bulb),
 ('channels',5,'Channels','The path to your customers',CCH,mega),
 ('revenue',6,'Revenue streams','How you make money',CR,lambda x,y,s,c: coins(x,y,s,c,True)),
 ('cost',7,'Cost structure','What it costs to build and run',CCO,lambda x,y,s,c: coins(x,y,s,c,False)),
 ('metrics',8,'Key metrics','What you measure to see success',CK,bars),
 ('advantage',9,'Unfair advantage','What cannot easily be copied or bought',CA,shieldi),
]
o=['<div class="lean-canvas" role="list" aria-label="The Lean Canvas, in the order you fill it in">']
for m,n,name,prompt,c,icon in boxes:
    svg=f'<svg class="lean-canvas__icon" viewBox="0 0 100 100" aria-hidden="true">{icon(50,50,1,c)}</svg>'
    o.append(f'<div class="lean-canvas__box lean-canvas__box--{m}" role="listitem" style="--lc:{c}">{svg}<p class="lean-canvas__name"><span class="lean-canvas__step">{n}</span> {name}</p><p class="lean-canvas__prompt">{prompt}</p></div>')
o.append('</div>')
html='\n'.join(o)
p='content/practice/lean-canvas.md'; s=open(p).read()
a,b='<!-- lean-canvas:start -->','<!-- lean-canvas:end -->'
s=re.sub(re.escape(a)+'.*?'+re.escape(b),lambda _:a+'\n'+html+'\n'+b,s,flags=re.S)
open(p,'w').write(s); print('ok')
