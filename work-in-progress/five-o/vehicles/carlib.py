"""Shared by every vehicle model: smooth curves, pressed panels, pipes, hoses, springs, boxes. Millimetres, front -y, driver's side +x, ground z = 0. Runs after kit.py; a shape.py starts with
exec((D/'../../carlib.py').read_text(encoding='utf8'))."""
from contextlib import contextmanager as _cm
SHEET0=M0;PIECE=2300. # mm: panels are big, they are not cut into short pieces
WB=2913.;FW,RW=-WB/2,WB/2;RT=333. # wheelbase, axle places, tire radius of the Five-O
def curve(k,v):
 "Smooth curve through points that never overshoots (monotone cubic)."
 k=np.asarray(k,float);v=np.asarray(v,float);h=np.diff(k);d=np.diff(v)/h;m=np.zeros(len(k));m[0],m[-1]=d[0],d[-1]
 for i in range(1,len(k)-1):
  if d[i-1]*d[i]>0:w1,w2=2*h[i]+h[i-1],h[i]+2*h[i-1];m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
 def f(x):x=np.asarray(x,float);x=np.clip(x,k[0],k[-1]);i=np.clip(np.searchsorted(k,x,'right')-1,0,len(k)-2);t=(x-k[i])/h[i];return (1+2*t)*(1-t)**2*v[i]+t*(1-t)**2*h[i]*m[i]+t*t*(3-2*t)*v[i+1]-t*t*(1-t)*h[i]*m[i+1]
 return f
def path(P,n=60,soft=True):
 "n points spread evenly along a smooth line through P (any dimension)."
 P=np.asarray(P,float);s=np.concatenate([[0],np.linalg.norm(np.diff(P,axis=0),axis=1).cumsum()]);t=np.linspace(0,s[-1],400)
 if soft:
  m=np.gradient(P,s,axis=0);i=np.clip(np.searchsorted(s,t,'right')-1,0,len(s)-2);h=(s[i+1]-s[i])[:,None];u=((t-s[i])[:,None])/h;Q=(1+2*u)*(1-u)**2*P[i]+u*(1-u)**2*h*m[i]+u*u*(3-2*u)*P[i+1]-u*u*(1-u)*h*m[i+1]
 else:Q=np.stack([np.interp(t,s,P[:,k]) for k in range(P.shape[1])],1)
 l=np.concatenate([[0],np.linalg.norm(np.diff(Q,axis=0),axis=1).cumsum()]);q=np.linspace(0,l[-1],n);return np.stack([np.interp(q,l,Q[:,k]) for k in range(P.shape[1])],1)
