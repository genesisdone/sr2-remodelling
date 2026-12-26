"""python posesheet.py NAME "part"... : the pose pictures of these parts under each other, modelling-temp/c.jpg"""
import sys,re,glob,cv2 as cv,numpy as np
I=[]
for p in sys.argv[2:]:I+=[cv.imread(f) for f in sorted(glob.glob(f'{sys.argv[1]}/R1/proof/pose/{re.sub(r"\W+","_",p)}_?.jpg'))]
I+=[np.full_like(I[0],235)]*(len(I)%2);cv.imwrite('@TEMP@/c.jpg',np.vstack([np.hstack(I[k:k+2]) for k in range(0,len(I),2)]))
