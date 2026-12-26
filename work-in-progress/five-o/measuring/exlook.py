import numpy as np,pyvista as pv,cv2,sys
VH='@MODELS@/Vehicles/cast/';S='@PHOTOS@/single/'
def shot(f,d,e,name,ang=30,W=1000,H=520,up=(0,0,1),z=1.):
    q=np.load(f);V,F=q['V0'].astype(float),q['F0'];m=pv.PolyData(V,np.c_[np.full(len(F),3),F].ravel()).compute_normals(split_vertices=True,feature_angle=ang)
    p=pv.Plotter(off_screen=True,window_size=(W,H));p.set_background('#e8e6e0');p.add_mesh(m,color='#8c7468',smooth_shading=True,show_edges=e,edge_color='#2040a0');c=(V.min(0)+V.max(0))/2;d=np.array(d,float);d/=np.linalg.norm(d);p.camera_position=[c+d*1500,c,up];p.camera.view_angle=11.5*z
    i=cv2.cvtColor(p.screenshot(None,return_img=True),cv2.COLOR_RGB2BGR);cv2.putText(i,f'{name} {len(F)}',(10,28),0,.8,(0,0,0),2,cv2.LINE_AA);return i
def fit(n,W=1000,H=520):
    i=cv2.imread(S+n);k=min(W/i.shape[1],H/i.shape[0]);i=cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);o=np.full((H,W,3),235,np.uint8);o[:i.shape[0],:i.shape[1]]=i;return o
if __name__=='__main__':
    a,b='bak/castold/exmanl.npz',VH+'exmanl.npz';R=[]
    for d in((1,.1,.25),(1,0,-.9)):
        for e in(0,1):R.append(np.hstack([shot(a,d,e,'OLD'),shot(b,d,e,'NEW')]))
    R.append(np.hstack([fit('exhaust_manifold1.png'),fit('shop_4w7z9431aa_1.png')]));cv2.imwrite('lists/ex1.jpg',np.vstack(R))