def bolt(name,fr,af=13.,h=5.5,washer=True,kind='boltzinc',upto=1,deep=14.,plain=False,points=6):
 "Hexagon head. Far levels run its sides deeper into what it sits on, so that it still touches a surface that has become simpler; its paint stays the size it has up close."
 stamp_(name,fr,af/2,kind);R=af/2/cos(pi/6);w=1.6 if washer else 0;z0=-min(deep,(1,8,deep,deep)[lod]);top=w+h*.82;a_=np.linspace(0,6*R,7);uv=np.stack(np.broadcast_arrays(a_[None],np.array([[0.],[top+1]])),-1)
 if lod<2 and washer and (af>=11 or lod<1):
  with part(name,upto):turn('w',kind,[(af*.72,-4.),(af*.72,w-.3),(af*.68,w),(0,w)],fr,24,tol=1.4 if af<18 else 1.)
 if points==12:
  with part(name+'_pt12',upto): # twelve-point head: valleys between the corners, narrower crown
   t=np.linspace(0,2*pi,25);r=np.where(np.arange(25)%2,R*.905,R);u=np.stack(np.broadcast_arrays((t*R)[None],np.array([[0.],[top+1]])),-1);t2=t if lod<1 else t[::2];r2=r if lod<1 else r[::2]*.96
   sheet('side',kind,np.array([fr(r2*np.cos(t2),r2*np.sin(t2),z) for z in(z0,w+h)]),grain='u',tol=.01,flat=u if lod<1 else u[:,::2]);t2=t2[:-1];r2=r2[:-1];poly('crown',kind,fr(r2*np.cos(t2),r2*np.sin(t2),w+h),np.stack([r2*np.cos(t2),r2*np.sin(t2)],1))
  return
 with part(name+'_hex',upto):
  t=np.linspace(0,2*pi,7)
  if lod>1 and af<14:t=t[0]+np.linspace(0,2*pi,5);uv=uv[:,[0,1,3,4,6]] # a small head is a few dots wide from here on: four sides carry it
  if lod>1 or af<(11 if lod<1 else 14) or plain:sheet('side',kind,np.array([fr(R*np.cos(t),R*np.sin(t),z) for z in(z0,w+h)]),grain='u',tol=.01,flat=uv);t=t[:-1];poly('crown',kind,fr(R*np.cos(t),R*np.sin(t),w+h),af*.46*np.stack([np.cos(t),np.sin(t)],1));return
  sheet('side',kind,np.array([fr(R*np.cos(t),R*np.sin(t),z) for z in(z0,top)]),grain='u',tol=.01,flat=uv);t=np.linspace(0,2*pi,13)
  rr=[R*cos(pi/6)/np.cos(t%(pi/3)-pi/6),np.full(13,af*.46)];sheet('cham',kind,np.array([fr(a*np.cos(t),a*np.sin(t),z) for a,z in zip(rr,(w+h*.82,w+h))]),grain='u',tol=.01,even=True);t=t[:-1];poly('crown',kind,fr(af*.46*np.cos(t),af*.46*np.sin(t),w+h),af*.46*np.stack([np.cos(t),np.sin(t)],1))
def coons(a,b,c,d):
 "Skin between four edges: a (first row) and b (last row) run along the columns, c (first column) and d (last column) along the rows."
 u=np.linspace(0,1,len(a))[None,:,None];v=np.linspace(0,1,len(c))[:,None,None];return (1-v)*a[None]+v*b[None]+(1-u)*c[:,None]+u*d[:,None]-((1-u)*(1-v)*a[0]+u*(1-v)*a[-1]+(1-u)*v*b[0]+u*v*b[-1])
@_cm
def on(m):
 "Turned parts and cushions go on this sheet."
 global M0
 o=M0;F_=[f for f in(sheet,poly,along,plate) if f.__defaults__];K=[f.__defaults__ for f in F_]
 for f,d in zip(F_,K):f.__defaults__=tuple(m if isinstance(q,str) and q==SHEET0 else q for q in d)
 M0=m;yield;M0=o
 for f,d in zip(F_,K):f.__defaults__=d
mir=lambda P,s:np.asarray(P,float)*np.array([s,1,1.])
def nrm(P):
 a=np.gradient(P,axis=1);b=np.gradient(P,axis=0);n=np.cross(a,b);return n/np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-9)
def panel(name,kind,P,face,mat='Body',deep=9.,edge='tblr',upto=3,tol=1.,least=(2,2),dens=1.,rows=None,cols=None,share=None,soft=2.5,far=False):
 """One pressed panel: the grid P with its rim folded inwards (edge: top b.. = first/last row, l r = first/last column), so that joints between panels have depth."""
 P=np.asarray(P,float);n=nrm(P);c=P.shape[0]//2,P.shape[1]//2
 if np.dot(n.reshape(-1,3).mean(0),face)<0:n=-n
 if deep and (lod<3 or far):
  r=[P-0]
  def fold(Q,N,ax,first):
   i=0 if first else -1;q=np.take(Q,i,ax);m=np.take(N,i,ax);x=np.expand_dims(q-m*deep,ax);y=np.expand_dims(m,ax);return (np.concatenate([x,Q] if first else [Q,x],ax),np.concatenate([y,N] if first else [N,y],ax))
  a=0
  for k,ax,f in(('t',0,True),('b',0,False),('l',1,True),('r',1,False)):
   if k in edge:P,n=fold(P,n,ax,f)
 with part(name,upto,face=np.asarray(face,float),share=share):sheet('skin',kind,P,mat,tol,'u',dens,(least[0]+(('t' in edge)+('b' in edge))*(deep>0 and (lod<3 or far)),least[1]+(('l' in edge)+('r' in edge))*(deep>0 and (lod<3 or far))),rows=rows,cols=cols)
