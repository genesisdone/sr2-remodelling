"""python spotview.py NAME [part...]   every chosen color spot on its photo, enlarged with its surroundings and a pixel ruler -> modelling-temp/spots.jpg. Marks the ones that cross an edge."""
import sys,json,cv2 as cv,numpy as np
sys.path.insert(0,'@TOOL@/checks');import paint_check as c
from pathlib import Path
d=Path(sys.argv[1])/'R1';J=json.load(open(d/'drawings.json',encoding='utf8'));w=[a.lower() for a in sys.argv[2:]];I=[]
for q in J['parts']:
 if not isinstance(q.get('paint'),list) or w and not any(a in q['part'].lower() for a in w):continue
 for e in q['paint']:
  i=c.seen_on(e,q,d)[0]
  x0,y0,x1,y1=e['px'];m=max(x1-x0,y1-y0)*2+8;cx,cy=(x0+x1)/2,(y0+y1)/2;X,Y=int(max(0,cx-m)),int(max(0,cy-m));a=i[Y:int(cy+m),X:int(cx+m)];k=400/max(a.shape[:2]);a=cv.resize(a,None,fx=k,fy=k,interpolation=cv.INTER_NEAREST);o=np.full((450,430,3),25,np.uint8);o[30:30+a.shape[0],24:24+a.shape[1]]=a
  st=max(1,int(round(2*m/8)));[cv.putText(o,str(X+t),(int(24+t*k),444),0,.33,(255,255,255),1) for t in range(0,int(a.shape[1]/k),st)];[cv.putText(o,str(Y+t),(0,int(34+t*k)),0,.33,(255,255,255),1) for t in range(0,int(a.shape[0]/k),st)]
  bad=c.edge(c.spot(i,e['px']));cv.rectangle(o,(int(24+(x0-X)*k),int(30+(y0-Y)*k)),(int(24+(x1-X)*k),int(30+(y1-Y)*k)),(0,0,255) if bad else (0,255,0),2);cv.putText(o,(q['part'][:22]+' '+e['on'][0])[:44],(2,16),0,.42,(255,255,255),1);I.append(o)
while len(I)%5:I.append(I[0]*0)
cv.imwrite('@TEMP@/spots.jpg',np.vstack([np.hstack(I[k:k+5]) for k in range(0,len(I),5)]))
