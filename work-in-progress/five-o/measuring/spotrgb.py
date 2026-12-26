"""spotrgb.py NAME : middle color of every spot on its photo"""
import json,sys,glob,os
import numpy as np
from PIL import Image
S='@PHOTOS@/single/';n=sys.argv[1];d=json.load(open(f'partfin/{n}.json',encoding='utf8'));D={p['part']:p for p in json.load(open(f'{n}/R1/drawings.json',encoding='utf8'))['parts']}
for k,v in d.items():
 for e in v if isinstance(v,list) else []:
  f=e.get('photo') or D[k]['match'].get('photo') or '';g=next((x for x in(f,S+f+'.png',S+f+'.jpg',S+f) if os.path.isfile(x)),None)
  if not g:print(k,'?',f);continue
  i=np.asarray(Image.open(g).convert('RGB'),float);x0,y0,x1,y1=[int(round(q)) for q in e['px']];q=i[y0:y1,x0:x1].reshape(-1,3);print(f"{k:32s} {str(e['on'])[:40]:40s} {np.median(q,0).round().astype(int)} {e['shine']}")
