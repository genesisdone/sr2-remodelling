exec(open('@TEMP@/ed13.py').read())
cut('engineparts.py','def enginesensors():','def flexplate():','''def enginesensors():
 """After shop_1w7z6c315ab_1-4 and shop_1w7z6b288ab_1-4, whole, with the barrel that goes into the engine: flat ear with a metal bush across the barrel. The crank sensor's arm runs off on the other side of the ear and bends up by 36 degrees to its plug,
 the cam sensor's plug carries on straight out. One bolt each and the car's own connector with its two wires pushed on."""
 for n,o,x,r,W in(('cranksensor',(-112,-564,-14),(.55,0,.835),5.6,[(-158,-612,-42),(-168,-606,-10),(-164,-590,24),(-161,-574,50),(-162,-570,90),(-170,-572,118),(-194,-574,146),(-196,-576,216),(-180,-576,262),(-172,-542,306),(-171,-462,326)]),('camsensor',(226,-560,196),(.8,0,-.6),8.3,[(234,-636,218),(224,-632,248),(226,-608,288),(238,-552,318),(244,-452,308)])):
  k=n=='cranksensor';f=Fr(A(*o),x,np.cross((0,-1,0),x))
  disc(n,'plastic',f.o,([(0,-42),(5.4,-42),(5.4,-14),(6.4,-13),(6.4,-4),(r,-3),(6.6,6),(6.6,12),(5,14.6),(0,14.6)] if k else [(0,-25),(r,-25),(r,-3),(r-1.2,-2),(r+.6,0),(r+.6,7.5),(r-.4,12),(0,12)]) if lod<2 else [(0,-4),(r+1,-4),(r+1,12),(0,12)],f.z,14,upto=3)
  slab(n+'ear','plastic',rounded([(0,-r-1),(19,-9.5),(19,9.5),(0,r+1)],[1,9.4,9.4,1],(4,3,3,1)[lod]),6.5,f.at(0,0,0),b=.8,upto=1);disc(n+'bush','boltzinc',f(19,0,6.2),[(6.4,-1),(6.4,.8),(0,.8)],f.z,14,upto=1);bolt(n+'bolt',f.at(19,0,7),8,5,False,'boltzinc',0)
  if k:d=unit(-f.x*cos(.63)+f.z*sin(.63));p=f(0,0,8);q=p-f.x*17;tube(n+'neck','plastic',[p,p-f.x*11,q,q+d*7],6.4,n=8,k=6,upto=3);g=Fr(q+d*5,f.y,np.cross(d,f.y))
  else:d=f.z;p=f(0,0,10);q=p+d*4;tube(n+'neck','plastic',[p,q],7.9,n=8,k=2,upto=3);g=Fr(q-d*1,f.y,np.cross(d,f.y))
  g=g if g.z@d>0 else Fr(g.o,-g.x,g.y);socket(n+'plug','plastic',g,17 if not k else 15,14 if not k else 13,19,3,9,2 if k else 3);box(n+'connector','plasticgrey',g(0,0,10),14.4 if not k else 12.4,11.4 if not k else 10.4,20,2,x=g.x,y=g.y,n=1,upto=3,low=True);e=g(0,0,29)
  tube(n+'wire','loom',[e-d*(9 if lod>2 else 3),e+d*4,*[A(*v) for v in W[(2 if k else 1) if lod>2 else 0:]]],(3.4,3.4,3.7,4.6)[lod],n=(6,6,4,4)[lod],k=12,upto=3,tol=(1.,1.,1.,.08)[lod],right=(.6,.6,-.5) if k else (1,0,0))
''')
