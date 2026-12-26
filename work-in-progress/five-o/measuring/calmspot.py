"""calmspot.py NAME : spots that lie across an edge shrink to the calmest window inside themselves whose tone is nearest their own middle"""
import json,sys,numpy as np
sys.path.insert(0,"@TOOL@/checks")
import paint_check as P
S='@PHOTOS@/single/';n=sys.argv[1];f=f'partfin/{n}.json';d=json.load(open(f,encoding='utf8'));own={q['part']:P.photo(q,'.')[0] for q in json.load(open(n+'/R1/drawings.json',encoding='utf8'))['parts']}
for k,E in d.items():
 for e in E if isinstance(E,list) else ():
  i=P.read((e['photo'] if '/' in e['photo'] else S+e['photo']+'.png') if e.get('photo') else own[k]);x0,y0,x1,y1=e['px'];a=P.spot(i,e['px'])
  if not P.edge(a):continue
  c=np.median(a.reshape(-1,3),0);w,h=x1-x0,y1-y0;best=None
  for s in(.75,.55,.4,.28):
   u,v=max(8,int(w*s)),max(8,int(h*s))
   if u>w or v>h:continue
   for y in range(y0,y1-v+1,max(1,v//4)):
    for x in range(x0,x1-u+1,max(1,u//4)):
     b=i[y:y+v,x:x+u]
     if P.edge(b):continue
     q=np.abs(np.median(b.reshape(-1,3),0)-c).mean()+.6*b.std((0,1)).mean()
     if best is None or q<best[0]:best=q,[x,y,x+u,y+v]
   if best:break
  print(k,e['on'],e['px'],'->',best,'middle',c)
  if best:e['px']=best[1]
json.dump(d,open(f,'w',encoding='utf8'),indent=1,ensure_ascii=False)
