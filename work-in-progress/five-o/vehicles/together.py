"""together.py OUT.jpg [NAME...] : the bolted-together models of the engine in one picture, each in its own color, from six sides. Off the last shape dumps."""
import sys,numpy as np,pyvista as pv
D='@TEMP@/chk/';out=sys.argv[1];names=sys.argv[2:] or['V8Block','V8Engine','V8Intake','V8Drive']
C={'V8Block':'#777777','V8Engine':'#c9b48a','V8Intake':'#5d86b8','V8Drive':'#c8693f','AutoGearbox':'#7fae7a'};H={'altcase':'#ddd'}
p=pv.Plotter(off_screen=True,shape=(2,3),window_size=(1950,1240),border=False)
M=[]
for n in names:
 d=np.load(f'{D}{n}_0.npz');T=d['T']*1000.;M.append((pv.PolyData(T.reshape(-1,3),np.c_[np.full(len(T),3),np.arange(len(T)*3).reshape(-1,3)].ravel()),C[n]))
V=[((0,-1,.12),'front'),((1,-.15,.05),'driver side'),((-1,-.15,.05),'passenger side'),((0,-.25,1),'top'),((.75,-1,.55),'corner'),((-.75,-1,.45),'corner')]
for i,(v,t) in enumerate(V):
 p.subplot(i//3,i%3);p.set_background('white')
 for m,c in M:p.add_mesh(m,color=c,smooth_shading=False,ambient=.25,diffuse=.8,specular=.1)
 v=np.array(v,float);v/=np.linalg.norm(v);f=np.array((0,-330 if abs(v[1])<.5 else -500,170.));p.camera.focal_point=f;p.camera.position=f+v*2600;p.camera.up=(0,0,1) if abs(v[2])<.9 else (0,1,0);p.camera.view_angle=17
p.screenshot(out)
