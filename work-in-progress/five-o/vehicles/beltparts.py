"""Second pass over what the belt drives, each part after close photos of the right year: the 200 A police alternator with its bracket and heat shield, idler pulley, steering pump, compressor details.
Loaded after engineparts.py and replaces its first versions."""
def arc_(r,a0,a1,n):t=np.linspace(a0,a1,n);return [(r*cos(q),r*sin(q)) for q in t]
def ccw(q):q=np.array(q,float);return q if (q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1]).sum()>0 else q[::-1]
def strip(name,kind,f,a,rows,w,deep,twist=0.,share=None,mat=None,round_=False):
 "Fin that follows a turned shape: rows = (r,c) along its crest, w wide, its sides running `deep` into the shape below."
 P=np.array(rows,float);t_=unitrows(np.gradient(P,axis=0));nr=np.stack([-t_[:,1],t_[:,0]],1);nr=nr*(1 if nr[len(P)//2,0]>0 else -1);G=[]
 for i,((r,c),q) in enumerate(zip(P,nr)):
  b=a+twist*(r-P[0,0]);u=f.x*cos(b)+f.y*sin(b);v=np.cross(f.z,u);G.append([f.o+u*(r-deep*q[0]*k)+f.z*(c-deep*q[1]*k)+v*(e*w/2) for e,k in(((-1,1),(-1,.165),(-.45,0),(.45,0),(1,.165),(1,1)) if lod<1 and round_ else ((-1,1),(-1,0),(1,0),(1,1)))])
 G=np.array(G);c_=G.shape[1]//2;n_=np.cross(G[1,c_]-G[1,c_-1],G[1,c_-1]-G[0,c_-1]);m_=G[1,c_-1]-G[1,0]
 if n_@m_<0:G=G[:,::-1]
 with part(name,1,share=share):
  sheet('r',kind,G,mat or M0,.2,'u',1.,(len(P),G.shape[1]),rows=range(len(P)),cols=range(G.shape[1]))
def screwx(name,f,r=5.5,h=4.):
 "Pan head screw with a real cross recess."
 if lod<1:
  k=r*.62;e=r*.17;X=[(k,-e),(k,e),(e,e),(e,k),(-e,k),(-e,e),(-k,e),(-k,-e),(-e,-e),(-e,-k),(e,-k),(e,-e)];a=np.linspace(0,2*pi,9 if r<=5 else 11);slab(name,'boltzinc',np.stack([r*np.cos(a),r*np.sin(a)],1),h,f,b=.9,holes=[np.array(X+X[:1])],upto=1)
 else:a=np.linspace(0,2*pi,9 if lod<2 else 6);slab(name,'boltzinc',np.stack([r*np.cos(a),r*np.sin(a)],1),h,f,b=0,upto=1)
def altsink(name,o,x,z):
 "One thin cooling fin; from the second level on only its edge."
 y=np.cross(z,x);Q=np.array([(-7.5,-.55),(7.5,-.55),(7.5,.55),(-7.5,.55)])*((1,1) if lod<2 else (1,1.8))
 if lod<1:box(name,'brightsteel',o,12.4,1.1 if lod<2 else 1.6,4.6,0,x=x,y=y,n=1,upto=2,low=False)
 else:
  with part(name,2,face=z):poly('t','brightsteel',o+z*np.array([[4.6],[4.6],[0],[0]])+Q[:,:1]*x+Q[:,1:]*y*[[1],[1],[2],[2]],Q) # leaning, so that it keeps its depth
def alternator():
 "The pulley alone, in the frame it was measured in; the machine behind it is altbody()."
 f=FW_(0,-616,332);G=[];[G.extend([(30.5,2.2+3.5*j),(27.9,3.5+3.5*j),(27.9,4.2+3.5*j),(30.5,5.4+3.5*j)]) for j in range(6)]
 disc('altpulley','brightsteel',f.o,[(0,-5),(22,-5),(24,-2),(30.5,-1.4),*G,(30.5,24),(30.5,31.4),(29.6,32.6),(25.5,32.6),(24.6,31),(24.6,27),(15.6,26.4),(15.6,28.4),(10.4,28.4),(9.2,27),(9.2,18),(0,18)],f.z,(28,26,24,16)[lod],tol=(.35,1.3,.9,.4)[lod])
def altfins(b):
 "The free blades of the finned half (alternator200_back, _plug): one every 7.4 degrees in line with the bars between the slots, from the ridge round the windows over the shoulder down to the slots, thinner at the edge as a die leaves them."
 if lod>1:return
 T=np.array([(48,64.7,62.),(57,64.7,56.),(65.4,62.2,50.5),(72.2,56,46),(76,46,39),(77,32.6,32.)] if lod<1 else [(48,64.7,62.),(62,64,52),(74,53,44),(77,32.6,32.)]);R=np.array([(48,62.),(57.,55.8),(63.4,52.6),(66.8,48),(69,41),(69,32.)] if lod<1 else [(48,62.),(60,54.6),(67,47),(69,32.)])
 for k in range(1,26):
  t=np.deg2rad(112+7.4*k);u=b.x*cos(t)+b.y*sin(t);w=np.cross(b.z,u)
  with part(f'altfin{k}',1,share='altfin',face=unit(u+b.z)):
   G=np.array([[b.o+u*r_+b.z*c_+w*e for r_,c_,e in((R[i,0],R[i,1],-2.1),(T[i,0],T[i,1],-1.2),(T[i,0],T[i,1],1.2),(R[i,0],R[i,1],2.1))] for i in range(len(T))]);sheet('r','altcase',G,M0,.05,'u',1.,(len(T),4),rows=range(len(T)),cols=range(4))
def altbody(at):
 """After alternator200_front, _side, _back, _plug, _ears, _grille (4W7Z-10346-AA, the 190/200 A police alternator of 2004-2010). Its two housings are one casting each, as the real ones are (cast/altcase.py): front with ring, four spokes, vanes, louvres, eyes, blocks and hooks; rear with fins, slots,
 windows, regulator field and screw seats. Here stands what is fitted into them: fan, laminated core, long screws, winding, cooling plates, grille, plug, boot, bolts. Final places in the engine; at = how much is added to every y afterwards."""
 D_=np.deg2rad;f=Fr((0,-509.3-at,337),(1,0,0),(0,0,1));b=Fr((0,-466-at,337),(-1,0,0),(0,0,1));T0=D_(4.5);q=lambda F:(lambda P:F.o+np.asarray(P)@np.stack([F.x,F.y,F.z]))
 castpart('alternator','altcase','altfront',place=q(f));castpart('altshell','altcase','altrear1' if lod<2 else 'altrear',place=q(b));altfins(b)
 if lod<3:
  disc('altdark','plasticdark',f.o,[(0,-2),(69.8,-2),(69.8,12.6),(66.4,20.2),(60.8,26),(54.4,26.6),(52,20.6),(0,20.6)] if lod<2 else [(0,-2),(69,-2),(69,12),(60,25),(0,20)],f.z,(18,24,24)[lod],upto=2,tol=(.5,.9,1.2)[lod])
  for j in range(4):t=T0+j*pi/2;screwx(f'altlong{j}',f.at(80.6*cos(t),80.6*sin(t),28.6),5.5,4.2)
  for j,m in enumerate((94.5,4.5,236)):screwx(f'althubscrew{j}',f.at(33*cos(D_(m)),33*sin(D_(m)),33.2),3.7,2.2) # bearing plate, half under the pulley
  a=np.linspace(0,2*pi,(97,29,15)[lod]);r=69.9+(.9*np.where((np.arange(97)//2)%2,1,-1) if lod<1 else 0);slab('altcore','lamina',np.stack([r*np.cos(a),r*np.sin(a)],1),47,f.at(0,0,-45.5),b=0,upto=2,tol=.02 if lod<1 else .6)
  for j in range(4):t=T0+j*pi/2;tube(f'altrod{j}','plugsteel',[f(80.6*cos(t),80.6*sin(t),-.6),f(80.6*cos(t),80.6*sin(t),-36.4)],3,n=8,k=2,upto=1,soft=False)
  disc('altwind','wound',b.o,[(65.4,1),(65.4,33)],b.z,28,upto=2,tol=.8);disc('altpit','plasticdark',b.o,[(26,54.4),(54,54.4)][::-1],b.z,20,upto=2)
  for j,(m,w) in enumerate(((126.6,.135),(149,.135),(171,.15),(201.5,.2),(231.5,.2),(260.7,.19),(284,.15),(309.4,.14))): # thin stamped cooling plates in every window
   for k in range(3):
    w_=D_(m)+w*((k+1)/2-1);v=b.x*cos(w_)+b.y*sin(w_);altsink(f'altsink{j}{k}',b(38.4*cos(w_),38.4*sin(w_),57.6),v,b.z)
  # grille of the regulator: its window lies turned, ten bright bars end just below the rim
  e=unit((-sin(.25),cos(.25)));g=Fr(b(38.7,11.6,58.8),b.x*e[1]-b.y*e[0],b.x*e[0]+b.y*e[1]);disc('altreghole','plasticdark',g(-24,0,4.1),[(2.4,0),(0,0)],g.z,10,upto=1,tol=.2)
  box('altregpit','plasticdark',g(0,0,-.3),11.8,31.4,.8,.3,x=g.x,y=g.y,n=1,upto=2,low=False)
  for j in range(10):box(f'altgrille{j}','brightsteel',g(0,-13.95+3.1*j,.4),11,1.5,5.4,.3,x=g.x,y=g.y,n=1,upto=2,low=False)
  for j,(x,y,r_,c) in enumerate(((-47.1,-35.,9.7,66.8),(43,-35.5,9.7,66.8),(32.3,37.7,7.2,67.4))):screwx(f'altseatscrew{j}',b.at(x,y,c-2.4),4.6,2.2)
  # plug seat in its niche, open to the top; boot over the battery post on its round foot
  v=b.y*cos(.223)+b.x*sin(.223);h_=b.x*cos(.223)-b.y*sin(.223);g=Fr(b(13.6,60,55)-20*v,h_,np.cross(v,h_));castpart('altplug','plasticdark','altplug',upto=2,place=q(g));[tube(f'altpin{j}','brass',[g(e_,5.4,16.5),g(e_,5.4,25)],.9 if lod<1 else 1.2,n=(5,4,3)[lod],k=2,upto=2,soft=False) for j,e_ in enumerate((-6,0,6))]
  p=b.at(-25.4,60.7,62.6);tube('altpost','boltzinc',[p(0,46,10.5),p(0,64,10.5)],4.1,n=8,k=2,upto=2,soft=False)
 p=b.at(-25.4,60.7,62.6);castpart('altboot','rubber','altboot',place=q(p))
 for s,n in((1,0),(-1,1)):
  bolt(f'altbolt{n}',f.at(s*55,-91.3,12.2),13,8,True,'boltzinc',0,1.);disc(f'altshank{n}','plugsteel',f(s*55,-91.3,12.2),[(0,-27),(5.9,-27),(5.9,-.4),(10.6,-.4),(10.6,.4),(0,.4)],f.z,12,upto=2)
def shorten(a):
 """The rear half came out 215 mm behind the pulley's face where the maker gives 209, its rear wall 185 where the side photo shows 178-183: drawn in, so that it clears the water pipe on the manifold as it must on the car. Before BELT is added the face stands at y -648.6."""
 for n,i,j in parts[a:]:
  Q=np.array(V[i:j]);q=Q[:,1]+648.6
  Q[:,1]=(q-8.6 if n in('altboot','altpost') or n.startswith(('altplug','altpin')) and 0 else np.interp(q,[0,120,185,196,230],[0,120,179.5,181.4,188]))-648.6;V[i:j]=Q.tolist()
def altbracket(at):
 """Ford's own plate (cast/sheets.py alt: alt_brackets_oem.png laid flat over its bolt holes) on what it is really screwed to: ears of the alternator 390 over the crank, posts of the water crossover at (60, -391.9) and (-70.2, -394.1), 362.3 high
 (three photos of the manifold solved together; the later engine of PICT7152 agrees within 4 mm). at = how much is added to every y afterwards."""
 castpart('altbracket','bracketblack','altbracket',place=lambda P:P-A(0,at,0))
 for s,n in((1,0),(-1,1)):bolt(f'altearbolt{n}',Fr((s*71.1,-485.9-at,392.6),(1,0,0),(0,1,0)),13,8,True,'boltyellow',0,18)
 for x,n in((60,0),(-70.2,1)):bolt(f'altpostbolt{n}',Fr((x,-392-at,364.4),(1,0,0),(0,1,0)),10,7,True,'boltyellow',0,18)
def idler():
 "After idlerpulley.png and enginebay_front.jpg: black moulded wheel with a rolled rim, a sunk ring, a raised ring, red seal round the bright bearing ring, one bolt."
 f=FW_(-174,-616,246);G=[q for j in range(6) for q in ((38,2.7+3.56*j),(35.6,4+3.56*j),(38,5.3+3.56*j))] if lod<1 else [] # SK89051: 81.5 over the lips, 76 on the ribs, 29.5 wide
 disc('idler','plastic',f.o,[(0,-1.75),(39.6,-1.75),(40.75,-.6),(40.75,1),(38,1.9),*G,(38,24.1),(40.75,25),(40.75,26.6),(39.7,27.75),(37.6,27.2),(34,24.4),(24.5,20.4),(20,19.4),(15.6,17.4),(14.4,17.4),(0,17.4)],f.z,(30,48,48,48)[lod],tol=(.2,.9,.6,.3)[lod])
 if lod<3:disc('idlerseal','sealred',f.o,[(14.2,16.8),(14.2,18.6),(0,18.6)] if lod<1 else [(15.4,16.8),(15.4,19.6),(0,19.6)] if lod<2 else [(15.4,24.2),(15.4,24.6),(0,25.4)],f.z,20,upto=1);disc('idlerrace','brightsteel',f.o,[(11.4,17),(11.4,20),(10.8,20.6),(0,20.6)] if lod<1 else [(10.6,17),(10.6,20.8),(10.4,21),(0,21)] if lod<2 else [(10.6,25.4),(10.6,25.8),(10.4,26),(0,27)],f.z,20,upto=1)
 bolt('idler_n',f.at(0,0,20.4 if lod<3 else 19.6),13,8,True,'boltyellow',0)
PUMP=(192.5,-530,16.5) # shaft: 26 mm off the slanting face of the bosses on cover and block, midway between them (cast/v8side.py)
def steeringpump():
 """Steering pump 3W1Z-3A674-AA: casting cast/v8side.py on its slanting face; here what is screwed and pressed into it: shaft, sunk cover with its key, four long bolts, plug, return fitting with the ridged hose neck."""
 f=Fr(A(*PUMP),(S2,0,S2),(S2,0,-S2)) # a up along the face, b out, c back
 castpart('steerpump','blackcast','v8pump',place=lambda P:np.array(f.o)+P[:,:1]*f.x+P[:,1:2]*f.y+P[:,2:]*f.z)
 disc('steershaft','plugsteel',(PUMP[0],-616,PUMP[2]),[(20,4),(20,10),(12,12),(12,20)],(0,1,0),16,upto=2)
 F_=Fr(f(0,0,-79),f.x,-f.y);n_=3 if lod<1 else 1 # front face, z forward
 if lod<3: # steel face plate of the seal in the outline of a keyhole, the bronze-colored seal in it, the ground shaft
  P_=[(20.4*cos(x),20.4*sin(x)) for x in np.linspace(-pi/2+.52,1.5*pi-.52,(29,15,9)[lod])]+[(-8.4,-21),(-11.4,-29.4),(-10,-31.4),(10,-31.4),(11.4,-29.4),(8.4,-21)]
  slab('steerplate','plugsteel',np.array(P_+P_[:1],float),1.2,F_.at(0,0,.1),b=.35 if lod<1 else 0,upto=2)
  disc('steerseal','brushedalu',F_.at(0,0,1.2).o,[(0,-.4),(14.6,-.4),(14.6,.5),(13.8,.9),(0,.3)],F_.z,24,upto=1,tol=.2)
  disc('steerrod','plugsteel',F_.o,[(0,0),(8.6,0),(8.6,34),(0,34)],F_.z,18,upto=2)
  h=Fr(f(38.2,41,-61),f.y,f.z);bolt('steercap_plug',h,22,8,False,'boltzinc',1,0,True)
  disc('steercover','blackcast',f.o,[(0,-8.2),(27,-8.2),(27,-4.6),(25.4,-3.8),(23,-4.6),(0,-4.6)] if lod<2 else [(0,-8.2),(27,-8.2),(27,-4.4),(0,-4.4)],f.z,28,upto=2,tol=.6);slab('steerkey','blackcast',rounded([(-11,-7),(6,-10),(12,0),(6,10),(-11,7)],[2]*5,2 if lod<1 else 1),3.4,f.at(0,0,-5),b=.8 if lod<1 else 0,upto=1)
  disc('steerplug','blackcast',f(22,37,-7.4),[(0,0),(6.5,0),(6.5,1.6),(5,2.6),(0,2.6)] if lod<2 else [(0,0),(6.5,0),(6.5,2.4),(0,2.4)],f.z,14,upto=1)
 for j,(a,c) in enumerate(((54.8,-58.6),(-54.8,-58.6),(46.7,-14.),(-35.8,-14.)) if lod<3 else ()):bolt(f'steerbolt{j}',Fr(f(a,17.9 if j<2 else 21.5,c),f.x,np.cross(f.y,f.x)),10,8,True,'boltzinc',0,16)
 v=f.y*.8829+f.z*.4695;g=Fr(f(11,48,-44.5)+v*18.6,f.x,np.cross(v,f.x));solid('steernut','boltyellow',g,[(np.array([(R_*cos(x),R_*sin(x)) for x in np.arange(7)*pi/3]),z) for R_,z in((12.6,-1.2),(13.86,.2),(13.86,24),(12.4,25.2))] if lod<2 else [(np.array([(13.6*cos(x),13.6*sin(x)) for x in np.arange(7)*pi/3]),z) for z in(-1.2,25)],1)
 disc('steerneck','boltyellow',g.o+v*13+f.x*11,[(0,-6),(8.2,-6),(8.2,14),(9.6,16.6),(9.6,19),(8.4,21.4),(8.4,27),(6.2,27.6),(6.2,16),(0,16)] if lod<2 else [(0,-6),(9,-6),(9.4,27.4),(0,27.4)],f.x,18,upto=3,tol=(.35,.7,.7,.5)[lod])
def compressorextra():
 "What a_c_compressor2.png shows besides the barrel: squared joint flange with corner bosses, rim at the rear cover, side rib along the barrel, wire plug of the clutch coil."
 f=Fr(A(-232,-616,-16),(-1,0,0),(0,0,1));f=Fr(f.o,(1,0,0),(0,0,1)) if 0 else f
 if lod<3:
  a=-.9;u=f.x*cos(a)+f.y*sin(a);g=Fr(f(50*cos(a),50*sin(a),9),np.cross(u,f.z),f.z);g=g if g.z@u>0 else Fr(g.o,-g.x,g.y);box('compcoilplug','plasticdark',g(0,0,-4),17,13,22,2.5,x=g.x,y=g.y,edge=1 if lod<1 else 0,n=1,upto=2)