def blob(name,kind,fr,a,b,c,mat='Body',nu=20,nv=9,p=2.6,back=0.,least=(3,5),dens=1.,upto=3):
 "Rounded shell bulging out of the frame's plane: half sizes a and b, height c."
 t=np.linspace(0,2*pi,nu+1)+pi/4;v=np.linspace(0,pi/2,nv);e=lambda q:np.sign(q)*np.abs(q)**(2/p);rows=[fr(a*e(np.cos(t)),b*e(np.sin(t)),-back)] if back else []
 rows+=[fr(a*e(np.cos(t))*cos(w)**.6,b*e(np.sin(t))*cos(w)**.6,c*sin(w)) for w in v];P=np.array(rows)
 with part(name,upto):sheet('s',kind,P,mat,1,'u',dens,least,even=True)
def pane(name,P,face,thick=4.,least=(2,2),tol=1.,share=None):
 "Glass seen from both sides."
 n=nrm(P);n=n if np.dot(n.reshape(-1,3).mean(0),face)>0 else -n
 with part(name+'_o',face=np.asarray(face,float)):sheet('g','glass',P,'Glass',tol,'u',1,least)
 with part(name+'_i',face=-np.asarray(face,float)):sheet('g','glass',P-n*thick,'Glass',tol,'u',1,least)
def box(name,kind,o,w,d,h,r=8.,mat=None,x=(1,0,0),y=(0,1,0),top=1.,low=True,dens=1.,upto=3,n=2,topkind=None,edge=0.):
 "Block w x d standing h high on o; top narrower than the foot by `top`; a small bevel round the upper edge."
 mat=mat or M0;f=Fr(o,x,y);n=n if r<=6.4 or n<2 else 3;q=ring(w,d,r,n);e=edge;R=[f(q[:,0],q[:,1],0)]+([f(q[:,0]*top,q[:,1]*top,h-e)] if e and lod<1 else [])+[f(*((inset(q*top,e) if e else q*top).T),h)]
 with part(name,upto):
  _,c=sheet('w',kind,np.array(R),mat,1,'u',dens,(len(R),5),even=True);c=c[:-1];t=(inset(q*top,e) if e else q*top)[c];poly('t',topkind or kind,R[-1][c],t,mat=mat,dens=dens)
  if low:poly('b',kind,R[0][c],q[c],mat=mat,dens=dens*.6)
def sides_of(r,n,e=.495):
 "Sides a round pipe needs so that no flat stands more than e mm off the true circle."
 return max(n,int(np.ceil(pi/np.arccos(max(.5,1-e/r))/2)*2)) if r>e else n
def lean_path(P,r,n=70,soft=True,lean=None):
 "Path with only the points a pipe of radius r needs: its middle line stays well inside the pipe at every distance. lean: error in mm at the near level."
 p=path(P,n,soft);return p[thin(p[:,None],(lean or (2.4 if r<6 else .46),max(2.,min(.22*r,1.2*TOL[1])),max(4,min(.34*r,TOL[2])) if r<6 else min(.3*r,TOL[2]),max(5 if r<6 else 3,min(.4*r,TOL[3])))[lod])]
