import sys;sys.path.insert(0,'@TOOL@/checks');import numpy as np,pyvista as pv
from topology_check import load
L=[]
for a in sys.argv[2:]:
 f,x,y,z,r,ex,ey,ez=a.split(',');c=np.array([float(x),float(y),float(z)]);r=float(r);V,F,_,_=load(f);F=np.asarray(F);k=np.linalg.norm(V[F].mean(1)-c,axis=1)<r
 p=pv.Plotter(off_screen=True,window_size=(600,560));p.add_mesh(pv.PolyData(V,np.c_[np.full(k.sum(),3),F[k]].ravel()),color='w',show_edges=True,edge_color='navy',line_width=2)
 e=np.array([float(ex),float(ey),float(ez)]);p.camera.focal_point=c;p.camera.position=c+e/np.linalg.norm(e)*r*4;p.camera.view_angle=26;p.camera.up=(0,1,0) if abs(e[1])<.9*np.linalg.norm(e) else (0,0,1);L.append(p.screenshot(None,return_img=True));p.close()
from PIL import Image
Image.fromarray(np.concatenate(L,1)).save(sys.argv[1])
