import numpy as np,cv2,trimesh,pyvista as pv
from dipray import mesh
T=mesh('V8Block','(block|plug.|sidebolt.*)$');m=pv.PolyData(T.reshape(-1,3),np.c_[np.full(len(T),3),np.arange(3*len(T)).reshape(-1,3)].ravel())
p=pv.Plotter(off_screen=True,window_size=(800,800));p.add_mesh(m,color='lightgray',show_edges=True,edge_color='gray');z=np.load('dipbest.npz')['C'];p.add_mesh(pv.Spline(z,200).tube(radius=4.8),color='orange')
c=np.array([150,-174,-37.]);o=[]
for d in((1,0,.12),(.9,-.5,.9),(.4,0,1)):
    d=np.array(d)/np.linalg.norm(d);p.camera_position=[c+d*600,c,(0,0,1)];p.camera.view_angle=14;o.append(p.screenshot(None,return_img=True)[:,:,::-1])
a=cv2.imread('@PHOTOS@/single/longblock_left.png');print(a.shape);k=a[600:760,650:810];o.append(cv2.resize(k,(800,800),interpolation=cv2.INTER_CUBIC));cv2.imwrite('lists/w9.jpg',np.vstack([np.hstack(o[:2]),np.hstack(o[2:])]))
