# usage (from the root of the website repository): crops.py sheet.png image-name [image-name ...]
# Shows each image as the header crops of a practice page, on one contact sheet in the temp folder.
import sys
from PIL import Image
import os, tempfile
S=os.path.join(tempfile.gettempdir(),'opl-drawing')+os.sep; os.makedirs(S,exist_ok=True)
ims=[Image.open(f'static/images/{n}.webp').convert('RGB') for n in sys.argv[2:]]
W=Image.new('RGB',(1290,260*len(ims)),'white')
for r,im in enumerate(ims):
    a=im.crop((0,136,1600,864)).resize((440,200)); b=im.crop((400,0,1200,1000)).resize((160,200)); c=im.resize((320,200)); d=im.crop((0,300,1600,700)).resize((300,75))
    for x,i in ((0,c),(340,a),(800,b),(980,d)): W.paste(i,(x,r*260))
W.save(S+sys.argv[1])
