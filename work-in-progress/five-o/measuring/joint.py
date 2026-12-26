import numpy as np,pyvista as pv
from PIL import Image
D="@TEMP@/chk/";O=[]
def pd(T):
 T=T.reshape(-1,3)*1000;return pv.PolyData(T,np.c_[np.full(len(T)//3,3),np.arange(len(T)).reshape(-1,3)].ravel())
b,g,e=[pd(np.load(D+n+'_0.npz')['T']) for n in('V8Block','AutoGearbox','V8Engine')]
A,B,C='#667788','#99aaaa','#bb9977'
for S,cam,f in(([(b,A),(e,C)],(0,1500,60),(0,-60,30)),([(g,B)],(0,-1500,60),(0,-60,30)),([(b,A),(e,C),(g,B)],(-1100,-300,-900),(-200,-120,0)),([(b,A),(e,C),(g,B)],(-1500,0,0),(-200,-120,0))):
 p=pv.Plotter(off_screen=True,window_size=(900,700));p.set_background('white')
 for T,c in S:p.add_mesh(T,color=c)
 p.camera.position=cam;p.camera.focal_point=f;p.camera.up=(0,0,1);p.camera.view_angle=24;O.append(Image.fromarray(p.screenshot(return_img=True)));p.close()
o=Image.new('RGB',(1800,1400))
for i,a in enumerate(O):o.paste(a,(i%2*900,i//2*700))
o.save("@SHEETS@/tmp1.jpg",quality=90)
