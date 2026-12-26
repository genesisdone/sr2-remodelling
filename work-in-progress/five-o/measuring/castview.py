"""python castview.py OUT NAME level "eye" "target" fov [edges] : a saved casting drawn close up, faces as they are"""
import sys,numpy as np,pyvista as pv
o,n,l,e,t,f=sys.argv[1:7];z=np.load('@MODELS@/Vehicles/cast/'+n+'.npz');V,F=z['V'+l],z['F'+l]
m=pv.PolyData(V.astype(float),np.c_[np.full(len(F),3),F].ravel()).compute_normals(split_vertices=True,feature_angle=35.)
p=pv.Plotter(off_screen=True,window_size=(1100,800));p.set_background('#b8b2a6');p.add_mesh(m,color='#8a8c90',smooth_shading=False if 0 else True,show_edges=len(sys.argv)>7,edge_color='#c03020',specular=.2)
p.camera.position=eval(e);p.camera.focal_point=eval(t);p.camera.up=(0,0,1);p.camera.view_angle=float(f);p.screenshot(o);print(o,len(F))
