"""zoom.py OUT.jpg name:x0,y0,x1,y1 ... : enlarged crops with a grid every 5 px of the photo, numbers every 10."""
import sys
from PIL import Image,ImageDraw
S='@PHOTOS@/single/';o,*A=sys.argv[1:];W=480;I=[]
for a in A:
 n,b=a.split(':');b=[int(q) for q in b.split(',')];i=Image.open(__import__('glob').glob(S+n+'.[pj]*g')[0]).convert('RGB').crop(b);k=W/max(i.size);j=i.resize((int(i.width*k),int(i.height*k)),3);d=ImageDraw.Draw(j)
 for x in range(-(-b[0]//5)*5,b[2],5):
  d.line([((x-b[0])*k,0),((x-b[0])*k,j.height)],fill=(255,0,0) if x%10==0 else (255,170,170))
  if x%10==0:d.text(((x-b[0])*k+1,0),str(x),fill=(0,0,255))
 for y in range(-(-b[1]//5)*5,b[3],5):
  d.line([(0,(y-b[1])*k),(j.width,(y-b[1])*k)],fill=(255,0,0) if y%10==0 else (255,170,170))
  if y%10==0:d.text((0,(y-b[1])*k),str(y),fill=(0,0,255))
 d.text((30,12),n,fill=(0,140,0));I.append(j)
s=Image.new('RGB',(W*4,W*-(-len(I)//4)),'white')
for q,i in enumerate(I):s.paste(i,(q%4*W,q//4*W))
s.save(o,quality=90)
