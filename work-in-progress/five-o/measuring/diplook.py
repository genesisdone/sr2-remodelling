import numpy as np,cv2,pyvista as pv
from dipray import mesh
from dipshape import *
col=dict(diphandle='#d8b830',dipcork='#d8b830',dipbolt='#c8c8c0',dipseal='#a04030')
def pd_(T):return pv.PolyData(T.reshape(-1,3),np.c_[np.full(len(T),3),np.arange(3*len(T)).reshape(-1,3)].ravel()).clean(tolerance=1e-6)
def add(p,pat,m,c,e=False,o=1):
    T=mesh(m,pat)
    if len(T):p.add_mesh(pd_(T).compute_normals(split_vertices=True,feature_angle=35),color=c,show_edges=e,edge_color='#b03020',opacity=o)
P=np.load('dipcam.npy');R,_=cv2.Rodrigues(P[:3]);t=P[3:6];cc=-R.T@t
def scene(p,e=False,rest=True):
    for k in('diptube','dipfoot','dipmouth','dipcliparm','dipclip$'):add(p,k+('' if '$' in k else '$'),'V8Engine','#303234',e)
    for k in('diphandle','dipcork','dipbolt','dipseal'):add(p,k,'V8Engine',col[k],e)
    if rest:add(p,'(head0|coverlip0|cover0|cbolt)','V8Engine','#9a9a98');add(p,'manifold0','V8Engine','#8a5040');add(p,'(block|mountbody0|sidebolt|mountfoot)','V8Block','#707478')
o=[]
p=pv.Plotter(off_screen=True,window_size=(846,660));p.set_background('#d8d4c8');scene(p);p.camera.position=cc;p.camera.focal_point=cc+R[2]*1000;p.camera.up=-R[1];p.camera.view_angle=2*np.degrees(np.arctan(660/P[6]));o.append(cv2.cvtColor(p.screenshot(None,return_img=True),cv2.COLOR_RGB2BGR))
o.append(cv2.resize(cv2.imread('@PHOTOS@/single/engineside_left.png'),(846,660),interpolation=cv2.INTER_CUBIC))
z=np.load('dipbest.npz');c=np.array([335,-272,165.])
for c,dd,w in((np.array([335,-270,165.]),(1,.25,.1),13),(np.array([335,-270,165.]),(.7,.1,-.7),13)):
    d=np.array(dd)/np.linalg.norm(dd);p=pv.Plotter(off_screen=True,window_size=(846,660));p.set_background('#d8d4c8');scene(p,True);p.camera_position=[c+d*500,c,(0,0,1)];p.camera.view_angle=w;o.append(cv2.cvtColor(p.screenshot(None,return_img=True),cv2.COLOR_RGB2BGR))
_,uc,E,V=unpack(z['x']);C=curve(z['P'])
for i in(0,3):
    v=V[6*i:6*i+6];Q=Ro.from_rotvec(v[:3]).as_matrix();p=pv.Plotter(off_screen=True,window_size=(846,660));p.set_background('white');scene(p,rest=False);a=C.mean(0);p.camera_position=[a+Q[2]*1500,a,Q[1]];p.camera.view_angle=18;o.append(cv2.cvtColor(p.screenshot(None,return_img=True),cv2.COLOR_RGB2BGR));o.append(cv2.resize(cv2.imread(f'@PHOTOS@/single/shop_3w7z6754ea_{i+1}.png'),(846,660)))
cv2.imwrite('lists/w7.jpg',np.vstack([np.hstack(o[k:k+2]) for k in(0,2,4,6)]))
