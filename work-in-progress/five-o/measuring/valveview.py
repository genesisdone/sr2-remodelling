"valveview.py [level] : the exhaust return valve from the four photos' sides, beside them"
import sys,numpy as np,pyvista as pv,cv2
col=lambda q:next((v for k,v in C.items() if q.startswith(k)),'#3a3b3e')
L=sys.argv[1] if len(sys.argv)>1 else '0'
d=np.load(f'@TEMP@/chk/V8Intake_{L}.npz');T=d['T']*1000;K=d['N'].astype(str)
C=dict(canister='#c9ccd0',canistercrimp='#c9ccd0',canisterpipe='#a9acb0',returnbody='#55524e',returnbolt0='#c4c7ca',returnbolt1='#c4c7ca')
# local: x, y(towards rear), z ; global = (x, -209.5+y?, 431+z)
S='@PHOTOS@/single/';out=[]
for n,e,u in(('egrvalve_side',(-.36,.93,0),(-.93,-.36,0)),('egrvalve_below',(.24,-.8,-.55),(-.565,-.577,.589)),('egrvalve_front',(-.524,-.665,-.532),(.41,-.744,.528)),('egrvalve_top',(0,-.05,1),(-.08,-1,0))):
 p=pv.Plotter(off_screen=True,window_size=(900,900),lighting='light kit');p.set_background('white');pts=[]
 for q in np.unique(K):
  if not (q.startswith('canister') or q.startswith('returnb')):continue
  g=T[K==q].reshape(-1,3);pts.append(g);m=pv.PolyData(g,np.c_[np.full(len(g)//3,3),np.arange(len(g)).reshape(-1,3)].ravel()).clean();p.add_mesh(m,color='#c9ccd0' if q in('canister','canistercrimp') else '#a9acb0' if q=='canisterpipe' else '#c4c7ca' if 'returnbolt' in q else '#55524e' if q=='returnbody' else '#4a4b4f',smooth_shading=True,split_sharp_edges=True,feature_angle=35)
 a=np.vstack(pts);c=(a.min(0)+a.max(0))/2;e=np.array(e,float);p.camera_position=[c+e/np.linalg.norm(e)*600,c,u];p.camera.view_angle=16;p.screenshot('t.png');out.append(np.hstack([cv2.resize(cv2.imread(S+n+'.png'),(700,700)),cv2.resize(cv2.imread('t.png'),(700,700))]))
cv2.imwrite('lists/valve4.jpg',np.vstack([np.hstack(out[:2]),np.hstack(out[2:])])[:,:])
