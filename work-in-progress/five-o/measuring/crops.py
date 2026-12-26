import cv2,numpy as np
def c(n,x0,y0,x1,y1,s,step=20,g=1.35):
 i=cv2.imread(f'@PHOTOS@/single/plenum_{n}.png')[y0:y1,x0:x1];i=np.clip(255*(i/255.)**(1/g)*1.1,0,255).astype(np.uint8);i=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
 for x in range((x0//step+1)*step,x1,step):cv2.line(i,(int((x-x0)*s),0),(int((x-x0)*s),i.shape[0]),(0,255,255),1);cv2.putText(i,str(x),(int((x-x0)*s)+2,12),0,.42,(0,255,0),1)
 for y in range((y0//step+1)*step,y1,step):cv2.line(i,(0,int((y-y0)*s)),(i.shape[1],int((y-y0)*s)),(0,255,255),1);cv2.putText(i,str(y),(2,int((y-y0)*s)-2),0,.42,(0,255,0),1)
 cv2.putText(i,n,(5,i.shape[0]-8),0,.8,(255,255,255),2);return i
def row(o):h=max(i.shape[0] for i in o);return np.hstack([cv2.copyMakeBorder(i,0,h-i.shape[0],0,8,0) for i in o])
