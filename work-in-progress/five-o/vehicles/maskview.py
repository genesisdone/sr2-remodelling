"""python maskview.py NAME "part"... : what paint_check measures: lamps picture, even-sky picture, and the pixels it reads -> modelling-temp/mv.jpg"""
import sys,json,numpy as np,cv2
from pathlib import Path
sys.path.insert(0,'@TOOL@/checks');import paint_check as c
d=Path(sys.argv[1])/'R1';J=c.load(d.resolve());O=d/'proof/paint';z=np.load(O/'list.npz',allow_pickle=True);T,N,o=z['T'],z['N'].astype(str),z['own'];P=[q for q in J['parts'] if q.get('pieces')];rows=[]
for i,q in enumerate(P):
 if q['part'] not in sys.argv[2:]:continue
 C=json.loads((O/(c.slug(q['part'])+'.json')).read_text())
 for e in q['paint']:
  r=[]
  for v in(0,1):
   _,m=c.mask(T,N,o==i,c.lst(e['on']),C[v]);a=c.read(O/f"{c.slug(q['part'])}_{v}.png");b=c.read(O/f"{c.slug(q['part'])}_{v}c.png");w=O/f"{c.slug(q['part'])}_{v}w.png";m=c.lit(m,c.read(w) if w.is_file() else None);k=b.copy();k[~m]=(120,40,120);L=c.look(b,m)[0] if m.sum()>150 else [0]*3;cv2.putText(k,f"{q['part']} {c.lst(e['on'])[0]} L{L[0]:.0f} n{m.sum()}",(10,30),0,.8,(255,255,255),2);r+=[a,b,k]
  rows.append(cv2.resize(np.hstack(r),None,fx=.33,fy=.33,interpolation=cv2.INTER_AREA))
cv2.imwrite('@TEMP@/mv.jpg',np.vstack(rows))
