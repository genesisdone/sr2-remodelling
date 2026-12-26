"tangent lines of each pipe in the plane x = const: y where the line of sight passes z = 40 and z = 70 (over the coil towers)"
exec(open('mfrun.py').read().split('PAIR=')[0])
for x in(40,0,-40):
 print('x',x)
 for k in range(1,9):
  r=[]
  for v,t in E[k].items():
   C,d=rays(v,t);s=(x-C[0])/np.where(abs(d[:,0])<1e-6,1e-6,d[:,0]);
   # pixel edge interpolated so that the ray meets x at z=55
   s=(55-C[2])/d[:,2];X=C[0]+s*d[:,0];Y=C[1]+s*d[:,1];o=np.argsort(X);sl=d[:,1]/d[:,2]
   if X.min()<x<X.max():
    g=np.diff(np.sort(X));y=np.interp(x,X[o],Y[o]);r.append(f'{v}: y {y:.1f} at z55, slope {np.interp(x,X[o],sl[o]):.2f}')
  print(k,' | '.join(r))
