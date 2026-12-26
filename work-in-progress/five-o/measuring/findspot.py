"""findspot.py photo r g b w h [x0 y0 x1 y1] : even window of w x h whose middle color comes nearest the wanted one"""
import sys,numpy as np,cv2 as cv
from PIL import Image
n,*v=sys.argv[1:];v=[int(q) for q in v];i=np.asarray(Image.open(f'@PHOTOS@/single/{n}.png').convert('RGB'),'f');w,h=v[3:5];B=v[5:9] or[0,0,i.shape[1],i.shape[0]]
m=cv.blur(i,(w,h));s=np.sqrt(np.maximum(cv.blur(i*i,(w,h))-m*m,0)).mean(2);d=np.abs(m-np.array(v[:3])).mean(2)+1.2*s;d[:B[1]+h//2+1]=1e9;d[B[3]-h//2-1:]=1e9;d[:,:B[0]+w//2+1]=1e9;d[:,B[2]-w//2-1:]=1e9;y,x=np.unravel_index(d.argmin(),d.shape);print(n,[int(x-w//2),int(y-h//2),int(x-w//2+w),int(y-h//2+h)],m[y,x].round(),s[y,x].round(1))
