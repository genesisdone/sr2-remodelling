import sys,numpy as np,time,pyvista as pv,vtk
sys.path[:0]=['.','cast'];sys.argv=['x']
import v8intake as I,castlib as K
C=I.manifold(1.2);h,b,B=K.even(C);V,F=B.mesh();m=pv.PolyData(V,np.c_[np.full(len(F),3),F].ravel());print(len(F))
def score(p,nm,t0):
 v=np.array(p.points,float);f=p.faces.reshape(-1,4)[:,1:];T=v[f];w=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])/np.maximum(w,1e-9)[:,None]
 c=T.mean(1);g=B.grad(c);a=np.degrees(np.arccos(np.clip((g*n).sum(1),-1,1)));e=np.abs(B.at(c));w=w/w.sum();o=np.argsort(e);cu=np.cumsum(w[o]);print(f'{nm:26s} {len(f)} faces, off mean {(e*w).sum():.3f} 99% {e[o][np.searchsorted(cu,.99)]:.2f}, angle mean {(a*w).sum():.1f}, over 25 deg {100*w[a>25].sum():.1f} %, {time.time()-t0:.1f}s',flush=True)
n=4200
t=time.time();m9=m.decimate(1-90000/len(F),volume_preservation=True)
def go(w,k,name):
 z=m9.copy();z.clear_data();t=time.time();d=vtk.vtkQuadricDecimation()
 if w:z.point_data['N']=B.grad(np.array(z.points)).astype(np.float32);z.GetPointData().SetActiveNormals('N');d.AttributeErrorMetricOn();d.ScalarsAttributeOff();d.VectorsAttributeOff();d.TCoordsAttributeOff();d.TensorsAttributeOff();d.NormalsAttributeOn();d.SetNormalsWeight(w)
 d.SetInputData(z);d.SetTargetReduction(1-n/z.n_cells);(d.VolumePreservationOn if k else d.VolumePreservationOff)();d.Update();score(pv.wrap(d.GetOutput()),name,t)
go(0,1,'now');go(0,0,'no volume')
for w in(.05,.2,.5,1.,3.):go(w,1,f'normals {w}')
