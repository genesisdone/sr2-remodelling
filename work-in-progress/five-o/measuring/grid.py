"""grid.py OUT.jpg COLUMNS photo... : photos side by side with a pixel grid in their own pixels (numbers every 100), to read lengths off."""
import sys
from PIL import Image,ImageDraw
from pathlib import Path
S=Path('@PHOTOS@/single');o,c,*F=sys.argv[1:];c=int(c);W=1960//c;I=[]
for f in F:
 p=next(q for q in(S/f,S/(f+'.png'),S/(f+'.jpg')) if q.is_file());i=Image.open(p).convert('RGB');k=W/i.width;H=int(i.height*k)
 st=next(q for q in(10,20,25,50,100,200,250,500) if i.width/q<=14);j=i.resize((W,H),3);d=ImageDraw.Draw(j)
 for x in range(0,i.width,st):d.line([(x*k,0),(x*k,H)],fill=(255,0,0) if x%(st*2)==0 else (255,150,150));d.text((x*k+1,0),str(x),fill=(0,0,255))
 for y in range(0,i.height,st):d.line([(0,y*k),(W,y*k)],fill=(255,0,0) if y%(st*2)==0 else (255,150,150));d.text((0,y*k),str(y),fill=(0,0,255))
 d.text((40,14),f'{f} {i.width}x{i.height}',fill=(0,120,0));I.append(j)
R=[I[k:k+c] for k in range(0,len(I),c)];H=[max(i.height for i in r) for r in R];s=Image.new('RGB',(W*c,sum(H)));y=0
for r,h in zip(R,H):
 for k,i in enumerate(r):s.paste(i,(k*W,y))
 y+=h
s.save(o,quality=88);print(s.size)