def tube(name,kind,P,r,mat=None,n=8,k=24,dens=1.,tol=1.5,soft=True,caps=True,upto=3,right=(0,0,1),ribs=None,least=(2,4),lean=None):
 "Pipe or hose of radius r through the points P. ribs=(pitch, depth) makes a ribbed hose."
 mat=mat or M0;p=lean_path(P,r,soft=soft,lean=lean);sc=None;D_=np.diff(p,axis=0);D_/=np.linalg.norm(D_,axis=1)[:,None]
 if (np.abs(D_@unit(A(*right)))>.999).any():right=next(q for q in((1,0,0),(0,1,0),(.3,.5,.8)) if (np.abs(D_@unit(A(*q)))<.99).all()) # a pipe along its own reference line came out empty
 if ribs and lod<2:l=np.linalg.norm(np.diff(p,axis=0),axis=1).sum();m=int(l/ribs[0])*2+1;p=path(P,m,soft);sc=lambda i,q:np.array(q)*(1-(i%2)*ribs[1])
 with part(name,upto):along('t',kind,circle(r*(1,1.04,1.12,1.15)[lod],n=sides_of(r,n)),p,right,caps,mat=mat,dens=dens,tol=.35 if ribs and lod<1 else (.7,1.2,1.,.7)[lod],scale=sc,least=(len(p),max(least[1],5 if r>=9 else 4)))
def disc(name,kind,o,prof,axis=(0,1,0),n=24,mat=None,tol=1.,dens=1.,upto=3,share=None,seg='t'):
 "Turned part whose axis points along `axis`."
 mat=mat or M0;a=unit(A(*axis));x=unit(np.cross(a,(0,0,1) if abs(a[2])<.9 else (0,1,0)));f=Fr(o,x,np.cross(a,x))
 with part(name,upto,share=share),on(mat):turn(seg,kind,prof,f,n,tol=tol,dens=dens)
def spring(name,o,top,r,wire,turns,mat=None,kind='spring'):
 "A real coil at every distance, with fewer steps and a three-sided wire far away."
 o,top=A(*o),A(*top);a=unit(top-o);h=np.linalg.norm(top-o);m=int(round(turns*(10,7,5,2.9)[lod]));t=np.linspace(0,1,m+1);x=unit(np.cross(a,(1,0,0)));y=np.cross(a,x);k=(1,1.04,1.1,1.2)[lod];p=np.array([o+a*h*q+r*k*(cos(2*pi*turns*q)*x+sin(2*pi*turns*q)*y) for q in t])
 w=np.linspace(0,2*pi,7);T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=a-(T@a)[:,None]*T;N/=np.linalg.norm(N,axis=1)[:,None];G=np.cross(T,N);R=wire*k
 P=p[:,None]+R*(np.cos(w)[None,:,None]*N[:,None]+np.sin(w)[None,:,None]*G[:,None]);L=np.hypot(h,2*pi*r*turns);uv=np.stack(np.broadcast_arrays(w[None]*wire,t[:,None]*L),-1)
 with part(name):sheet('c',kind,P,mat or M0,.01,'v',1.,flat=uv,rows=range(m+1),cols=range(0,7,(1,2,2,2)[lod]));[poly(q,kind,P[e][:-1:(1,2,2,2)[lod]],(R*np.stack([np.cos(w),np.sin(w)],1))[:-1:(1,2,2,2)[lod]],mat=mat or M0) for q,e in(('e0',0),('e1',-1))]
def nut(name,o,axis=(0,0,1),af=15.,h=8.,kind='castiron',washer=False,mat=None,deep=14.):
 "Hexagon head on a surface; far levels show it flat."
 a=unit(A(*axis));x=unit(np.cross(a,(0,0,1) if abs(a[2])<.9 else (0,1,0)))
 with on(mat or M0):bolt(name,Fr(o,x,np.cross(a,x)),af,h,washer,kind,0,deep)
def slab(name,kind,L,t,fr,mat=None,b=2.,holes=(),upto=3,share=None,**k):
 with part(name,upto,share=share):plate(name,kind,L,t,fr,b,holes,mat=mat or M0,**k)
def loopz(P):P=np.asarray(P,float);return np.concatenate([P,P[:1]])
def skinned(name,kind,rows,face=None,mat=None,tol=1.,least=(2,2),dens=1.,upto=3,**k):
 "Open surface through rows of points."
 with part(name,upto,face=None if face is None else np.asarray(face,float)):sheet('s',kind,np.asarray(rows,float),mat or M0,tol,'u',dens,least,**k)
