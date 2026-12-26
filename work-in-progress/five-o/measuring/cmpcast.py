"""cmpcast.py SCRIPT args.. : the true smooth body of a casting against its old (one body simplified) and new (round things in even sides) nearest level.
For points spread over the true surface: how far off the level lies, and how much its shading direction is turned."""
import sys,os,runpy,json,numpy as np
VH='@MODELS@/Vehicles';O='@SHEETS@/bak/';os.chdir(VH);sys.path[:0]=[VH,VH+'/cast','@TOOL@/checks'];import round_check as rc
import castlib,pyvista as pv
from scipy.spatial import cKDTree
def norms(V,F):
    m=pv.PolyData(V.astype(float),np.c_[np.full(len(F),3),F].ravel()).compute_normals(split_vertices=True,feature_angle=35.,auto_orient_normals=False,consistent_normals=False,cell_normals=False);G=m.faces.reshape(-1,4)[:,1:];return np.asarray(m.points),G,np.asarray(m.point_data['Normals'])
def pts(V,F,n,seed=0):
    V=V.astype(float);vol=np.einsum('ij,ij->',V[F[:,0]]-V.mean(0),np.cross(V[F[:,1]]-V.mean(0),V[F[:,2]]-V.mean(0)));F=F if vol>0 else F[:,::-1]
    P,G,N=norms(V,F);T=P[G];a=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);g=np.random.default_rng(seed);i=g.choice(len(G),n,p=a/a.sum());u=g.random((n,2));f=u.sum(1)>1;u[f]=1-u[f];w=np.c_[1-u.sum(1),u];q=(T[i]*w[...,None]).sum(1);k=(N[G[i]]*w[...,None]).sum(1);return q,k/np.linalg.norm(k,axis=1)[:,None]
def cmp(name,C,*a,**k):
    V,F=C.mesh();q,n=pts(V,F,20000)
    for l in(0,1,2):
        r=[]
        for d in('castold','casteven'):
            f=O+d+'/'+name+'.npz'
            if not os.path.exists(f):r.append('-');continue
            z=np.load(f);v,g=z[f'V{l}'],z[f'F{l}'];p,m=pts(v,g,300000,1);t,i=cKDTree(p).query(q,k=6);b=(m[i]*n[:,None]).sum(2).max(1);an=np.degrees(np.arccos(np.clip(b,-1,1)));x=''
            if l==0:
                try:x=f" ragged {len(rc.ragged(v.astype(float),g,1)[0])} edges {len(rc.study(v.astype(float),g,1)[0])}"
                except Exception as e:x=' '+str(e)[:40]
            r.append(f"{len(g):6d} off {t[:,0].mean():.2f}/{np.percentile(t[:,0],99):.2f} turn {an.mean():4.1f} bent {(an>25).mean()*100:4.1f}%{x}")
        print(f'CMP {name:14s} L{l} | '+' | '.join(r),flush=True)
castlib.save=cmp;sys.argv=sys.argv[1:]+['--save'];runpy.run_path(sys.argv[0],run_name='__main__')
