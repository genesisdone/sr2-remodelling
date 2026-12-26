"""python sidebyside.py OUT.jpg "photo;casting[+casting2];(camera x,y,z);(up)[;zoom]" ... : each photo beside the casting (cast/NAME.npz, near level) seen from the same side."""
import sys,json,numpy as np,pyvista as pv
from PIL import Image,ImageDraw
J=json.load(open('@PHOTOS@/single/single.json',encoding='utf8'));R=[]
for a in sys.argv[2:]:
 q=a.split(';');i=Image.open(J[q[0]]['file']).convert('RGB');cam=np.array(eval(q[2]),float);up=eval(q[3]);p=pv.Plotter(off_screen=True,window_size=(940,700));p.set_background('white');L=[]
 for n in q[1].split('+'):
  d=np.load(f'cast/{n}.npz');V,F=d['V0'].astype(float),d['F0'];L.append(V);p.add_mesh(pv.PolyData(V,np.c_[np.full(len(F),3),F].ravel()),color='#6a6c70',smooth_shading=True,split_sharp_edges=True,feature_angle=38,specular=.6,specular_power=22)
 V=np.concatenate(L);c=(V.min(0)+V.max(0))/2;s=np.linalg.norm(V.max(0)-V.min(0));p.camera.focal_point=c;p.camera.position=c+cam/np.linalg.norm(cam)*s*2.4;p.camera.up=up;p.camera.view_angle=24/(float(q[4]) if len(q)>4 else 1);p.screenshot('@SHEETS@/_s.png');p.close()
 m=Image.open('@SHEETS@/_s.png').convert('RGB');k=min(940/i.width,700/i.height);i=i.resize((int(i.width*k),int(i.height*k)),3);r=Image.new('RGB',(1900,720),'white');r.paste(i,(0,20));r.paste(m,(960,20));ImageDraw.Draw(r).text((4,4),a,fill='red');R.append(r)
o=Image.new('RGB',(1900,720*len(R)))
for k,r in enumerate(R):o.paste(r,(0,720*k))
o.save(sys.argv[1],quality=88);print(o.size)
