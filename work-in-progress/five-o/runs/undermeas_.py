import numpy as np
from scipy.optimize import least_squares as LS
from scipy.spatial.transform import Rotation as R
z=np.load('chk/AutoGearbox_0.npz',allow_pickle=True);N=z['N'].astype(str);t=z['T']*1000
bh=t[[n.startswith('inspect') for n in N]].reshape(-1,3);bh=(bh.min(0)+bh.max(0))/2;g=t[N=='gpan'].reshape(-1,3);print('plug',bh,'floor y',g[g[:,2]<-250][:,1].min(),'x',g[g[:,2]<-250][:,0].max())
fy=g[g[:,2]<-250][:,1].min();fx=g[g[:,2]<-250][:,0].max()
P=[((0,408,-279),(652,335),1),((80,492,-257),(605,271),1),(tuple(bh),(617,490),1),((fx-3,fy+6,-253),(541,416),2),((-fx+3,fy+6,-253),(725,421),2),((171,182,-166),(515,418),3),((-171,182,-166),(737,416),3)]
X=np.array([p[0] for p in P],float);U=np.array([p[1] for p in P],float);S=np.array([p[2] for p in P],float)[:,None]
def proj(q,Y):
 f=q[0]*1000;r=R.from_rotvec(q[1:4]).as_matrix();c=q[4:7]*1000;v=(Y-c)@r.T;return np.stack([605.5+f*v[:,0]/v[:,2],454+f*v[:,1]/v[:,2]],1),v[:,2]
a=np.linspace(0,2*np.pi,72,endpoint=False)
def tyre(q,s):
 o=[]
 for x in(s*(805-100),s*(805+100)):o.append(np.stack([0*a+x+q[9]*1000*0,q[7]*1000+332*np.cos(a),q[8]*1000+332*np.sin(a)],1))
 o.append(np.stack([0*a+s*805,q[7]*1000+338*np.cos(a),q[8]*1000+338*np.sin(a)],1));return proj(q,np.concatenate(o))[0]
def res(q,full=False):
 e=((proj(q,X)[0]-U)/S).ravel()
 L=tyre(q,1);Q=tyre(q,-1);w=np.array([L[:,1].max()-817,Q[:,1].max()-803,Q[:,0].max()-1162,Q[:,1].min()-460,L[:,0].max()-205,Q[:,0].min()-885])/np.array([4,4,4,6,12,12])
 return np.concatenate([e,w,[(q[0]-F)/.02 if F else 0]])
best=None
# camera below, looking up: image x right = -x car(local), image y down = front (-y)
base=np.array([[-1,0,0],[0,-1,0],[0,0,1.]]) # rows: cam axes in world; check handedness
base[2]=np.cross(base[0],base[1])
for F in(1.0,1.2):
 b=None
 for tilt in(-.5,-.2,.2,.5):
  r0=(R.from_euler('x',tilt)*R.from_matrix(base)).as_rotvec()
  for zc in(-1.3,-1.8):
   for sy in(-.4,0,.4):
    q=LS(res,np.r_[F or 1.1,r0,0,.3+sy,zc,.2-.4,-.1,0],x_scale=np.r_[.2,.1,.1,.1,.2,.2,.2,.1,.1,1],max_nfev=300)
    if b is None or q.cost<b.cost:b=q
 q=b.x;print('F',F,'cost %.1f f %.3f cam %s wheel y %.0f z %.0f'%(b.cost,q[0],(q[4:7]*1000).round(),q[7]*1000,q[8]*1000));print((proj(q,X)[0]-U).round(1).tolist());L=tyre(q,1);Q=tyre(q,-1);print('tyres',L.min(0).round(),L.max(0).round(),Q.min(0).round(),Q.max(0).round())
 if F is None:pass

 c=q[4:7]*1000;r=R.from_rotvec(q[1:4]).as_matrix()
 def at(u,v,zc): # point of the picture on the plane z=zc (car), engine origin set so that the wheels stand at -1456.5
  d=np.array([(u-605.5)/(q[0]*1000),(v-454)/(q[0]*1000),1.])@r;k=(zc-414-c[2])/d[2];p=c+d*k;return [round(p[0]),round(p[1]-1456.5-q[7]*1000)]
 for n,u,v,zs in(('tongue stud L',650,205,(270,290)),('tongue stud R',702,206,(270,290)),('tongue tip',680,232,(270,290)),('gear beam front edge x400',300,162,(265,)),('gear beam rear edge x300',330,72,(265,)),('gear beam mid rear',620,70,(290,)),('gear beam hole',343,117,(270,)),('hole R',985,160,(270,)),
  ('engine xmember lens L',477,628,(180,220,260)),('lens R',716,630,(180,220,260)),('foot L low edge',452,690,(180,220,260)),('beam front edge mid',590,662,(200,260)),('beam rear edge mid',590,615,(200,260)),('mount stud L',362,590,(200,260)),('mount stud R',799,590,(200,260)),('rack bar mid',560,690,(200,260)),('lower arm rear bush L',336,425,(230,280)),('R',873,437,(230,280)),('ball joint L',222,643,(150,200)),('R',940,650,(150,200)),('sump front',597,615,(200,)),('radiator hose cooler',560,762,(250,)),('bumper low edge',540,872,(200,)),('cat L front',425,360,(260,)),('cat L rear',435,175,(260,)),('cat R rear',885,200,(260,)),('cat L width a',363,270,(230,)),('b',503,270,(230,))):print(n,[(zz,at(u,v,zz)) for zz in zs])
