import sys;sys.path.insert(0,"@TEMP@")
from edx import ed
ed('cast/v8side.py',[(" C.add(box((0,-14,-36),(31,10,28),4),8) # thick wall behind, toward the engine\n",""),
("C.cut(box((0,FACE-20,-36),(90,20,80),.5),.5) # planed mounting face","for s in(1,-1):C.cut(box((s*66,FACE-20,-36),(28,20,80),.5),.5) # planed feet; between them the round body reaches into the hollow of the cover"),
("(290,-366,96),h)","(290,-366,112),h)"),("C.cut(cyl(p+A(14,0,0),p+A(60,0,0),10.4,.6),.8)","C.cut(cyl(p+A(14,0,0),p+A(25,0,0),10.4,.6),.8)"),
("box((176,-452,-57),(23,16.5,16),5)","box((182,-452,-57),(21,16.5,16),5)"),("for x in(165,188)","for x in(173,193)"),("(196,-452,-58),(208,-453,-66)","(200,-452,-60),(213,-453,-69)"),("(204,-453,-63),(214,-453,-70)","(207,-453,-64.8),(220,-453,-73.8)"),
(" C.cut(cyl(W[-1]-e*26,W[-1]+e*8,15.4,.6),.8)"," C.cut(cyl(W[-1],W[-1]+e*40,30,.2),.4);C.cut(cyl(W[-1]-e*26,W[-1]+e*8,15.4,.6),.8)")])
ed('cast/v8cover.py',[("a,b=P(792,655,-520),P(762,618,-524);C.add(cyl(a,b,11,1.5),6);C.cut(cyl(a+(a-b)*.1,a-(a-b)*.5,4.3,.4),.7)\n a,b=P(912,523,-512),P(888,534,-514);C.add(cyl(a,b,7,1.2),5)",
"for x,z,r in((212.9,74,9.6),(135.7,-4.2,8.6)): # two feet of the steering pump, their flat ends cut at 45 degrees\n  e=A(x,-522,z);d=A(R2,0,-R2);C.add(cyl(e-d*24,e,r,.8),7);C.cut(cyl(e-d*16,e+d*4,3.6,.3),.5)")])
ed('cast/v8block.py',[(" for x,y in((587,282)"," for x,z in((207.2,67.8),(148.9,9.5)): # the pump's two rear bolts\n  d=A(2**-.5,0,-2**-.5);e=A(x,-477.4,z);C.add(cyl(e-d*34,e,9.8,1.),7);C.cut(cyl(e-d*16,e+d*4,3.6,.3),.5)\n for x,y in((587,282)")])
s=open('beltparts.py',encoding='utf8',newline='').read();nl='\r\n' if '\r\n' in s else '\n';s=s.replace('\r\n','\n')
i=s.index("def steeringpump():");j=s.index("def compressorextra")
s=s[:i]+'''PUMP=(192.5,-530,16.5) # shaft: 26 mm off the slanting face of the bosses on cover and block, midway between them (cast/v8side.py)
def steeringpump():
 """Steering pump 3W1Z-3A674-AA: casting cast/v8side.py on its slanting face; here what is screwed and pressed into it: shaft, sunk cover with its key, four long bolts, plug, return fitting with the ridged hose neck."""
 f=Fr(A(*PUMP),(S2_,0,S2_),(S2_,0,-S2_)) # a up along the face, b out, c back
 castpart('steerpump','blackcast','v8pump',place=lambda P:np.array(f.o)+P[:,:1]*f.x+P[:,1:2]*f.y+P[:,2:]*f.z)
 disc('steershaft','plugsteel',(PUMP[0],-616,PUMP[2]),[(20,4),(20,10),(12,12),(12,20)],(0,1,0),16,upto=2)
 if lod<3:
  disc('steercover','blackcast',f.o,[(0,-8.2),(27,-8.2),(27,-4.6),(25.4,-3.8),(23,-4.6),(0,-4.6)] if lod<2 else [(0,-8.2),(27,-8.2),(27,-4.4),(0,-4.4)],f.z,28,upto=2,tol=.6);slab('steerkey','blackcast',rounded([(-11,-7),(6,-10),(12,0),(6,10),(-11,7)],[2]*5,2 if lod<1 else 1),3.4,f.at(0,0,-5),b=.8 if lod<1 else 0,upto=1)
  disc('steerplug','blackcast',f(22,37,-7.4),[(0,0),(6.5,0),(6.5,1.6),(5,2.6),(0,2.6)] if lod<2 else [(0,0),(6.5,0),(6.5,2.4),(0,2.4)],f.z,14,upto=1)
 for j,(a,c) in enumerate(((54.8,-58.6),(-54.8,-58.6),(46.7,-14.),(-35.8,-14.)) if lod<3 else ()):bolt(f'steerbolt{j}',Fr(f(a,22,c),f.x,np.cross(f.y,f.x)),10,8,True,'boltzinc',0,16)
 g=Fr(f(33,52,-34),f.x,np.cross(f.y,f.x));e=Fr(g.o+f.x*8,f.y,f.z);bolt('steernut',Fr(g.o+f.y*9,f.x,np.cross(f.y,f.x)),22,12,False,'blackcast',0,10,True)
 disc('steerneck','blackcast',f(44,56,-34),[(0,-8),(8.4,-8),(8.4,12),(10,14),(10,17),(8.6,19),(8.6,27),(10,29),(10,31),(8,33),(5.6,33),(5.6,27),(0,27)] if lod<2 else [(0,-20),(9,-20),(9.6,32),(0,32)],f.x,18,upto=3,tol=(.4,.7,.7,.5)[lod])
'''+s[j:]
s=s.replace("(-(16)","(-(16)");open('beltparts.py','w',encoding='utf8',newline='').write(s.replace('\n',nl))
ed('drivetrain.py',[("(200,30,71.5,1)","(192.5,16.5,71.5,1)"),("pulley('steerpulley',200,30,71.5","pulley('steerpulley',192.5,16.5,71.5"),("(-222,-4,50,1)","(-225,-7,50,1)"),("(0,0,0),(10,0,12))","(0,0,0),(7,0,9))")])
s=open('drivetrain.py',encoding='utf8',newline='').read();nl='\r\n' if '\r\n' in s else '\n';s=s.replace('\r\n','\n')
i=s.index(" d=unit(A(.94,-.06,-.32));o=A(188,-476,-22);");j=s.index(" oilswitch()\n")
s=s[:i]+''' # can behind the steering pump on the round seat of the adapter, which is a casting on the black milled face of the block (cast/v8side.py)
 castpart('filterbase','castalu','v8adapter')
 d=unit(A(.94,-.03,-.34));o=A(196,-417,-14);disc('oilfilter','filter',o,[(0,.6),(45,.6),(46.6,1.8),(46.6,3.4),(45.6,4.6),(45.6,84),(41.5,92),(20,97.4),(0,97.4)],d,24,dens=1.4)
 if lod<3:
  for j,(y,z) in enumerate(((-467.2,69.5),(-397.5,47.3),(-460.1,44.1),(-442.6,-12.2))):bolt(f'filterbolt{j}',Fr((177,y,z),(0,1,0),(0,0,1)),10,8,True,'boltzinc',0)
  for j,x in enumerate((173,193)):disc(f'coolerend{j}','galv',(x,-466,-57),[(7.4,0),(7.4,2.6),(9.4,3),(9.4,9),(8.4,11),(8.4,22),(9.6,24),(8.4,30),(0,30)] if lod<1 else [(7.4,0),(9.4,3),(9.4,30),(0,30)],(0,-1,0),14,upto=2)
'''+s[j:]
open('drivetrain.py','w',encoding='utf8',newline='').write(s.replace('\n',nl))
ed('engineparts.py',[("d=unit(A(.05,-1,0));f=Fr((163,-499,-36),","d=unit(A(.82,-.06,-.56));f=Fr((209.5,-453,-66.6),")])