def _own_places(old,limit=2.3):
 "Near level: faces whose picture would be pulled long (walls of small pockets in a broad sheet) get flat places of their own."
 def add_(P,F,uv,key):
  if lod or key not in isl:return old(P,F,uv,key)
  P=np.asarray(P,float);uv=np.asarray(uv,float);F=[tuple(q) for q in F];bad=[];N=[]
  for q in F:
   w=0;n=np.zeros(3)
   for t in[(q[0],q[i],q[i+1]) for i in range(1,len(q)-1)][:3] if len(q)<6 else []:
    a,b=P[t[1]]-P[t[0]],P[t[2]]-P[t[0]];x=np.cross(a,b);l=np.linalg.norm(a);n=n+x
    if np.linalg.norm(x)<.4 or l<1e-6:continue
    E=np.array([[l,0],[a@b/l,np.linalg.norm(x)/l]]);s=np.linalg.svd(np.linalg.solve(E,np.array([uv[t[1]]-uv[t[0]],uv[t[2]]-uv[t[0]]])),compute_uv=False);w=max(w,s[0]/max(s[1],1e-9))
   bad.append(w>limit);N.append(n/max(np.linalg.norm(n),1e-9))
  if not any(bad):return old(P,F,uv,key)
  at={}
  for i,q in enumerate(F):
   if bad[i]:
    for a in q:at.setdefault(a,[]).append(i)
  done=set();k=0;G=isl[key]
  for i in np.flatnonzero(bad):
   if i in done:continue
   done.add(i);todo=[i];g=[];n=N[i].copy()
   while todo:
    j=todo.pop();g.append(j)
    for a in F[j]:
     for o in at[a]:
      if o not in done and N[o]@n/np.linalg.norm(n)>.8:done.add(o);todo.append(o);n=n+N[o]
   n=n/np.linalg.norm(n);x=np.cross((0,0,1) if abs(n[2])<.8 else (1,0,0),n);x/=np.linalg.norm(x);B=np.stack([x,np.cross(n,x)],1);v=sorted({a for j in g for a in F[j]});m={a:e for e,a in enumerate(v)};Q=P[v]@B;lo=Q.min(0);nk=key+f'~{k}';k+=1
   if nk not in isl:isl[nk]=dict(G,w=float(np.ptp(Q[:,0])),h=float(np.ptp(Q[:,1])),part=cur['name']);isl[nk].pop('root',None);isl[nk].pop('holes',None)
   elif cur['share']!=cur['name']:LATER[cur['name']]=cur['share']
   old(P[v],[tuple(m[a] for a in F[j]) for j in g],Q-lo,nk)
  r=[q for i,q in enumerate(F) if not bad[i]]
  if r:v=sorted({a for q in r for a in q});m={a:e for e,a in enumerate(v)};old(P[v],[tuple(m[a] for a in q) for q in r],uv[v],key)
 return add_
