# pruned(tol): run after carlib.py. Every piece made inside loses the points that do nothing: a point inside a sheet goes when the skin stays within tol mm of where it was,
# no face turns over and no corner gathers more than `most` faces. Points on the rim of a sheet stay, so neighbouring sheets keep meeting. The picture on it does not move: each point keeps its place on the sheet.
def prune_(P,T,tol,most=11,turn=.97,edge=0.,thin_=.05):
 # edge: a rim point on a straight stretch of rim goes too when the rim stays within this many mm
 Q=[tuple(p) for p in np.asarray(P,float).tolist()];T=[tuple(map(int,t)) for t in T];n=len(Q);at=[set() for _ in range(n)];from math import sqrt
 for i,t in enumerate(T):
  for v in t:at[v].add(i)
 E={}
 for t in T:
  for a,b in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):k=(a,b) if a<b else (b,a);E[k]=E.get(k,0)+1
 rim=[False]*n;side_=[set() for _ in range(n)]
 for (a,b),c in E.items():
  if c!=2:rim[a]=rim[b]=True;side_[a].add(b);side_[b].add(a)
 live=[True]*len(T);cov=[[] for _ in T] # points already taken away that a face stands for
 sub=lambda a,b:(a[0]-b[0],a[1]-b[1],a[2]-b[2]);dot=lambda a,b:a[0]*b[0]+a[1]*b[1]+a[2]*b[2];crs=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
 def nor(t):
  a=Q[t[0]];N=crs(sub(Q[t[1]],a),sub(Q[t[2]],a));l=sqrt(dot(N,N));return ((N[0]/l,N[1]/l,N[2]/l),l) if l>1e-9 else ((0.,0.,0.),0.)
 def shape(t,l):e=max(dot(d,d) for d in(sub(Q[t[1]],Q[t[0]]),sub(Q[t[2]],Q[t[1]]),sub(Q[t[0]],Q[t[2]])));return l/max(e,1e-12)
 def off(p,t):
  "Distance of p from face t: to its plane inside it, else to its nearest edge."
  a,b,c=Q[t[0]],Q[t[1]],Q[t[2]];N,l=nor(t)
  if l<1e-9:return 1e9
  h=dot(sub(p,a),N);q=(p[0]-h*N[0],p[1]-h*N[1],p[2]-h*N[2])
  if all(dot(crs(sub(y,x),sub(q,x)),N)>=-1e-9 for x,y in((a,b),(b,c),(c,a))):return abs(h)
  o=1e18
  for x,y in((a,b),(b,c),(c,a)):
   d=sub(y,x);k=max(0.,min(1.,dot(sub(p,x),d)/max(dot(d,d),1e-12)));w=(p[0]-x[0]-k*d[0],p[1]-x[1]-k*d[1],p[2]-x[2]-k*d[2]);o=min(o,dot(w,w))
  return sqrt(o)
 again=set(range(n))
 for _ in range(8):
  done=0;todo=sorted(again);again=set()
  for v in todo:
   if not at[v] or rim[v] and (not edge or len(side_[v])!=2):continue
   F=[T[i] for i in at[v]];U={t:nor(t) for t in F};ring_={a for t in F for a in t if a!=v};best=None;gone=None;worst=min(shape(t,U[t][1]) for t in F)
   if rim[v]:
    a,b=side_[v];d=sub(Q[b],Q[a]);w=sub(Q[v],Q[a]);k=max(0.,min(1.,dot(w,d)/max(dot(d,d),1e-12)));w=(w[0]-k*d[0],w[1]-k*d[1],w[2]-k*d[2])
    if dot(w,w)>edge*edge or not 0<k<1:continue
   for u in (tuple(side_[v]) if rim[v] else ring_):
    new=[(tuple(u if a==v else a for a in t),t) for t in F if u not in t]
    if not new or len(at[u])-2+len(new)>most:continue
    if len({a for i in at[u] for a in T[i] if a!=u}&ring_)>2:continue
    q=9.
    for t,o in new:
     N,l=nor(t)
     if l<1e-6 or dot(N,U[o][0])<turn:q=-1;break
     q=min(q,shape(t,l))
    if q<0 or q<thin_ and q<worst or best and q<=best[0]:continue
    if gone is None:gone=[Q[v]]+[p for i in at[v] for p in cov[i]]
    if any(min(off(p,t) for t,_o in new)>tol for p in gone):continue
    best=(q,u,[t for t,_o in new])
   if best is None:continue
   for i in list(at[v]):
    for a in T[i]:at[a].discard(i)
    live[i]=False
   ids=[]
   for t in best[2]:
    i=len(T);T.append(t);live.append(True);cov.append([]);ids.append(i)
    for a in t:at[a].add(i)
   if rim[v]:a,b=side_[v];side_[a].discard(v);side_[b].discard(v);side_[a].add(b);side_[b].add(a);side_[v]=set()
   for p in gone:cov[min(ids,key=lambda i:off(p,T[i]))].append(p)
   done+=1;again|=ring_
  if not done:break
 return [t for t,k in zip(T,live) if k]
