"""paints.py OUT NAME [part slug...] : pictures photo|part|turned from proof/paint, 2 columns, 12 a page (OUT_0.jpg ...)"""
import sys,glob,os
from PIL import Image,ImageDraw
V="@MODELS@/Vehicles/";o_,n,*W=sys.argv[1:];F=[f for f in sorted(glob.glob(f'{V}{n}/R1/proof/paint/*.jpg')) if not W or any(w in os.path.basename(f) for w in W)]
k_=10
for p in range(0,len(F),k_):
 G=F[p:p+k_];o=Image.new('RGB',(2000,350*((len(G)+1)//2)),'#222');d=ImageDraw.Draw(o)
 for k,f in enumerate(G):i=Image.open(f).convert('RGB');i.thumbnail((994,334));o.paste(i,(k%2*1000,k//2*350+14));d.text((k%2*1000+4,k//2*350+1),os.path.basename(f)[:-4],fill='white')
 o.save(f'@SHEETS@/{o_}_{p//k_}.jpg',quality=90)
print(len(F))
