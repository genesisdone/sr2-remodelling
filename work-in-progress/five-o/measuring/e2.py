import re,json
def rd(f):
 s=open(f,encoding='utf8',newline='').read();return s.replace('\r\n','\n'),'\r\n' in s
def wr(f,s,cr):open(f,'w',encoding='utf8',newline='').write(s.replace('\n','\r\n') if cr else s)
s,cr=rd('intakeparts.py');a=s.index("def pressuresensor():");b=s.index("def throttlesensor():")
s=s[:a]+'''def pressuresensor():
 """After ford_cm5229.png (from above), _b, _c, _d: 3F2Z-9G756-AC, a thick black moulding held by two bolts through brass bushes, a round cap with the hose nozzle, four-pin plug housing with its latch opposite.
 Scale: the bush holes are 88 pixels for the 6.6 mm of an M6 bolt, which makes it 59.4 mm wide; a shop prints 2.33 inches."""
 f=Fr((-142,-318,349.6),(0,1,0),(-1,0,0));o=[(-14.5,-15.6),(14.5,-15.6),(30.2,-4),(30.2,4),(14.5,15),(-14.5,15),(-30.2,4),(-30.2,-4)]
 slab('regulator','plastic',rounded(o,[2,2,7,7,2,2,7,7],3 if lod<1 else 1),13.6,f,b=.8 if lod<1 else 0,tol=(.3,.7,.8,1.)[lod])
 solid('regbody','plastic',f,[(ring(21,35,1.6,1)+[-1.6,2.2],10),(ring(21,35,1.6,1)+[-1.6,2.2],16.2)],2,tol=.8)
 if lod<3:
  for j,s in enumerate((-1,1)):disc(f'regbush{j}','brassplate',f(s*20.5,0,8),[(6.9,0),(6.9,6),(0,6)],f.z,12,upto=1);bolt(f'regscrew{j}',f.at(s*20.5,0,14),8,5,True,'boltzinc',0,8)
  disc('regcap','plastic',f(-3.4,-1.7,14),[(7.4,0),(7.1,13),(6.2,14),(0,14)],f.z,16,upto=2);disc('regnozzle','plastic',f(-3.4,-4,20.5),[(0,0),(3.8,0),(3.8,19.8),(4.4,20.2),(3.9,25.6),(2.7,25.6),(2.6,19),(0,19)] if lod<2 else [(0,0),(4,0),(4,25.6),(0,25.6)],-f.y,12,upto=2)
  p=Fr(f(-2.5,18,10),f.x,-f.z);socket('regplug','plastic',p,28,17,26,5.,13);box('reglatch','plastic',f(-2.5,33.5,18),13.5,17,3.2,1.,x=f.x,y=f.y,n=1,upto=2);box('regconn','plasticgrey',p(0,0,15),24,13,26,2,x=p.x,y=p.y,n=1,upto=2)
  tube('regwire','loom',[p(0,0,38),p(0,0,50),p(6,16,50),p(20,32,24),p(26,33,14)],3.4,n=6,k=6,upto=1)
'''+s[b:]
wr('intakeparts.py',s,cr)
s,cr=rd('engineparts.py');a="d=unit(A(.12,-.99,0));f=Fr((169,-499,-38)";assert a in s;s=s.replace(a,"d=unit(A(.05,-1,0));f=Fr((163,-499,-36)");wr('engineparts.py',s,cr)
s,cr=rd('drivetrain.py')
for a,b in(("[(0,0),(44.6,0),(46.6,2.5),(46.6,80),(42.5,90),(20,94.7),(0,94.7)]","[(0,0),(45,0),(46.6,1.2),(46.6,3),(45.6,4.2),(45.6,84),(41.5,92),(20,97.4),(0,97.4)]"),("3.73 in high (RockAuto 13771905)","3.836 in high (RockAuto 13771905)"),("(38,-9),(38,-.5),(0,-.5)],d,20,upto=2)","(38,-9),(38,-.5),(0,-.5)],d,20,upto=2,tol=(.7,1,1,1)[lod])")):
 assert s.count(a)==1,a;s=s.replace(a,b)
wr('drivetrain.py',s,cr)
s,cr=rd('partsizes.py');s=re.sub(r"s\('oilfilter','long',3\.73\*IN,'?6128340'?,'Oil Filter Height \(IN\)',tol=\.03\)","s('oilfilter','long',3.836*IN,13771905,'Height')",s);print(re.findall(r"s\('oilfilter'.{0,70}",s),re.findall(r"'fuel pressure sensor'.{0,600}",s));wr('partsizes.py',s,cr)