@_cm
def pruned(tol,least=24,turn=.97,edge=0.,thin_=.05):
 g=globals();old=g['add']
 def add_(P,F,uv,key):
  T=[q for t in F for q in([tuple(t)] if len(t)==3 else [(t[0],t[1],t[2]),(t[0],t[2],t[3])] if len(t)==4 else [])];P=np.asarray(P,float);uv=np.asarray(uv,float)
  if len(T)<least or any(len(t)>4 for t in F):return old(P,F,uv,key)
  N=prune_(P,T,tol,turn=turn,edge=edge,thin_=thin_)
  if len(N)>=len(T)*.99:return old(P,F,uv,key)
  u=np.unique(np.array(N));m=np.zeros(len(P),int);m[u]=np.arange(len(u));return old(P[u],[tuple(int(m[i]) for i in t) for t in N],uv[u],key)
 g['add']=add_
 try:yield
 finally:g['add']=old

# flipped(): in the flat parts of every piece made inside, the triangles are laid out again (same corners, same outline, same picture) so that no corner gathers a fan and no triangle is needlessly thin
def flips_(P,T,same=.99999):
 P=np.asarray(P,float);T=[list(map(int,t)) for t in T]
 def nrm(t):
  n=np.cross(P[t[1]]-P[t[0]],P[t[2]]-P[t[0]]);l=np.linalg.norm(n);return n/l if l>1e-9 else n*0,l
 def small(t):
  a,b,c=P[t[0]],P[t[1]],P[t[2]];q=[np.linalg.norm(b-c),np.linalg.norm(a-c),np.linalg.norm(a-b)];l=np.linalg.norm(np.cross(b-a,c-a));q.sort();return l/max(q[2]*q[1],1e-12)
 for _ in range(12):
  E={};done=0
  for i,t in enumerate(T):
   for k in range(3):E.setdefault((t[k],t[(k+1)%3]),[]).append((i,t[(k+2)%3]))
  used=set();val=np.bincount(np.array(T).ravel(),minlength=len(P))
  for (a,b),L in list(E.items()):
   R=E.get((b,a))
   if a>b or not R or len(L)!=1 or len(R)!=1:continue
   (i,c),(j,d)=L[0],R[0]
   if i in used or j in used or c==d or (c,d) in E or (d,c) in E:continue
   (n,l),(m,k)=nrm(T[i]),nrm(T[j])
   if l<1e-9 or k<1e-9 or n@m<same:continue
   x,y=[a,d,c],[d,b,c];(u,p),(v,q)=nrm(x),nrm(y)
   if p<1e-6 or q<1e-6 or u@n<same or v@n<same:continue
   w,o=min(small(x),small(y)),min(small(T[i]),small(T[j]));fan=max(val[a],val[b])
   if w>o*1.02 and max(val[c],val[d])<14 or fan>14 and max(val[c],val[d])<fan-2 and w>min(.03,o*.5):T[i],T[j]=x,y;used|={i,j};done+=1
  if not done:break
 return [tuple(t) for t in T]
@_cm
def flipped(least=8,same=.99999):
 g=globals();old=g['add']
 def add_(P,F,uv,key):
  if any(len(t) not in(3,4) for t in F):return old(P,F,uv,key)
  T=[q for t in F for q in([tuple(t)] if len(t)==3 else [(t[0],t[1],t[2]),(t[0],t[2],t[3])])]
  return old(P,flips_(P,T,same),uv,key) if len(T)>=least else old(P,F,uv,key)
 g['add']=add_
 try:yield
 finally:g['add']=old
