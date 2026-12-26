"""python out.py NAME level : which pieces make the outline of a far level move (corner view and the six sides)"""
import sys,numpy as np,cv2 as cv
n,l=sys.argv[1],int(sys.argv[2]);D=[np.load(f'@TEMP@/chk/{n}_{q}.npz') for q in(0,l)]
size=np.ptp(D[0]['T'].reshape(-1,3),0).max();st=size/500
for d in((1,0,0),(0,1,0),(0,0,1),(1,1,.7),(1,-1,.7),(-1,1,.7),(-1,-1,.7)):
 d=np.array(d,float);d/=np.linalg.norm(d);u=np.cross((0,0,1),d) if abs(d[2])<.9 else np.array((1.,0,0));u/=np.linalg.norm(u);w=np.cross(d,u);I=[];lo=np.min([(q['T']@np.stack([u,w],1)).reshape(-1,2).min(0) for q in D],0)-10*st;own=None
 for q in D:
  p=((q['T']@np.stack([u,w],1)-lo)/st);im=np.zeros((900,900),np.uint8);ow=np.full((900,900),-1,np.int32)
  for i,t in enumerate(np.rint(p*8).astype(np.int32)):cv.fillPoly(im,[t],1,shift=3);cv.fillPoly(ow,[t],i,shift=3)
  I.append((im,ow))
 for a,b,s in((0,1,'lost'),(1,0,'grown')):
  dist=cv.distanceTransform(1-I[b][0],cv.DIST_L2,5)*(I[a][0]>0);r=[]
  for _ in range(4):
   y,x=np.unravel_index(dist.argmax(),dist.shape);v=dist[y,x]*st/size*100
   if v<.8:break
   i=I[a][1][y,x];r.append(f"{D[a]['N'][i]} {v:.1f}% {(D[a]['T'][i].mean(0)*1000).round().astype(int).tolist()}");dist[max(0,y-25):y+25,max(0,x-25):x+25]=0
  if r:print(np.round(d,1),s,', '.join(r))
