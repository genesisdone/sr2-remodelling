"""python rulers.py OUT.jpg COLS key[@x0,y0,x1,y1] ... : own photos side by side, each enlarged with a ruler every 20 of its own pixels, to read sizes off them."""
import sys,json
from PIL import Image,ImageDraw
J=json.load(open('@PHOTOS@/single/single.json'));o,c,*K=sys.argv[1:];c=int(c);W=1980//c;C=[]
for k in K:
 k,_,b=k.partition('@');i=Image.open(J[k]['file'] if k in J else k).convert('RGB');b=tuple(map(int,b.split(','))) if b else (0,0,*i.size);i=i.crop(b);s=min(W/i.width,2.2*W/i.width if 0 else W/i.width,W*1.05/i.height);i=i.resize((int(i.width*s),int(i.height*s)),3);t=Image.new('RGB',(W,int(W*.92)),(90,90,90));t.paste(i,(0,14));d=ImageDraw.Draw(t);st=20 if b[2]-b[0]<320 else 50
 for x in range((b[0]+st-1)//st*st,b[2],st):p=(x-b[0])*s;d.line((p,14,p,14+i.height),fill=(255,0,0) if x%(st*5)==0 else (255,185,185));d.text((p+1,1),str(x),fill=(255,255,0))
 for y in range((b[1]+st-1)//st*st,b[3],st):p=14+(y-b[1])*s;d.line((0,p,i.width,p),fill=(0,0,255) if y%(st*5)==0 else (185,185,255));d.text((1,p),str(y),fill=(0,90,0))
 d.text((W-150,2),k[-24:],fill=(255,255,255));C.append(t)
h=int(W*.92);O=Image.new('RGB',(W*c,h*((len(C)+c-1)//c)));[O.paste(t,(q%c*W,q//c*h)) for q,t in enumerate(C)];O.save(o,quality=88);print(O.size)
