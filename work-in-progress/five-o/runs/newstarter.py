def starter():
 """6W1T-11000-AA after the workshop manual's three drawings of it in its place (A0050107, A0050109, A0050127) and the full-size photos full_starter, full_solenoid (on the engine) and full_starter2007 (on the ground). The drum is 78 mm across (manual); every other
 length is that photo's, .244 mm a pixel: 62 mm of cast housing, 101 of steel drum, thin end plate with a bearing cup, 48 of cone into the bell. The solenoid lies against it, outboard and below, 65 mm from axis to axis, under a red rubber boot."""
 f=FW_(-192,0,-34);tl=(.7,.8,.8,.6)[lod];t=radians(-135);u=f.x*cos(t)+f.y*sin(t);v=np.cross(f.z,u);s_=Fr(f.o+u*65,u,v) # u = from the motor to the solenoid
 disc('starternose','castalu',f.o,[(0,-48),(9,-48),(10.4,-46.6),(10.4,-40),(14,-38),(29,-14),(32,-2),(32,2),(0,2)] if lod<3 else [(0,-48),(10.4,-48),(32,-2),(0,-2)],f.z,24,tol=tl)
 for j in range(8 if lod<2 else 0):
  a=.2+j*pi/4;w_=f.x*cos(a)+f.y*sin(a);n_=np.cross(f.z,w_);q=np.array([(13,-38),(29,-14),(31,-1),(36,-1),(36,-8),(17,-38)],float);X=lambda e:np.array([f.o+w_*r+f.z*c+n_*e for r,c in q])
  with part(f'starterrib{j}',0,share='starterrib'):poly('a','castalu',X(1.6),q);poly('b','castalu',X(-1.6)[::-1],q[::-1]);sheet('e','castalu',np.array([np.r_[X(-1.6),X(-1.6)[:1]],np.r_[X(1.6),X(1.6)[:1]]]),M0,.2,'u',1.,(2,len(q)+1),rows=(0,1),cols=range(len(q)+1))
 # housing: flange with three lobes against the bell, round barrel, and the long pad that carries the solenoid's front end
 EA=(radians(100),radians(185),radians(300));a=np.linspace(0,2*pi,(91,41,25,9)[lod])[:-1];dd=lambda c:np.angle(np.exp(1j*(a-c)));q=40.5+sum(21*np.exp(-(dd(c)/.27)**2) for c in EA)
 slab('starterflange','castalu',loopz(np.stack([q*np.cos(a),q*np.sin(a)],1)),5,f.at(0,0,0),b=1.2 if lod<2 else 0,tol=(1.,1.,.3,1.)[lod])
 disc('starterhouse','castalu',f.o,[(38,3),(39.4,6),(39.4,61),(0,61)] if lod<3 else [(39.4,3),(39.4,61),(0,61)],f.z,28,tol=tl)
 for j,c in enumerate(EA if lod<3 else ()):
  g=f.at(51*cos(c),51*sin(c),0,np.degrees(c));lug(f'starterlobe{j}','castalu',g.at(0,0,4),9.5,20,8 if lod<2 else 5,2,shut=True);bolt(f'starterbolt{j}',g.at(0,0,24),10,8,True,'boltzinc',0)
 # solenoid seat: cast block round the front of the can with its rounded tip, the lever pin's boss across it
 g=Fr(s_(-6,0,0),u,v)
 if lod<3:
  slab('starterseat','castalu',loopz(rounded([(-30,-17),(14,-22),(27,-14),(27,14),(14,22),(-30,17)],[4,9,12,12,9,4],(4,2,1)[lod])),38,g.at(0,0,6),b=2.5 if lod<1 else 1.5 if lod<2 else 0,upto=2);disc('startertip','castalu',s_(3,0,8),[(13,0),(12,-5),(8,-8.4),(0,-9.4)][::-1],f.z,16,upto=1,tol=.8)
  disc('starterpin','castalu',s_(8,0,24)-v*15,[(9.4,0),(9.4,8.6),(8.8,9.4),(0,9.4)],-v,16,upto=2,tol=.7);disc('starterpincap','rubber',s_(8,0,24)-v*24.2,[(6,0),(5.6,3),(3,4),(3,9),(2.4,9.8),(0,9.8)],-v,12,upto=1,tol=.8)
 # drum, seam, end plate with four screws and the bright bearing cup
 disc('starter','galv',f.o,[(39,61.6),(39,163)],f.z,28,tol=tl);disc('starterseam','plasticdark',f.o,[(39.1,60.7),(39.1,61.9)],f.z,28,upto=1,tol=tl)
 disc('startercap','galv',f.o,[(40.4,162.6),(40.4,164.6),(39.6,165.6),(0,165.6)] if lod<2 else [(40.4,162.6),(40.4,165.6),(0,165.6)],f.z,28,tol=tl);disc('startercup','brightsteel',f.o,[(11.4,165),(10.6,167),(10.6,174),(9,176),(0,176)] if lod<2 else [(10.6,165),(10.6,176),(0,176)],f.z,18,upto=2,tol=tl)
 for j,c in enumerate((-15,60,150,240) if lod<3 else ()):c=radians(c);bolt(f'starterlong{j}',f.at(32*cos(c),32*sin(c),165.6),8,5,False,'boltzinc',0,8)
 # solenoid: zinc can, black stepped cap, boot over both studs, strap to the motor's own terminal
 disc('solenoid','galv',s_.o,[(0,43),(22,43),(25.4,45.4),(25.4,105),(24.4,106),(0,106)] if lod<3 else [(0,43),(25.4,43),(25.4,106),(0,106)],s_.z,24,tol=tl)
 disc('solcap','plastic',s_.o,[(24.2,105),(24.2,115),(22,115.6),(22,123),(20.6,124.4),(0,124.4)] if lod<2 else [(24.2,105),(24.2,124),(0,124)],s_.z,22,upto=3,tol=.8)
 if lod<3:
  b_=np.linspace(0,2*pi,25);L=[(x+r*cos(c),y+r*sin(c)) for x,y,r in((11,-4,12.5),(-11,5,10.5)) for c in b_];from scipy.spatial import ConvexHull;H=np.array(L)[ConvexHull(np.array(L)).vertices]
  slab('solboot','rubberred',loopz(H[::1 if lod<1 else 2]),21,s_.at(0,0,122),b=4. if lod<1 else 2.5 if lod<2 else 0,upto=2,tol=.4);slab('solbootlow','rubberred',loopz(rounded([(-24,-9),(26,-15),(26,8),(-24,14)],[8]*4,(4,2,1)[lod])),9,s_.at(0,0,119),b=1.6 if lod<2 else 0,upto=2)
  tube('solstrap','braid',[s_(-14,8,126),s_(-24,10,140),s_(-31,9,150),s_(-37,6,158),s_(-40,3,166)],4.4,n=6,k=8,upto=1);box('soltab','plasticdark',f(26*cos(t),26*sin(t),167),16,14,3,2,x=u,y=v,n=1,upto=1)
 # cable: black sleeve out of the boot, brown cable round under the drum, corrugated sleeve forward along the sump
 P=[s_(-6,-8,131),s_(-10,-24,134),s_(-18,-40,138),s_(-30,-52,146)];d=P[3]-P[2]
 tube('startsleeve','rubber',P[:3],8.4,n=8,k=5,upto=2);tube('startwire','cablered',[P[1],P[2],P[3],A(-176,-168,-104),A(-166,-196,-94)],6.4,n=8,k=8,upto=3)
 tube('startloom','loom',[A(-168,-190,-96.5),A(-164,-212,-88),A(-163,-262,-84),A(-164,-330,-82)],9.4,n=8,k=8,upto=2);tube('starttap','cableyellow',[P[1]+f.z*4,P[2]+A(-6,-6,-16),P[3]+A(-4,-10,-22),A(-172,-190,-98)],2.2,n=5,k=10,upto=1)
