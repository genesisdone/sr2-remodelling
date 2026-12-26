import json,sys,cv2 as cv,numpy as np
J=json.load(open('@PHOTOS@/single/single.json',encoding='utf8'));P=[k for a in sys.argv[3:] for k in (sorted(x for x in J if x.startswith(a[:-1])) if a.endswith('*') else [a])]
C=int(sys.argv[2]);W=1960//C;H=int(W*.76);S=np.full((-(-len(P)//C)*H,C*W,3),255,'uint8')
for n,k in enumerate(P):
 i=cv.imdecode(np.fromfile(J[k]['file'],'uint8'),1);f=min((W-6)/i.shape[1],(H-20)/i.shape[0]);i=cv.resize(i,None,fx=f,fy=f,interpolation=cv.INTER_AREA if f<1 else cv.INTER_CUBIC);y,x=n//C*H+18,n%C*W+3;S[y:y+i.shape[0],x:x+i.shape[1]]=i;cv.putText(S,k,(x,y-5),0,.4,(0,0,200),1,cv.LINE_AA)
cv.imwrite(sys.argv[1],S,[1,85]);print(S.shape,len(P))
