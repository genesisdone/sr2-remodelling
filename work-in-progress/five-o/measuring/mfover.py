"mfover.py CAST.npz[,CAST2.npz] views OUT : castings (engine mm) through the solved cameras of the photos. photo | model | photo with the model's outline and creases in red"
import sys,numpy as np,pyvista as pv,cv2 as cv
from mfh import best,nq,zt,Ro,cx
S='@PHOTOS@/single/manifold_new';F=dict(A='',B='_b',C='_c')
def view(meshes,v):
 im=cv.imread(S+F[v]+'.png');h,w=im.shape[:2];k='ABC'.index(v);c=best.x[nq+9*k:nq+9*k+9];R=Ro.from_rotvec(c[:3]).as_matrix();t=c[3:6];f=c[6];px,py=np.array(cx[v])+c[7:9]
 off=np.array([0,-239.5,308-zt]);C=-R.T@t+off;p=pv.Plotter(off_screen=True,window_size=(w,h));p.set_background('#b5b0a6')
 for V,F_,col in meshes:p.add_mesh(pv.PolyData(np.asarray(V,float),np.c_[np.full(len(F_),3),F_].ravel()),color=col,smooth_shading=True,split_sharp_edges=True,feature_angle=35,specular=.5,specular_power=18)
 p.remove_all_lights();[p.add_light(pv.Light(position=q,intensity=i,light_type='camera light')) for q,i in(((-1.2,1.6,.6),.8),((1.5,.4,.8),.4),((0,-1.4,.7),.3))]
 p.camera.position=C;p.camera.focal_point=C+R[2]*1000;p.camera.up=-R[1];p.camera.view_angle=float(np.degrees(2*np.arctan(h/2/f)));p.camera.SetWindowCenter(-2*(px-w/2)/w,2*(py-h/2)/h);p.camera.clipping_range=(50,9000)
 o=p.screenshot(return_img=True)[:,:,::-1].copy();p.close();return im,o
def sheet(meshes,views,out,box=None):
 r=[]
 for v in views:
  im,o=view(meshes,v);e=cv.Canny(o,60,140);m=np.clip(im.astype(float)*1.35,0,255).astype(np.uint8);m[e>0]=(0,0,255);q=[im,o,m]
  if box and v in box:x0,y0,x1,y1=box[v];q=[i[y0:y1,x0:x1] for i in q]
  s=1000/q[0].shape[0];q=[cv.resize(i,None,fx=s,fy=s,interpolation=cv.INTER_CUBIC) for i in q];r.append(np.hstack(q))
 w=max(i.shape[1] for i in r);cv.imwrite(out,np.vstack([cv.copyMakeBorder(i,0,6,0,w-i.shape[1],cv.BORDER_CONSTANT) for i in r]),[1,88])
if __name__=='__main__':
 M=[]
 for f,c in zip(sys.argv[1].split(','),('#4a4b4e','#c4c6c8')):d=np.load(f);M.append((d['V0'],d['F0'],c))
 b=dict(A=(80,20,1000,1062),B=(70,80,650,720),C=(400,40,980,690));sheet(M,sys.argv[2],sys.argv[3],b)
