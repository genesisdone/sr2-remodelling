"""python partlist.py NAME : every part, which shared finishes its pieces wear, and one sheet with all their photos, a pixel ruler on each -> modelling-temp/photos.jpg"""
import sys,json,fnmatch,cv2 as cv,numpy as np
from pathlib import Path
sys.path.insert(0,'@TOOL@/checks');import paint_check as c
d=Path(sys.argv[1])/'R1';J=json.load(open(d/'drawings.json',encoding='utf8'))['parts'];I=json.load(open(d/'art/islands.json'));O=[];part=int(sys.argv[2]) if len(sys.argv)>2 else 0
for n,q in enumerate(J):
 k={}
 for v in I.values():
  if any(fnmatch.fnmatchcase(v['part'],w) for w in q['pieces']):k.setdefault(v['kind'],set()).add(v['part'])
 if not part:print(q['part'],'|',{a:sorted(b)[:6] for a,b in k.items()},'| painted' if q.get('paint') else '')
 p=c.photo(q,d)
 if not p:print('   no photo');continue
 i=c.read(p[0]);h,w=i.shape[:2];s=470/max(h,w);a=cv.resize(i,None,fx=s,fy=s,interpolation=cv.INTER_AREA if s<1 else cv.INTER_CUBIC);o=np.full((520,520,3),25,np.uint8);o[30:30+a.shape[0],40:40+a.shape[1]]=a;st=next(z for z in(5,10,20,25,50,100,200,400) if z>=max(h,w)/12)
 [cv.putText(o,str(t),(40+int(t*s),514),0,.34,(255,255,255),1) for t in range(0,w,st)];[cv.putText(o,str(t),(2,34+int(t*s)),0,.34,(255,255,255),1) for t in range(0,h,st)];cv.putText(o,q['part'][:44],(4,18),0,.5,(255,255,255),1);O.append(o)
O=O[part*12:part*12+12]
while len(O)%4:O.append(O[0]*0)
cv.imwrite('@TEMP@/photos.jpg',np.vstack([np.hstack(O[k:k+4]) for k in range(0,len(O),4)]))
