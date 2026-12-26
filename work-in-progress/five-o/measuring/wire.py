"wire.py OUT MODEL LEVEL 'fx,fy,fz' 'ux,uy,uz' pattern... : pieces with their triangle edges drawn, one tile a pattern"
import sys,re,fnmatch,numpy as np,cv2
sys.path.insert(0,'@TOOL@/checks');import pose_check as p
out,*jobs=sys.argv[1:];tiles=[];h=560
for J in jobs:
 m,l,f,u,pat=J.split('|');old=m[:3]=='old'
 if old or m=='cast':z=np.load(('@SHEETS@/bak/castold/' if old else '@MODELS@/Vehicles/cast/')+pat+'.npz');T=z['V'+l][z['F'+l]].astype(float);N=[pat]*len(T)
 else:z=np.load(f'@TEMP@/chk/{m}_{l}.npz');T=z['T'].astype(float);N=[re.sub('~.*','',str(n)) for n in z['N']]
 T=T[[any(fnmatch.fnmatch(n,k) for k in pat.split(',')) for n in N]]
 f=np.array([float(v) for v in f.split(',')]);u=np.array([float(v) for v in u.split(',')]);d=-f/np.linalg.norm(f);y=-(u-d*(u@d));y/=np.linalg.norm(y);R=np.array([np.cross(y,d),y,d])
 c=(T.reshape(-1,3).min(0)+T.reshape(-1,3).max(0))/2;T=T-c;T/=np.linalg.norm(T.reshape(-1,3),axis=1).max()*2
 q,Z=p.seen(T,R,.05);q=p.place(q,h);P=T@R.T;nn=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-12;L=np.array([-.4,-.7,-.6]);L/=np.linalg.norm(L);g=110+120*np.clip(nn@L,0,1);im=np.full((h,h,3),235,np.uint8);K=np.round(q*16).astype(np.int32)
 for i in np.argsort(-Z.max(1)):
  if nn[i,2]>0:continue
  cv2.fillConvexPoly(im,K[i],(int(g[i]),)*3,lineType=cv2.LINE_AA,shift=4);cv2.polylines(im,[K[i]],True,(150,60,20),1,cv2.LINE_AA,4)
 cv2.putText(im,f'{pat} L{l} {len(T)}',(6,18),0,.5,(0,0,200),1,cv2.LINE_AA);tiles.append(im)
n=4
while len(tiles)%n:tiles.append(tiles[0]*0+255)
cv2.imwrite(out,np.vstack([np.hstack(tiles[i:i+n]) for i in range(0,len(tiles),n)]))
