"""Police wheel, shared by every car that mounts it: pursuit tire P225/60R16 on a 16 inch steel wheel with twelve slots, five nuts and a chrome cap. Origin = wheel centre, axle along +x pointing outward.
Pieces as in Saints Row 2: PD_wheel (tire), 01 rim, 03 hub cap; nuts, valve and weight go with the rim. Source: 2003-07 parts drawing 002-11317, photos w1_00, w1_02, w1_04, w1_06."""
exec((D/'../../carlib.py').read_text(encoding='utf8'))
AX=Fr((0,0,0),(0,1,0),(0,0,1)) # c = outward
GR=[(-62,5),(-30,5),(0,5),(30,5),(62,5)]
def tyre():
 t=[]
 for c,w in GR:t+=[(332.6-abs(c)*.012,c-w),(325,c-w+1.4),(325,c+w-1.4),(332.6-abs(c)*.012,c+w)]
 side=[(207,96),(214,103),(228,107),(246,110.5),(262,112),(276,111),(290,108),(303,104),(314,99),(322,94),(327,88),(330,80)]
 e=GR[0][0]-GR[0][1];c0=332.6-abs(GR[0][0])*.012;T=(.75,.75,.9,.6)[lod]
 with part('tyre'):
  turn('i','tyre',[(203,-70),(203,-90)]+[(r,-z) for r,z in side]+[(c0,e)],AX,48,tol=T);turn('o','tyre',[(c0,-e)]+[(r,z) for r,z in side[::-1]]+[(203,90),(203,70)],AX,48,tol=T)
  if lod<2:turn('t','tyre',t,AX,48,tol=T)
  else:w=np.linspace(0,2*pi,(24,16)[lod-2]+1);sheet('far','tyre',np.array([AX(r*np.cos(w),r*np.sin(w),z) for z,r in((e,c0),(0,332.6),(-e,c0))][::2 if lod>2 else 1]),M0,.01,'u',.45) # far away the grooves are painted on one smooth band
SL=12
def rim():
 z=lambda r:np.interp(r,[92,99,112,124,137,150,196],[60,61,77,81,76,67,73])
 with part('rim',face=(1,0,0)):
  turn('lip','steelwheel',[(196,73),(200,80),(202,92),(207,99),(213,103),(218,102),(219,98),(215,96),(210,96)],AX,48,tol=(.8,.8,.8,.35)[lod])
  o,q=circle(196,n=sides(219,(.8,.8,.8,.35)[lod]))[:-1],circle(150,n=sides(150,.5))[:-1];f=lambda P,d=0.:AX(P[:,0],P[:,1],z(np.hypot(P[:,0],P[:,1]))-d);H=[];B=(5,6,8,10)[lod]
  for j in range(SL if lod<3 else 0):
   a=2*pi*j/SL+.13;t=np.linspace(0,2*pi,(13,9,7)[lod])[:-1];e=lambda v:np.sign(v)*np.abs(v)**.72;u,v=20*e(np.cos(t)),9.5*e(np.sin(t));H.append(np.stack([(173+v)*np.cos(a+u/173),(173+v)*np.sin(a+u/173)],1))
  poly('band','steelwheel',f(o),o,[(f(h),h) for h in H]+[(f(q),q)])
  for j,h in enumerate(H if lod<3 else []):h=np.concatenate([h,h[:1]]);sheet(f'slot{j}','steelwheel',np.array([f(h),f(h,B)]),M0,.01,'u',1,(2,9))
  turn('dish','steelwheel',[(r,z(r)) for r in(150,143,137,130,124,118,112,105,99,92)]+[(40,60),(40,55)],AX,48,tol=.5)
 with part('rimback',face=(-1,0,0)):turn('dish','steelback',[(0,60-B),(92,60-B)]+[(r,z(r)-B) for r in(99,105,112,118,124,130,137,143,150)],AX,48,tol=.5);poly('band','steelback',f(o,B),o*[1,-1],[(f(h,B),h*[1,-1]) for h in H]+[(f(q,B),q*[1,-1])])
 with part('barrel',face=(-1,0,0)):turn('b','steelback',[(196,68),(190,40),(182,20),(178,0),(181,-30),(196,-60),(198,-84),(206,-94),(214,-99),(219,-97),(218,-92),(208,-88)],AX,48,tol=1.)
 for j in range(5):
  a=2*pi*j/5+.3;g=AX.at(57.2*cos(a),57.2*sin(a),60)
  with part(f'lug{j}',share='lug'):t=np.linspace(0,2*pi,7);sheet('h','nutzinc',np.array([g(r*np.cos(t),r*np.sin(t),h) for r,h in((11,0),(11,14),(8.5,17.5),(6,18))]),M0,.8,'u',1.6,(3,7));u=t[:-1];poly('t','nutzinc',g(6*np.cos(u),6*np.sin(u),18),np.stack([6*np.cos(u),6*np.sin(u)],1),dens=1.6)
 a=2.0;g=Fr(AX(186*cos(a),186*sin(a),74),AX(-sin(a),cos(a),0),AX(cos(a)*-.35,sin(a)*-.35,1.))
 disc('valve','rubber',AX(184*cos(a),184*sin(a),66),[(7,0),(6,10),(4.6,14),(4.6,28),(5,29),(5,35),(0,36)],AX(-.3*cos(a),-.3*sin(a),1),12,dens=1.8)
 with part('weight',2):t=np.linspace(-.12,.12,5)-1.1;sheet('w','lead',np.array([AX(r*np.cos(t),r*np.sin(t),h) for r,h in((206,99.6),(207,106),(200,107),(198,92))]),M0,.8,'u',1.4,(4,3))
