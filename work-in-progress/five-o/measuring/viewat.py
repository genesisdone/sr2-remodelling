"viewat.py OUT MODEL PHOTO 'fx,fy,fz' 'ux,uy,uz' pattern... : photo beside the model seen from exactly that side"
import sys,re,fnmatch,json,numpy as np,cv2
sys.path.insert(0,'@TOOL@/checks');import pose_check as p
out,m,ph,f,u,*pat=sys.argv[1:];z=np.load(f'@TEMP@/chk/{m}_0.npz');T=z['T'].astype(float);N=[re.sub('~.*','',str(n)) for n in z['N']]
pos=[k for k in pat if k[0]!='!'];neg=[k[1:] for k in pat if k[0]=='!'];S={n:any(fnmatch.fnmatch(n,k) for k in pos) and not any(fnmatch.fnmatch(n,k) for k in neg) for n in set(N)};T=T[[S[n] for n in N]]
f=np.array([float(v) for v in f.split(',')]);u=np.array([float(v) for v in u.split(',')]);d=-f/np.linalg.norm(f);y=-(u-d*(u@d));y/=np.linalg.norm(y);R=np.array([np.cross(y,d),y,d])
c=(T.reshape(-1,3).min(0)+T.reshape(-1,3).max(0))/2;T=(T-c);T/=np.linalg.norm(T.reshape(-1,3),axis=1).max()*2
q,Z=p.seen(T,R,.15);h=900;q=p.place(q,h);P=T@R.T;nn=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-12;L=np.array([-.4,-.7,-.6]);L/=np.linalg.norm(L);g=70+165*np.clip(np.where(nn[:,2]<0,1,-1)*(nn@L),0,1)
im=np.full((h,h,3),235,np.uint8);K=np.round(q*16).astype(np.int32)
for i in np.argsort(-Z.max(1)):cv2.fillConvexPoly(im,K[i],(int(g[i]),)*3,lineType=cv2.LINE_AA,shift=4)
i=cv2.imread('@PHOTOS@/single/'+ph+'.png');i=cv2.resize(i,(int(i.shape[1]*h/i.shape[0]),h));print(i.shape,cv2.imread('@PHOTOS@/single/'+ph+'.png').shape);cv2.imwrite(out,np.hstack([i,im]))
