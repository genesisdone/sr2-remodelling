import cv2,numpy as np
from scipy import ndimage as nd
a=cv2.imread('@PHOTOS@/single/alt_brackets_oem.png');s=1200/1100
P=np.array([(97,200),(480,170),(470,440),(120,487)],'f')*s
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
for i,p in enumerate(P): # middle of the light hole
 x,y=p.astype(int);w=g[y-16:y+17,x-16:x+17];cv2.imwrite(f'lists/h{i}.png',cv2.resize(w,(330,330)))
r=np.hstack([cv2.imread(f'lists/h{i}.png') for i in range(4)])
for i in range(4):cv2.drawMarker(r,(165+330*i,165),(0,0,255),0,20)
cv2.imwrite('lists/holes.png',r)
