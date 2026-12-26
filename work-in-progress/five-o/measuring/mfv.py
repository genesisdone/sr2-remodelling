"mfv.py OUT 'patterns' x,y,z [zoom] : pieces of V8Intake from the direction of the manifold photo, beside it"
import sys,fnmatch,numpy as np,pyvista as pv
from PIL import Image
out,pat,cam=sys.argv[1],sys.argv[2].split(','),np.array(eval(sys.argv[3]),float);zoom=float(sys.argv[4]) if len(sys.argv)>4 else 1.
z=np.load('@TEMP@/chk/V8Intake_0.npz',allow_pickle=True);T=z['T']*1000;N=z['N'].astype(str);k=np.array([any(fnmatch.fnmatchcase(n,p) for p in pat) for n in N])
p=pv.Plotter(off_screen=True,window_size=(1024,1062));p.set_background('#b5b0a6')
for n in np.unique(N[k]):
 V=T[N==n];m=pv.PolyData(V.reshape(-1,3),np.c_[np.full(len(V),3),np.arange(3*len(V)).reshape(-1,3)].ravel()).clean(tolerance=1e-6);p.add_mesh(m,color='#c9ccd0' if n.startswith('cross') else '#d9b45a' if 'bush' in n else '#4a4b4e',smooth_shading=True,split_sharp_edges=True,feature_angle=38,specular=.5,specular_power=20)
V=T[k].reshape(-1,3);c=(V.min(0)+V.max(0))/2;s=np.linalg.norm(np.ptp(V,axis=0));p.camera.focal_point=c;p.camera.position=c+cam/np.linalg.norm(cam)*s*2.2;p.camera.up=(0,0,1);p.camera.view_angle=26/zoom;p.screenshot(out+'.png');p.close()
a=Image.open('@PHOTOS@/single/manifold_new.png').convert('RGB');b=Image.open(out+'.png').convert('RGB');W=Image.new('RGB',(2058,1062),'white');W.paste(a,(0,0));W.paste(b,(1034,0));W.save(out+'.jpg',quality=90);print(sorted({n for n in N}))