add=_own_places(add)
@_cm
def zipped(tol=.12):
 "Grids made inside keep on every line only the points that line needs; neighbouring lines are joined like a zip. For broad flat faces with small shapes cut into one edge."
 g=globals();old=g['add']
 def add_(P,F,uv,key):
  F=[tuple(q) for q in F];w=F[0][2]-F[0][1] if F and len(F[0])==4 else 0
  if w<2 or len(P)%w or len(F)!=(len(P)//w-1)*(w-1):return old(P,F,uv,key)
  P=np.asarray(P,float);uv=np.asarray(uv,float);n=len(P)//w;G=P.reshape(n,w,3);R=[]
  for j in range(w):
   keep={0,n-1};st=[(0,n-1)]
   while st:
    a,b=st.pop()
    if b-a<2:continue
    d=G[b,j]-G[a,j];l=max(np.linalg.norm(d),1e-9);v=G[a+1:b,j]-G[a,j];e=np.linalg.norm(np.cross(v,d/l),axis=1);i=int(e.argmax())
    if e[i]>tol:keep.add(a+1+i);st+=[(a,a+1+i),(a+1+i,b)]
   R.append(sorted(keep))
  R[0]=R[-1]=sorted({*R[0],*R[-1]})
  def even():
   for _ in range(6):
    for j in range(w):
     for k in(j-1,j+1):
      if not 0<=k<w:continue
      o=[]
      for a,b in zip(R[j],R[j][1:]):
       m=[r for r in R[k] if a<r<b]
       if len(m)>5:o+=m[4::5]
      R[j]=sorted({*R[j],*o})
    R[0]=R[-1]=sorted({*R[0],*R[-1]})
  even()
  Q=np.cross(G[1:,1:]-G[:-1,:-1],G[1:,:-1]-G[:-1,1:]);Q=np.concatenate([np.zeros((1,w-1,3)),Q.cumsum(0)]) # which way the full grid faces between two rows
  for turn_ in range(9):
   T=[];more=False
   for j in range(w-1):
    a,b=R[j],R[j+1];x=y=0
    while x<len(a)-1 or y<len(b)-1:
     p,q=a[x]*w+j,b[y]*w+j+1
     if y==len(b)-1 or (x<len(a)-1 and a[x+1]<=b[y+1]):x+=1;T.append((p,q,a[x]*w+j))
     else:y+=1;T.append((p,q,b[y]*w+j+1))
     r=sorted(v//w for v in T[-1]);n_=np.cross(P[T[-1][1]]-P[T[-1][0]],P[T[-1][2]]-P[T[-1][0]]);g_=Q[r[2],j]-Q[r[0],j]
     if turn_<8 and r[2]-r[0]>1 and n_@g_<-.05*np.linalg.norm(n_)*np.linalg.norm(g_)-1e-6 and np.linalg.norm(n_)>.2: # a skipped point folded the skin over: it stays
      more=True;m_=[v for v in range(r[0]+1,r[2])]
      R[j]=sorted({*R[j],*[v for v in m_]});R[j+1]=sorted({*R[j+1],*m_})
   if not more:break
   even()
  u=np.unique(np.array(T));m=np.zeros(len(P),int);m[u]=np.arange(len(u));return old(P[u],[tuple(int(m[i]) for i in t) for t in T],uv[u],key)
 g['add']=add_
 try:yield
 finally:g['add']=old
def lofted(name,kind,rows,mat=None,tol=1.,least=(3,6),dens=1.,upto=3,caps=(True,True),share=None,seg='w'):
 "Closed body through closed loops of the same length (last point repeats the first)."
 rows=np.asarray(rows,float)
 with part(name,upto,share=share):
  _,c=sheet(seg,kind,rows,mat or M0,tol,'u',dens,least,even=True);c=c[:-1]
  for on_,i,nm in((caps[0],0,'a'),(caps[1],-1,'b')):
   if on_:
    q=rows[i][c];g=rows[i];v=np.cross(g[:-1]-g[0],g[1:]-g[0]).sum(0);v=v/max(1e-9,np.linalg.norm(v));x=unit(A(0,0,1)-v*v[2]) if abs(v[2])<.8 else unit(A(1,0,0)-v*v[0]);poly(nm,kind,q,(q-g[0])@np.stack([x,np.cross(v,x)]).T,mat=mat or M0,dens=dens)
def sides(big,tol=1.):
 "How many sides turn() gives a part of this radius at this level, so that a flat face can share its edge."
 n=next(k for k in(12,16,24,32,48,64) if big*(1-cos(pi/k))<=TOL[0]*max(tol,.8) or k==64)
 low=(10,8 if big>6 else 6,6 if big>4 else 4,5)[lod];return n//max([k for k in range(1,n//low+1) if n%k==0 and big*(1-cos(pi*k/n))<=TOL[lod]*tol] or [1])
GROUPS={}
@_cm
def group(name,at=(0,0,0)):
 "Everything built inside belongs to one swappable assembly; `at` is its mounting point in this model's coordinates."
 a=len(parts);yield
 if not lod:GROUPS[name]=dict(at=list(map(float,at)),parts=sorted({p[0] for p in parts[a:]}));(D/'art/groups.json').write_text(json.dumps(GROUPS,indent=0))
def wrap(P,step=.16):
 "Belt line round pulleys (x, z, radius, side): side 1 runs with the pulley inside the belt, -1 on the belt's back. Counterclockwise, closed."
 n=len(P);T=[]
 for i in range(n):
  a,b=P[i],P[(i+1)%n];d=A(b[0]-a[0],b[1]-a[1]);L=np.linalg.norm(d);d/=L;ra,rb=a[2]*a[3],b[2]*b[3];s=(ra-rb)/L;c=np.sqrt(max(0,1-s*s));m=A(d[0]*s+d[1]*c,d[1]*s-d[0]*c);T.append((A(a[0],a[1])+m*ra,A(b[0],b[1])+m*rb))
 o=[]
 for i in range(n):
  p,q=T[i-1][1],T[i][0];c=A(P[i][0],P[i][1]);a0=np.arctan2(*(p-c)[::-1]);a1=np.arctan2(*(q-c)[::-1]);w=(a1-a0)%(2*pi) if P[i][3]>0 else -((a0-a1)%(2*pi));w=0 if abs(w)>6.1 else w;m=max(2,int(abs(w)/step)+1);o+=[c+P[i][2]*A(cos(t),sin(t)) for t in np.linspace(a0,a0+w,m)]
 return np.array(o+o[:1])
def ring_bolts(name,f,L,n,af=10.,h=6.,kind='boltzinc',z=0.,inn=0.,deep=14.):
 "n hexagon heads spread evenly along the closed outline L."
 l=inset(np.asarray(L,float),inn) if inn else np.asarray(L,float);p=path(l,n+1,False)[:-1]
 for j,(a,b) in enumerate(p):bolt(f'{name}{j}',f.at(a,b,z-.4),af,h,False,kind,0,deep)
def loop_in(pts,rad,d=0.,n=4):
 "Outline with rounded corners moved inward by d, its corners never folding over (inset() of a rounded outline does, past the corner radius)."
 q=inset(np.array(list(pts)+[pts[0]],float),d) if d else np.array(list(pts)+[pts[0]],float);return rounded(q[:-1],[max(rad-d,3.)]*len(pts),n)
def socket(name,kind,f,w,h,l,r,deep,upto=2):
 "Plug housing with an open mouth: outside wall, rim, and a floor `deep` below the rim."
 q=ring(w,h,r,(2,2,1,1)[lod]);k=np.array([(w-3.2)/w,(h-3.2)/h]);lofted(name,kind,[f(p[:,0],p[:,1],0*p[:,0]+c) for p,c in([(q,0),(q,l-1.1),(q*(1-.3*(1-k)),l-.25),(q*(1-.8*(1-k)),l),(q*k,l-.5),(q*k*.98,l-deep)] if lod<1 else [(q,0),(q,l),(q*k,l),(q*k*.98,l-deep)] if lod<2 else [(q,0),(q,l)])],None,.3,(2,6),1.,upto)
def bent(name,kind,L,F,t,lines=(),extra=(),mat=None,upto=3,dens=1.,holes=()):
 """One pressing of sheet metal, folded: L is its flat cut-out (x,s) in millimetres, F(x,s) says where that spot of the front face lies after folding, t the sheet's thickness (behind the front face).
 lines are the fold lines [(x,s),(x,s)] across the flat sheet, extra single spots inside that must become corners (tops of pressed ribs)."""
 from mathutils.geometry import delaunay_2d_cdt
 from mathutils import Vector
 L=[np.asarray(q,float) for q in ([L]+list(holes))];L=[q[:-1] if np.allclose(q[0],q[-1]) else q for q in L];V_=[];E_=[]
 for q in L:b=len(V_);V_+=[tuple(p) for p in q];E_+=[(b+i,b+(i+1)%len(q)) for i in range(len(q))]
 for a,b in lines:E_.append((len(V_),len(V_)+1));V_+=[tuple(a),tuple(b)]
 V_+=[tuple(p) for p in extra];P,_,f,*_=delaunay_2d_cdt([Vector(p) for p in V_],E_,[],0,1e-4);P=np.array([tuple(p) for p in P])
 def inn(c,q):
  o=False
  for (x0,y0),(x1,y1) in zip(q,np.roll(q,-1,0)):
   if (y0>c[1])!=(y1>c[1]) and c[0]<(x1-x0)*(c[1]-y0)/(y1-y0)+x0:o=not o
  return o
 f=[tuple(q) for q in f if inn(P[list(q)].mean(0),L[0]) and not any(inn(P[list(q)].mean(0),h) for h in L[1:])];A2=lambda q:np.cross(np.append(P[q[1]]-P[q[0]],0),np.append(P[q[2]]-P[q[0]],0))[2];f=[q if A2(q)>0 else q[::-1] for q in f if abs(A2(q))>1e-6]
 G=lambda p:np.asarray(F(*p),float);X=np.array([G(p) for p in P]);d=.05;n=np.array([np.cross(G(p+(d,0))-G(p-(d,0)),G(p+(0,d))-G(p-(0,d))) for p in P]);n/=np.linalg.norm(n,axis=1)[:,None];Y=X+n*t
 lo=P.min(0);hi=P.max(0);k={};[k.__setitem__((a,b),1) for q in f for a,b in zip(q,q[1:]+q[:1])];rim=[(a,b) for a,b in k if (b,a) not in k]
 with part(name,upto):
  for w,Z in(('a',X),('b',Y)):add(Z,f,P-lo,island(w,*(hi-lo),kind,'u',dens,mat or M0))
  nx=dict(rim);runs=[]
  while nx:
   a=next(iter(nx));r=[a]
   while r[-1] in nx:r.append(nx.pop(r[-1]))
   runs.append(r)
  for j,r in enumerate(runs):
   s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(X[r],axis=0),axis=1))]);m=len(r);key=island(f'e{j}',s[-1],t,kind,'u',dens,mat or M0);add(np.concatenate([X[r],Y[r]]),[(i,i+1,m+i+1,m+i) for i in range(m-1)],np.concatenate([np.stack([s,0*s],1),np.stack([s,0*s+t],1)]),key)
