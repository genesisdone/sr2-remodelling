F={}
def r(f,a,b,c=1):
 s=F.setdefault(f,open(f,encoding='utf8',newline='').read());nl='\r\n' if '\r\n' in s else '\n';a=a.replace('\n',nl);b=b.replace('\n',nl);assert s.count(a)==c,(f,a[:90],s.count(a));F[f]=s.replace(a,b)
r('beltparts.py',"[(55+12.4*cos(q)","[(47+12.4*cos(q)");r('beltparts.py',"(22,-63),(36,-68)","(18,-63),(30,-68)");r('beltparts.py',"(55-5.9*cos(q)","(47-5.9*cos(q)");r('beltparts.py',"(68.5,-46),(66,-28),(46,-48)","(62.5,-46),(63.5,-28),(44,-48)")
r('beltparts.py',"loopz(L),29,f.at(0,0,-58.4)","loopz(L),23.2,f.at(0,0,-47.9)");r('beltparts.py',"f.at(s*55,-78,-29.4)","f.at(s*47,-78,-24.7)");r('beltparts.py',"f(s*55,-78,-29.4),[(0,-29),(5,-29)","f(s*47,-78,-24.7),[(0,-23),(5,-23)")
r('beltparts.py',"((54,55),(79,55),(79,31),(73,9),(66,-6),(60,8),(52,30))","((48,55),(73,55),(73,31),(69,9),(64,-6),(58,8),(48,30))");r('beltparts.py',"(L[0]==(s*54,55)).all()","(L[0]==(s*48,55)).all()")
r('partfin/V8Drive.py',"np.abs(p.x)-55,p.z-254","np.abs(p.x)-58.8,p.z-262.5")
r('drivetrain.py',"with group('Alternator'):alternator();altbracket()","""with group('Alternator'):
  # body 1.25 times what it was: beside its published 61 mm pulley the side photo shows it that much bigger, its hooks then stand 117 mm apart as the two holes in the front of the block do (longblock_front.png); axis 97 mm over those holes
  a=len(parts);alternator();grow(a,(1.25,)*3,(0,-611,332),(0,0,28),('altpulley',));a=len(parts);altbracket();grow(a,(1.125,1.125,1.),(0,-561,387),(0,12.5,41.7))""")
r('drivetrain.py',"BELT=66.6\n","""BELT=66.6
def grow(a,k,o,d,keep=()):
 "Scales the pieces built since `a` about o and moves them by d; bolts and screws keep their real size and only move with their hole."
 o,k,d=A(*o),np.array(k,float),A(*d)
 for n,i,j in parts[a:]:
  P=np.array(V[i:j]);c=P.mean(0)
  if n.startswith(tuple(keep) or ('?',)):Q=P
  elif 'bolt' in n or 'screw' in n or 'long' in n:Q=P+(c-o)*(k-1)
  else:Q=o+(P-o)*k
  V[i:j]=(Q+d).tolist()
""")
r('drivetrain.py',"(0,332,30.5,1),(-174,246,38,1),(-232,-16,50,1),TP","(0,360,30.5,1),(-174,246,38,1),(-222,-4,50,1),TP");r('drivetrain.py',"TP=(-151.5,141.5,38,-1)","TP=(-125,149,38,-1)")
r('engineparts.py',"W_=np.deg2rad(115-174.3)","W_=np.deg2rad(97.2-174.3)");r('engineparts.py',"x,z=-232,-16;f=Fr(A(x,-616,z)","x,z=-222,-4;f=Fr(A(x,-616,z)")
r('beltparts.py',"f=Fr(A(-232,-616,-16),(-1,0,0),(0,0,1))","f=Fr(A(-222,-616,-4),(-1,0,0),(0,0,1))")
r('enginetop.py',"(-388 if s>0 else -396)+j*100. # cylinders 100 mm apart (published bore spacing); the ports lie on their middles","(-378 if s>0 else -400)+j*100. # cylinders 100 mm apart (published bore spacing), the two banks 22 mm off each other (block_left/right.png); the ports lie on their middles\nMID=lambda s,j:-325.+86*j+(43. if s>0 else 0.) # where the inlet pipes cross the middle: side by side, the first one behind the water pipe")
r('drivetrain.py',"p=[(-s*84,a,268),(-s*80,a,322),(-s*44,a,366),(s*18,a,384),(s*72,a,362),(s*102,a,318),(s*116,a,284),(s*136,a,257)];","c=MID(s,j);p=[(-s*84,c,268),(-s*80,c,322),(-s*44,c,366),(s*18,c*.96+a*.04,384),(s*70,c*.62+a*.38,364),(s*102,c*.16+a*.84,318),(s*116,a,284),(s*136,a,257)];")
r('drivetrain.py',"circle(23.5*(1,1.03,1.07,1.07)[lod]","circle(21.6*(1,1.03,1.07,1.07)[lod]")
r('drivetrain.py',"q=ring(190,410,25,4);f=Fr((0,-246,0))","q=ring(190,336,25,4);f=Fr((0,-174,0))")
r('intakeparts.py',"((-438,-224),(-120,-52))","((-344,-224),(-120,-14))")
r('intakeparts.py',"P=[(-140,-462,272),(-135.5,-461,288),(-126,-458,303),(-114,-450,316),(-102,-430,328),(-86,-406,342),(-60,-393,350),(0,-390.4,351),(60,-393,350),(82,-406,339),(96,-428,316),(103,-448,294),(112,-460,278),(127,-470,271)]","P=[(-140,-462,272),(-133,-460,286),(-118,-456,296),(-98,-448,302),(-86,-432,308),(-81,-410,322),(-75,-387,346),(-60,-368,369),(-38,-363,377),(0,-362.4,378),(38,-363,377),(60,-368,369),(75,-387,346),(82,-410,321),(89,-434,304),(100,-452,291),(113,-462,279),(127,-470,271)]")
r('intakeparts.py',"in enumerate((-56,56)):disc(f'crosspost{j}','castalu',(x,-392.4,350),[(0,0),(12,0),(11.5,8),(10.6,14),(9.8,19.5),(9.5,25),(9.5,36.9),(0,36.9)] if lod<2 else [(0,0),(11,0),(9.5,36.9),(0,36.9)]","in enumerate((-63,63)):disc(f'crosspost{j}','castalu',(x,-367.1,366),[(0,0),(13,0),(12.5,12),(11.6,26),(10.8,38),(10.5,48),(10.5,62.5),(0,62.5)] if lod<2 else [(0,0),(12,0),(10.5,62.5),(0,62.5)]")
for f,s in F.items():open(f,'w',encoding='utf8',newline='').write(s)
import ast;[ast.parse(open(f,encoding='utf8').read()) for f in F];print('ok')
