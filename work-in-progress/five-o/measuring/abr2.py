import cv2,numpy as np
a=cv2.imread('@PHOTOS@/single/alt_brackets_oem.png');s=1200/1100
P=np.array([(97,200),(480,170),(470,440),(120,487)],'f')*s+np.array([(0,2.5),(-1,3.5),(1.3,0),(2,-.5)],'f')
k=8;X0=112;S0=-48
M=np.array([(71.1,0),(-71.1,0),(-70.2,98.3),(60,98.3)],'f');Q=np.c_[(X0-M[:,0])*k,(M[:,1]-S0)*k].astype('f')
H=cv2.getPerspectiveTransform(P.astype('f'),Q);W=cv2.warpPerspective(a,H,(215*k,215*k),flags=cv2.INTER_CUBIC)
W=np.clip(W.astype('f')*1.35+12,0,255).astype('u1')
for x in range(-100,111,10):
 c=(0,200,255) if x%50 else (0,0,255);u=(X0-x)*k;cv2.line(W,(u,0),(u,W.shape[0]),c,1);cv2.putText(W,str(x),(u+2,12),0,.42,(255,255,255),1)
for y in range(-40,170,10):
 c=(0,200,255) if y%50 else (0,0,255);v=(y-S0)*k;cv2.line(W,(0,v),(W.shape[1],v),c,1);cv2.putText(W,str(y),(2,v-2),0,.42,(255,255,255),1)
cv2.imwrite('lists/abr.png',W)