_raw_add=add.__closure__ and next(c.cell_contents for c in add.__closure__ if callable(c.cell_contents))
def castpart(name,kind,file,mat=None,dens=1.,upto=3,move=None,mirror=False,kinds=None,place=None):
 """A casting made by castlib (cast/<file>.npz): one solid body with fillets, its four levels and its flat patches. kinds(n, c) may give a patch another finish by the direction it faces and its middle."""
 z=np.load(D/'../../cast'/(file+'.npz'));V_,F_,C_=(z[k+str(lod)] for k in'VFC');V_=V_.astype(float)
 with part(name,upto):
  for c in np.unique(C_):
   f_=F_[C_==c];v_,i_=np.unique(f_,return_inverse=True);i_=i_.reshape(-1,3);P=V_[v_];lo,hi=z['lo'][c],z['hi'][c];uv=np.clip(P@z['R'][c].T,lo,hi)-lo;k_=kind if kinds is None else kinds(np.cross(*z['R'][c]),P.mean(0),hi-lo)
   if mirror:P=P*[-1,1,1]
   if move is not None:P=P+np.asarray(move,float)
   if place is not None:P=place(P)
   key=island(f'c{c}',*np.maximum(hi-lo,2.),k_,'u',dens*(1. if max(hi-lo)>40 else .8),mat or M0);_raw_add(P,[tuple(map(int,q)) for q in i_],uv,key)