def cap():
 """Pressed chrome cap of the 2003-11 police wheel, from the part itself (ebay 326660132176) and photo t6: domed outer ring, sunken channel,
 five low blunt domes over the nuts, raised flat plate cut away round each nut."""
 A=[2*pi*j/5+.3 for j in range(5)];D=np.radians([-36,-30,-25.5,-23,-17,-9,0,9,17,23,25.5,30]);t=np.concatenate([a+D for a in A]+[[A[0]+2*pi-pi/5]]);d=np.abs((t-.3+pi/5)%(2*pi/5)-pi/5);q=np.sqrt(np.maximum(24.**2-(57.2*np.sin(d))**2,0));pent=lambda k:k/np.cos(pi/5-d);hit=57.2*np.sin(d)<24
 ro=np.where(hit,np.maximum(57.2*np.cos(d)+q,pent(52)),pent(52));ri=np.where(hit,np.minimum(57.2*np.cos(d)-q,pent(43)),pent(43));zo=lambda r:np.interp(r,[50,62,72,82,90,93.5,95],[81,80.3,79,76.5,73,70,66]);c=lambda k:np.full(len(t),float(k));lerp=lambda k:ro+(95-ro)*k
 R=[(c(95),c(62)),(c(95),c(66)),(c(93.5),c(70)),(c(90),c(73)),(lerp(.45),zo(lerp(.45))),(ro+1.6,zo(ro+1.6)),(ro,zo(ro)-.6),(ro-1.8,c(76.6)),(ro-3,c(76)),(ri+3,c(76)),(ri+1.6,c(76.8)),(ri,c(82)),(ri-1.8,c(83.2)),(ri*.5,c(83.7)),(c(0),c(83.8))]
 with part('cap'):
  sheet('c','chrome',np.array([AX(r*np.cos(t),r*np.sin(t),z) for r,z in R]),M0,.45,'u',1.4,(6,11),even=False)
  for j,a in enumerate(A):turn(f'n{j}','chrome',[(16.4,-1),(16,1.5),(15.4,5.5),(13.8,8.2),(10.5,9.9),(5.5,10.8),(0,11)],AX.at(57.2*cos(a),57.2*sin(a),76),16,tol=.5,dens=1.4)
def model():tyre();rim();cap()
