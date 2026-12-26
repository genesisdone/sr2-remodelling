# pruned(tol): run after carlib.py. Every piece made inside loses the points that do nothing: a point inside a sheet goes when the skin stays within tol mm of where it was,
# no face turns over and no corner gathers more than `most` faces. Points on the rim of a sheet stay, so neighbouring sheets keep meeting. The picture on it does not move: each point keeps its place on the sheet.
def prune_(P,T,tol,most=11,turn=.97):
 Q=[tuple(p) for p in np.asarray(P,float).tolist()];T=[tuple(map(int,t)) for t in T];n=len(Q);at=[set() for _ in range(n)];from math import sqrt
 for i,t in enumerate(T):
  for v in t:at[v].add(i)
 E={}
 for t in T:
  for a,b in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):k=(a,b) if a<b else (b,a);E[k]=E.get(k,0)+1
 rim=[False]*n
 for (a,b),c in E.items():
  if c!=2:rim[a]=rim[b]=True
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
   if rim[v] or not at[v]:continue
   F=[T[i] for i in at[v]];U={t:nor(t) for t in F};ring_={a for t in F for a in t if a!=v};best=None;gone=None;worst=min(shape(t,U[t][1]) for t in F)
   for u in ring_:
    new=[(tuple(u if a==v else a for a in t),t) for t in F if u not in t]
    if not new or len(at[u])-2+len(new)>most:continue
    if len({a for i in at[u] for a in T[i] if a!=u}&ring_)>2:continue
    q=9.
    for t,o in new:
     N,l=nor(t)
     if l<1e-6 or dot(N,U[o][0])<turn:q=-1;break
     q=min(q,shape(t,l))
    if q<0 or q<.05 and q<worst or best and q<=best[0]:continue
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
   for p in gone:cov[min(ids,key=lambda i:off(p,T[i]))].append(p)
   done+=1;again|=ring_
  if not done:break
 return [t for t,k in zip(T,live) if k]
@_cm
def pruned(tol,least=24,turn=.97):
 g=globals();old=g['add']
 def add_(P,F,uv,key):
  T=[q for t in F for q in([tuple(t)] if len(t)==3 else [(t[0],t[1],t[2]),(t[0],t[2],t[3])] if len(t)==4 else [])];P=np.asarray(P,float);uv=np.asarray(uv,float)
  if len(T)<least or any(len(t)>4 for t in F):return old(P,F,uv,key)
  N=prune_(P,T,tol,turn=turn)
  if len(N)>=len(T)*.99:return old(P,F,uv,key)
  u=np.unique(np.array(N));m=np.zeros(len(P),int);m[u]=np.arange(len(u));return old(P[u],[tuple(int(m[i]) for i in t) for t in N],uv[u],key)
 g['add']=add_
 try:yield
 finally:g['add']=old
