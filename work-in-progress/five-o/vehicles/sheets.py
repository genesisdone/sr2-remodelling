"""python sheets.py NAME : proof/match pictures, five to a page -> modelling-temp/m_NAME_k.jpg"""
from PIL import Image,ImageDraw
import glob,sys,os
n=sys.argv[1];F=sorted(glob.glob(f'{n}/R1/proof/match/*.png'))
for k in range(0,len(F),4):
 o=Image.new('RGB',(2000,1500),'#222');d=ImageDraw.Draw(o)
 for j,f in enumerate(F[k:k+4]):
  i=Image.open(f).convert('RGB');i.thumbnail((496,1480));o.paste(i,(j*500,18));d.text((j*500+4,3),os.path.basename(f),fill='white')
 o.save(f'@TEMP@/m_{n}_{k//4}.jpg',quality=88)
print(len(F))
