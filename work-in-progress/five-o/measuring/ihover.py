import cv2,numpy as np,json
S='@PHOTOS@/single/';i=cv2.imread(S+'intake_head.png');s=1500/i.shape[1];im=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
MY,AXZ=np.load('ihorg.npy') if 0 else (None,None)
z=np.load('@TEMP@/chk/V8Intake_0.npz');T=z['T']*1000;N=z['N'].astype(str)
h=T[N=='intakehead'].reshape(-1,3);b=T[N=='butterfly'].reshape(-1,3);c=(b.max(0)+b.min(0))/2;o=np.array([0,c[1],c[2]]);print('axis',o)
keep=[k for k in np.unique(N) if k in('intakehead','throttle','idlebody','idlemotor','idlenipple','idlecollar','idleplug','idlepipe','idlecap','canister','returnbody','returnstem','returnbridge','returnnut_hex','sensor','sensorbody','sensorplug','portbig','portsmall','bracketstud_hex','studthread','flangelabel')or k.startswith('sensorbolt')]
c=np.load('ihcam.npz')
O=np.array([(-108,0,40),(-6,118.6,-6),(-54.5,50.4,-59.6),(-108,0,-50),(-40,46.6,26),(38,31,37),(148.5,54,20),(148.5,54,-20),(212.5,0,0),(-68,0,-4)],float)
P=np.array([(1325,300),(855,845),(1075,683),(1262,605),(1003,585),(708,465),(245,603),(248,712),(22,395),(1150,440)],float)
best=None
for f in range(1200,9000,200):
 K=np.array([[f,0,750],[0,f,457],[0,0,1.]]);ok,r,t=cv2.solvePnP(O,P,K,None,flags=cv2.SOLVEPNP_SQPNP);ok,r,t=cv2.solvePnP(O,P,K,None,r,t,True)
 q=cv2.projectPoints(O,r,t,K,None)[0][:,0];e=np.sqrt(((q-P)**2).sum(1))
 if best is None or e.mean()<best[0]:best=(e.mean(),f,r,t,e,K)
e,f,r,t,E,K=best;R=cv2.Rodrigues(r)[0];C=(-R.T@t).ravel();print(e,f,C/np.linalg.norm(C),E.round())
np.savez('ihcam.npz',K=K,r=r,t=t)
W=(T-o).reshape(-1,3);uv=cv2.projectPoints(W,r,t,K,None)[0][:,0].reshape(-1,3,2);D=(R@W.T+t)[2].reshape(-1,3).mean(1)
out=im.copy();cl=np.zeros_like(im);m=np.isin(N,keep);n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-9
for k in sorted(np.flatnonzero(m),key=lambda k:-D[k]):
 g=int(60+180*max(0,n[k]@np.array([-.3,.5,.81])));cv2.fillPoly(cl,[np.round(uv[k]).astype(np.int32)],(g,g,g))
ed=cv2.Canny(cl,60,140);out[cv2.dilate(ed,np.ones((2,2)))>0]=(0,0,255);cv2.imwrite('lists/iho.jpg',np.vstack([out,cl]))
