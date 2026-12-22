import re,sys,json
# usage (from the repo root): alt.py page '{"img.webp or jumbotronAlt":"text"}'
p=f'content/practice/{sys.argv[1]}.md'; s=open(p).read()
for k,v in json.loads(sys.argv[2]).items():
    if k=='jumbotronAlt':
        val=("'"+v.replace("'","''")+"'") if (': ' in v or ' #' in v) else v
        s2=re.sub(r"^  jumbotronAlt: .*$",lambda m:"  jumbotronAlt: "+val,s,flags=re.M)
    else: s2=re.sub(r'(<img src="/images/'+re.escape(k)+r'" alt=")[^"]*(")',lambda m:m.group(1)+v+m.group(2),s)
    assert s2!=s,k; s=s2
open(p,'w').write(s)
