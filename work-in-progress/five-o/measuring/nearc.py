"nearc.py OUT FILE,level,x,y,z,r,ex,ey,ez ...  part of a casting close up (npz)"
import sys,numpy as np,pyvista as pv
from PIL import Image
VC="@MODELS@/Vehicles/cast/"
L=[]
for a in sys.argv[2:]:
 f,l,*q=a.split(',');q=np.array(q,float);c,r,e=q[:3],q[3],q[4:];z=np.load(('bak/castold/'+f[4:] if f.startswith('old:') else VC+f)+'.npz');V,F=z['V'+l].astype(float),z['F'+l]
 p=pv.Plotter(off_screen=True,window_size=(760,700));p.add_mesh(pv.PolyData(V,np.c_[np.full(len(F),3),F].ravel()),color='w',show_edges=True,edge_color='navy',line_width=1.5)
 p.camera.focal_point=c;p.camera.position=c+e/np.linalg.norm(e)*r*5;p.camera.view_angle=23;p.camera.up=(0,0,1);p.camera.clipping_range=(r,r*40);L.append(p.screenshot(None,return_img=True));p.close()
Image.fromarray(np.concatenate(L,1)).save(sys.argv[1])
