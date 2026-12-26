import cv2 as cv,numpy as np,glob,sys,os
S='@PHOTOS@/single/';I=[]
for k in sys.argv[2:]:
 for f in sorted(glob.glob(S+f'shop_{k}_?.png')) or glob.glob(S+k+'.*'):
  i=cv.imread(f);h=300;i=cv.resize(i,(400,h)) if i.shape[1]*3==i.shape[0]*4 else cv.copyMakeBorder(cv.resize(i,None,fx=min(400/i.shape[1],h/i.shape[0]),fy=min(400/i.shape[1],h/i.shape[0])),0,0,0,0,0)
  c=np.full((h,400,3),200,np.uint8);c[:min(h,i.shape[0]),:min(400,i.shape[1])]=i[:h,:400];cv.putText(c,os.path.basename(f)[:-4].replace('shop_',''),(4,14),0,.45,(0,0,255),1);I.append(c)
n=6;I+=[np.full((300,400,3),200,np.uint8)]*(-len(I)%n);cv.imwrite(sys.argv[1],np.vstack([np.hstack(I[k:k+n]) for k in range(0,len(I),n)]))
