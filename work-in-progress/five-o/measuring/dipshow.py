import numpy as np,cv2,sys
from dipshape import *
S='@PHOTOS@/single/'
f=np.load(f'dipshape_{sys.argv[1]}.npz');P,uc,E,V=unpack(f['x']);C=curve(P);c0=C.mean(0);o=[]
off=dict(v1=(0,0),v2=(820,0),v3=(0,620),v4=(820,620))
for i,n in enumerate(W):
    im=cv2.resize(cv2.imread(S+f'shop_3w7z6754ea_{i+1}.png'),(820,615),interpolation=cv2.INTER_CUBIC);q=cam(C,V[6*i:6*i+6],c0)+M[n]-off[n];cv2.polylines(im,[np.int32(q)],0,(0,0,255),2);e=cam(E[None],V[6*i:6*i+6],c0)[0]+M[n]-off[n];cv2.circle(im,tuple(int(a) for a in e),6,(255,0,0),2);o.append(im)
im=cv2.resize(cv2.imread(S+'engineside_left.png'),(1692,1320),interpolation=cv2.INTER_CUBIC)
for pat,m,c in(('manifold0','V8Engine',(0,255,0)),('head0','V8Engine',(255,255,0)),('mountbody0','V8Block',(255,0,255))):
    T=mesh(m,pat+'$');q=pr(T.reshape(-1,3)).reshape(-1,3,2);k=np.zeros(im.shape[:2],np.uint8);[cv2.fillConvexPoly(k,np.int32(t),255) for t in q];cn,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cv2.drawContours(im,cn,-1,c,2)
cv2.polylines(im,[np.int32(pr(C))],0,(0,0,255),3);im=im[250:1130,560:1450]
g=np.vstack([np.hstack(o[:2]),np.hstack(o[2:])]);h=g.shape[0];im=cv2.resize(im,(int(im.shape[1]*h/im.shape[0]),h));cv2.imwrite('lists/w6.jpg',np.hstack([g,im]))
print(clear(C[::8]).round(0),P.round(0))
