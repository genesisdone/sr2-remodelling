"ruled.py KEY OUT [x0 y0 x1 y1] : the photo enlarged with a pixel ruler, for reading places"
import sys,json
from PIL import Image,ImageDraw
J=json.load(open('@PHOTOS@/single/single.json',encoding='utf8'));im=Image.open(J[sys.argv[1]]['file']).convert('RGB');b=tuple(map(int,sys.argv[3:7])) if len(sys.argv)>6 else (0,0)+im.size;c=im.crop(b);k=min(1500/c.width,1100/c.height);c=c.resize((int(c.width*k),int(c.height*k)),3);d=ImageDraw.Draw(c)
st=50 if b[2]-b[0]>300 else 20
for x in range(-(-b[0]//st)*st,b[2],st):X=(x-b[0])*k;d.line((X,0,X,c.height),fill=(255,0,0) if x%100==0 else (0,170,255),width=1);d.text((X+2,1),str(x),fill=(255,0,0))
for y in range(-(-b[1]//st)*st,b[3],st):Y=(y-b[1])*k;d.line((0,Y,c.width,Y),fill=(255,0,0) if y%100==0 else (0,170,255),width=1);d.text((1,Y+1),str(y),fill=(255,0,0))
c.save(sys.argv[2],quality=90)
