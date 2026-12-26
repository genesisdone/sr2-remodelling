"model through the solved camera of head_in_car.png, beside the photo"
import numpy as np,cv2,pyvista as pv
import carsolve as cs
from scipy.spatial.transform import Rotation as Ro
c=cs.b.x if hasattr(cs,'b') else np.load('carcam.npy');im=cv2.imread('@PHOTOS@/single/head_in_car.png');h,w=im.shape[:2]
d=np.load('@TEMP@/chk/V8Intake_0.npz');T=d['T']*1000-np.array([0,-209.5,431.]);K=d['N'].astype(str)
print(len(c),cs.proj(c,[[0,0,0.]]))
R=Ro.from_rotvec(c[:3]).as_matrix();p=pv.Plotter(off_screen=True,window_size=(w,h));p.set_background('#b7b2a8')
P=[('bolt','#c9a94a'),('intakebody','#26272a'),('crossover','#b9bcc0'),('coil','#26272b'),('rail','#9aa0a6'),('cable','#303034'),('crash','#303034'),('canister','#d8d6cc'),('lever','#8a7a50'),('intakehead','#a8a59d'),('throttle','#9a968c'),('return','#6d625a'),('hose','#222222'),('port','#222222')]
for q in np.unique(K):
 g=T[K==q].reshape(-1,3);m=pv.PolyData(g,np.c_[np.full(len(g)//3,3),np.arange(len(g)).reshape(-1,3)].ravel()).clean();p.add_mesh(m,color=next((a for k,a in P if q.startswith(k) or k=='bolt' and k in q),'#77797d'),smooth_shading=True,split_sharp_edges=True,feature_angle=35)
C=-R.T@c[3:6];p.camera.position=C;p.camera.focal_point=C+R.T@[0,0,1000.];p.camera.up=R.T@[0,-1.,0];p.camera.view_angle=float(np.degrees(2*np.arctan(h/2/c[6])));p.camera.clipping_range=(50,8000)
sx,sy=(c[7],c[8]) if len(c)>8 else (0,0);p.camera.SetWindowCenter(-2*sx/w,2*sy/h);a=p.screenshot(None,return_img=True)[:,:,::-1]
s=np.s_[150:900,80:1100];cv2.imwrite('lists/incar.jpg',np.hstack([im[s],a[s]]))
