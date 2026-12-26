"measure on the solved photos: tri({photo:px,...}) -> mm ; on(photo,px,axis,value) -> mm ; over(meshes,photos,out)"
import numpy as np,cv2 as cv
from plsolve import *
x_=np.load('plsolve.npz')['x']
CAM={v:x_[nq+9*ph.index(v):][:9] for v in ph}
def ray(v,p):
 c=CAM[v];R=Ro.from_rotvec(c[:3]).as_matrix();d=R.T@np.r_[(np.array(p,float)-np.array(W[v])/2-c[7:9])/c[6],1];return -R.T@c[3:6],d/np.linalg.norm(d)
def tri(o):
 A=np.zeros((3,3));b=np.zeros(3)
 for v,p in o.items():c,d=ray(v,p);M=np.eye(3)-np.outer(d,d);A+=M;b+=M@c
 X=np.linalg.solve(A,b);return X.round(1),max(np.hypot(*(pr(CAM[v],X,v)[0]-p)) for v,p in o.items()).round(1)
def on(v,p,a,q):c,d=ray(v,p);return (c+d*(q-c[a])/d[a]).round(1)
def over(meshes,photos,out,box={},sc=1.):
 import pyvista as pv;r=[]
 for v in photos:
  im=cv.imread(S+v+'.png');h,w=im.shape[:2];c=CAM[v];R=Ro.from_rotvec(c[:3]).as_matrix();px,py=np.array(W[v])/2+c[7:9]
  p=pv.Plotter(off_screen=True,window_size=(w,h));p.set_background('#b5b0a6')
  for V,F_,col in meshes:p.add_mesh(pv.PolyData(np.asarray(V,float),np.c_[np.full(len(F_),3),F_].ravel()),color=col,smooth_shading=True,split_sharp_edges=True,feature_angle=35,specular=.4,specular_power=18)
  p.remove_all_lights();[p.add_light(pv.Light(position=q,intensity=i,light_type='camera light')) for q,i in(((-1.2,1.6,.6),.8),((1.5,.4,.8),.4),((0,-1.4,.7),.3))]
  C=-R.T@c[3:6];p.camera.position=C;p.camera.focal_point=C+R[2]*1000;p.camera.up=-R[1];p.camera.view_angle=float(np.degrees(2*np.arctan(h/2/c[6])));p.camera.SetWindowCenter(-2*(px-w/2)/w,2*(py-h/2)/h);p.camera.clipping_range=(50,20000)
  o=p.screenshot(return_img=True)[:,:,::-1].copy();p.close();e=cv.Canny(o,60,140);m=np.clip(im.astype(float)*1.25,0,255).astype(np.uint8);m[e>0]=(0,0,255);q=[im,o,m]
  if v in box:x0,y0,x1,y1=box[v];q=[i[y0:y1,x0:x1] for i in q]
  s=900/q[0].shape[1]*sc;r.append(np.hstack([cv.resize(i,None,fx=s,fy=s,interpolation=cv.INTER_AREA) for i in q]))
 w=max(i.shape[1] for i in r);cv.imwrite(out,np.vstack([cv.copyMakeBorder(i,0,6,0,w-i.shape[1],cv.BORDER_CONSTANT) for i in r]),[1,88])
