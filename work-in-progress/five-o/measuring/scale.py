"solved photos with a mm grid through a chosen plane: scale.py OUT photo:axis=value ..."
import sys,cv2,numpy as np
from pl import *
o=[]
for a in sys.argv[2:]:
 v,q=a.split(':');ax,val=q.split('=');ax='xyz'.index(ax);im=cv2.imread(f'@PHOTOS@/single/plenum_{v}.png');c=CAM[v];R=Ro.from_rotvec(c[:3]).as_matrix()
 def P(p):
  p=R@np.asarray(p,float)+c[3:6];return p[:2]/p[2]*c[6]+(np.array(W[v])/2+c[7:9])
 b=[k for k in range(3) if k!=ax]
 for t in range(-160,221,10):
  for m,n in(b,b[::-1]):
   L=[]
   for s in range(-160,221,20):
    p=np.zeros(3);p[ax]=float(val);p[m]=t;p[n]=s;L.append(P(p))
   L=np.array(L).round().astype(int);cv2.polylines(im,[L.reshape(-1,1,2)],False,(0,0,255) if t%50==0 else (0,220,255),1)
   if t%50==0:
    for k in range(4,len(L)-3,5):
     if 0<L[k][0]<im.shape[1] and 0<L[k][1]<im.shape[0]:cv2.putText(im,'xyz'[m]+str(t),tuple(int(i) for i in L[k]),0,.5,(255,255,255),2);cv2.putText(im,'xyz'[m]+str(t),tuple(int(i) for i in L[k]),0,.5,(200,0,0),1)
 o.append(im)
w=max(i.shape[1] for i in o);h=max(i.shape[0] for i in o);o=[cv2.copyMakeBorder(i,0,h-i.shape[0],0,w-i.shape[1],0) for i in o];o+=[0*o[0]]*(len(o)%2)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)]))
