"eng.py OUT eye(x,y,z) target fov NAMES : the engine's models together, coloured by model, without waiting for textures"
import sys,numpy as np,pyvista as pv
out,e,t,f,*N=sys.argv[1:];e=eval(e);t=eval(t);p=pv.Plotter(off_screen=True,window_size=(1500,1150),lighting='light kit');p.set_background('#b7b2a8')
P=[('bolt','#c9a94a'),('post','#c9a94a'),('intakebody','#2e2f33'),('crossover','#b9bcc0'),('coilresin','#555'),('coilplug','#8d8f93'),('coil','#26272b'),('rail','#9aa0a6'),('inj','#e88a1e'),('altarm','#3f4048'),('altshield','#3f4048'),('alt','#a9adb2'),('head','#8e9298'),('intakehead','#a8a59d'),('neck','#222226'),('block','#5b5a58'),('timing','#a3a7ab')]
for n in N:
 d=np.load(f'@TEMP@/chk/{n}_0.npz');T=d['T']*1000;K=d['N'].astype(str)
 for q in np.unique(K):
  g=T[K==q];m=pv.PolyData(g.reshape(-1,3),np.c_[np.full(len(g),3),np.arange(3*len(g)).reshape(-1,3)].ravel()).clean();c=next((c for k,c in P if q.startswith(k) or k=='bolt' and k in q),'#77797d');p.add_mesh(m,color=c,smooth_shading=True,split_sharp_edges=True,feature_angle=35,specular=.3)
p.camera_position=[e,t,(0,0,1)];p.camera.view_angle=float(f);p.screenshot(out)
