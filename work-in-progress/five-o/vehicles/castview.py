"""python castview.py NAME ["(x,y,z)" camera] : the four saved levels of a casting side by side, faces outlined, and its patches in colors -> five-o-sheets/cv_NAME.jpg"""
import sys,numpy as np,pyvista as pv
from PIL import Image
n=sys.argv[1];d=np.load(f'cast/{n}.npz');rng=np.random.default_rng(3);pal=rng.uniform(.25,1,(999,3));o=Image.new('RGB',(2000,1300),'white')
cam=eval(sys.argv[2]) if len(sys.argv)>2 else (900,-1000,350);foc=(d['V0'].min(0)+d['V0'].max(0))/2
for l in range(5):
 k=l if l<4 else 0;V,F,C=d[f'V{k}'],d[f'F{k}'],d[f'C{k}'];p=pv.Plotter(off_screen=True,window_size=(1000,750));m=pv.PolyData(V.astype(float),np.c_[np.full(len(F),3),F].ravel());p.set_background('white')
 if l==4:m['c']=(pal[C%999]*255).astype(np.uint8);p.add_mesh(m,scalars='c',rgb=True)
 else:p.add_mesh(m,color='#a0a2a6',show_edges=l>0,edge_color='#303030',line_width=.6,smooth_shading=True,split_sharp_edges=True,feature_angle=38)
 p.camera.position=np.array(cam);p.camera.focal_point=foc;p.camera.up=(0,0,1);p.camera.view_angle=26;p.screenshot('@SHEETS@/_t.png');p.close();im=Image.open('@SHEETS@/_t.png').convert('RGB')
 if l in(0,1):o.paste(im,(l*1000,0))
 else:o.paste(im.resize((667,500)),((l-2)*667,780))
o.save(f'@SHEETS@/cv_{n}.jpg',quality=90)
