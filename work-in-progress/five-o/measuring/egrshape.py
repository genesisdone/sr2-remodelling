import cv2,json,sys,numpy as np
from pathlib import Path
S='@PHOTOS@/single/';J=json.load(open(S+'single.json'));B=sys.argv[1]+'/mcp-Claude_Browser-blob-1798256506'
for n,f,w in(('egr_ford_a','971-jzhyif','592/13592.jpg'),('egr_ford_b','972-l6mqqp','591/13591.jpg')):
 i=cv2.imread(B+f+'.jpg');i=i[:,152:1048];cv2.imwrite(S+n+'.png',i);J[n]=dict(file=S+n+'.png',source='https://www.ford.com/parts/product/images/photo-images/'+w,shows="Ford's own picture of the exhaust gas return pipe 3W7Z-9D477-BA, whole part, side "+n[-1],size=[i.shape[1],i.shape[0]])
json.dump(J,open(S+'single.json','w'),indent=1)
def line(n):
 "Middle line of the pipe on its plain photo, in order from the threaded collar to the union nut, with the half width."
 i=cv2.imread(S+n+'.png');s=900/i.shape[1];i=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);m=(i.min(2)<225).astype('u1');k,l,st,_=cv2.connectedComponentsWithStats(m);m=(l==1+st[1:,4].argmax()).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));m=cv2.medianBlur(m,9)
 d=cv2.distanceTransform(m,cv2.DIST_L2,5);from skimage.graph import route_through_array as r
 return i,m,d
