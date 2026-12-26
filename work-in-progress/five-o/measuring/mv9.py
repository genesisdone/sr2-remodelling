import sys,re;sys.path.insert(0,"@TEMP@")
from edx import ed
ed('cast/gearcase.py',[
("length 22 in = whole gearbox 32.5 in less the 10.5 in rear housing)","solved for a case of 22 in)"),
("meets all twelve holes within 2.3 mm.","meets all twelve holes within 2.3 mm.\nThe model then presses it in length by 21.25/22 (gearbox.py, KY): whole gearbox 32.5 in (published) less the 11.25 in rear housing of the police car; left free, the photos ask for 20.9 in."),
("((458,-132,25,-34,-8,16))","((458,-132,25,-34,-8,16))") if 0 else ("(458,-132,25,-34,-8,16)","(462,-110,20,-34,-12,14)"),
(" for y,z in((40.7,-98.5),(102,-93.8)):"," for y,z in((38.7,-100.2),(108.1,-92.2)):"),
(" for x,z in S3+SM:C.cut("," for k,(x,z) in E7.items():d=34 if k[0]=='T' else 28;C.cut(cyl((x,d,z),(x,d+30,z),13.4,.8),1) # room for the bolt heads\n C.add(cyl((20,539,80),(20,539,104),6,.8),3);C.add(cyl((20,539,98),(20,539,112),10,3),1) # breather\n for x,z in S3+SM:C.cut(")])
s=open('gearbox.py',encoding='utf8').read();nl='\r\n' if '\r\n' in s else '\n';s=s.replace('\r\n','\n')
def cut(a,b,new):
 global s
 i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
cut('def bell():','def converter():','''def bell():
 "Case and bell: one aluminium casting (cast/gearcase.py) with everything that is cast on: ribs, towers, eyes, servo housings, seats, the rail for the pan and the pump's cover inside. Here the parts that go onto it."
 castpart('case','castalu','gearcase',place=lambda P:P*[1,KY,1])
 for j,(x,z,y) in enumerate(((67,220,34),(-67,220,34),(207,75,28),(-191,76,28),(217,9,28),(194,-72,28),(-192,-67,28))):bolt(f'bellbolt{j}',Fr((x,y*KY,z),(1,0,0),(0,0,-1)),13,9,False,'boltzinc',0)
 d=unit(A(.0,.09,-1.));o=A(-5,53*KY,-203.);disc('inspectplug','rubber',o,[(20,-9),(21.8,-6),(21.4,4),(25,4.6),(24,7),(17,7),(15,4.6),(0,4.2)],d,24,upto=2)
''')
cut('def tap(','def rail():','''def tap(name,x,y,z,r=6.6):
 "Hexagon plug in a pressure tap, single/gearbox_right.png: black, its collar on the end of the cast stub."
 d=-1 if x<0 else 1;disc(name,'boltzinc',(x,y*KY,z),[(0,-3),(5.4,-3),(5.4,0),(8.4,0),(8.4,1.6),(0,1.6)],(d,0,0),12,upto=1);nut(name+'h',(x+d*1.5,y*KY,z),(d,0,0),11,5,'boltzinc')
def case():
 for j,(x,y,z) in enumerate(((-169,332,-97),(-168,307,-98),(-166,263,-100),(-140,521,-88))):tap(f'tap{j}',x,y,z)
 slab('caselabel','label',rounded([(-35,-26),(35,-26),(35,26),(-35,26)],[4]*4,2),1.2,Fr((-113.1,294*KY,-9),(0,-1,0),(0,0,1)),b=0);disc('labelpin','castalu',(-114.2,284*KY,-3),[(5.4,0),(5,1.6),(3,2.8),(0,3.2)],(-1,0,0),12,upto=1)
''')
s=s.replace('RAIL=[(-171.45,180),(171.45,180),(171.45,443),(121,548.3),(-121,548.3),(-171.45,443)] # single/gear_under.png: straight up at the fluid pan','''KY=JOINT/558.8 # the casting was read for 22 in, see cast/gearcase.py
ZR=-112. # joint face of the pan
RAIL=[(x,y*KY) for x,y in((-134,186),(120,186),(152,196),(170,222),(173,300),(171,450),(143,549),(136,557),(-136,557),(-150,520),(-172,440),(-176,300),(-172,240),(-160,205))] # single/case_under.png: the bare face the pan is bolted to
PANB=[(x,y*KY) for x,y in((116,195),(52,195),(-57,195),(-130,199),(159,256),(161,346),(161,446),(134,533),(-127,535),(-161,446),(-166,351),(-167,258),(55,549),(-40,549))]''')
s=s.replace('JOINT=558.8','JOINT=539.75').replace("f=Fr((0,0,-166));L=loop_in(RAIL,24);slab('panrail','castalu',L,15,f.at(0,0,1),b=1.5);","f=Fr((0,0,ZR-1.6));L=loop_in(RAIL,14);")
s=s.replace("(28.5,-86.6),(35,-89)] #","(28.5,-86.6),(35,-88.9)] #").replace('RAIL,24+d,d','RAIL,14+d,d')
i=s.index(" u=lambda px,py:(180+");j=s.index(" g=Fr((0,408,-255)",i);s=s[:i]+" for j,(x,y) in enumerate(PANB):bolt(f'gpanbolt{j}',Fr((x,y,ZR-2.2),(1,0,0),(0,-1,0)),10,6,True,'boltzinc',0,6.)\n"+s[j:]
s=s.replace("g=Fr((0,408,-255)","g=Fr((0,395,ZR-90.5)").replace("(80,492,-254.6)","(80,474,ZR-90.1)")
cut(" k=(TAIL-5.7)/249;disc('tail'"," disc('tailseal'"," castpart('tail','castalu','geartail',move=(0,JOINT,0))\n")
s=s.replace("(42,-5),(42,0),(41.6,2.4),(40.4,4.4),(38.6,5.6),(36.5,6)","(30.6,-5),(30.6,1.6),(33,1.6),(33,3.4),(30,4),(29,5.4),(28.5,6)") if 0 else s
i=s.index(" for j in range(6):a=pi/6+2*pi*j/6;x,z=101");j=s.index(" # mount 3W1Z",i);s=s[:i]+" for j,(x,z) in enumerate(((72,72),(-71,72),(97,-30),(-91,-32),(70,-94),(-17,-94))):bolt(f'tailbolt{j}',Fr((x,JOINT+15.5,z),(1,0,0),(0,0,-1)),13,8,False,'boltzinc',0)\n"+s[j:]
s=s.replace("M_=597;zt=-85.;box('tailfoot','castalu',(0,M_,-66),157,52,38,7,upto=2,low=True);","M_=JOINT+70;zt=-77.5;")
s=s.replace("a=unit(A(.62,0,-.79));y_=A(0,1.,0);o=A(48,JOINT+146,-18);v=unit(np.cross(y_,a));disc('speedboss','castalu',o,[(0,-14),(18,-14),(17,13),(0,13)],a,20,upto=2)","a=A(1.,0,0);y_=unit(A(0,25,-5));o=A(61,JOINT+125,13);v=unit(np.cross(y_,a))")
s=re.sub(r"disc\('speedear'.*?upto=1\);","",s)
s=s.replace("x0=side_x(306,-122);f=Fr((x0+24,306,-122),(0,1,0),(0,0,1)) # c = outwards\n disc('sensorstub','castalu',(x0-8,306,-122),[(24,0),(24,32),(0,32)],(1,0,0),24,upto=2)\n","f=Fr((169.4,314*KY,-106),(0,1,0),(0,0,1)) # c = outwards; the seat is cast on\n")
s=s.replace("b=Fr((0,82,-118),(0,1,0),(0,0,1))","b=Fr((-6.6,38.7*KY+29,-97.2),(0,1,0),(0,0,1))")
s=re.sub(r" box\('cablefoot0'.*?low=True\)\n","",s)
i=s.index(" for j,(y,z) in enumerate(((274,-68),(272,-103))):");j=s.index(" with part('dipring'",i);s=s[:i]+''' a=unit(A(-.984,-.179,0));o0,o1=A(-150,216*KY,-8),A(-147,213*KY,-57)
 for j,(o,P) in enumerate(((o0,[(-206,196,-26),(-214,172,-62),(-216,120,-92),(-222,40,-112),(-220,-10,-113),(-192,-100,-104),(-154,-200,-80),(-152,-330,-80)]),(o1,[(-200,186,-78),(-209,150,-104),(-216,100,-120),(-222,40,-130),(-220,-10,-131),(-192,-100,-124),(-154,-200,-101),(-152,-330,-101)]))):
  nut(f'coolerfit{j}',tuple(o+a*.3),a,22,9,'boltzinc',deep=3.);nut(f'coolernut{j}',tuple(o+a*9.2),a,16,10,'boltzinc',deep=2.);tube(f'cooler{j}','plugsteel',[tuple(o+a*12),tuple(o+a*30)]+P,5,n=6,k=22,upto=2)
 a=unit(A(.09,0,1));o=A(-146.6,447*KY,-70) # wiring plug: single/gearbox_right.png, upright in its cast seat
 disc('gplug','plasticdark',o,[(0,-2),(11.8,-2),(11.8,20),(13.4,21),(13.4,25),(11.5,27),(11.5,33),(0,33)],a,20,upto=3);e=o+a*32;tube('gloom','loom',[e-a*2,e+a*14,(-158,418,14),(-160,360,42),(-152,280,86),(-142,205,140),(-118,100,198),(-104,40,232)],8,n=8,k=18)
 tube('gdip','trimblack',[(-148.6,192*KY,-106),(-148,192*KY,-78),(-152,184,-50),(-164,176,-6),(-184,130,80),(-196,60,190),(-192,42,290),(-184,38,336)],8,n=8,k=18)
 disc('dipcap','yellow',(-184,38,334),[(0,-2),(9.5,-2),(11,-.5),(11,20),(8,22),(5,30),(0,30)],unit(A(0,-.36,1)),16);t=np.linspace(-pi*.5,pi*1.5,13);c=A(-184,38,334)+unit(A(0,-.36,1))*44
'''+s[j:]
s=re.sub(r" x=side_x\(491,-47\)-3;f=Fr\(\(x,491,-47\),\(0,1,0\),\(0,0,1\)\);disc\('outseat'.*?tol=\.6\);"," f=Fr((113.2,480*KY,-5),(0,1,0),(0,0,1));",s)
# old shapes no longer used
i=s.index('def ray(L,t):');j=s.index('KY=JOINT');k=s.index('def bell_r(');l=s.index('def bell():');s=s[:i]+'JOINT=539.75;TAIL=285.75 # 21.25 + 11.25 = 32.5 in, the published length of the whole gearbox\n'+s[j:k]+s[l:]
i=s.index('BASE=[_px');j=s.index('JOINT=539.75;TAIL',i);s=s[:i]+s[j:]
s=re.sub(r'def _px\(x,y\):\n.*?\n.*?\n','',s,flags=re.S,count=1)
open('gearbox.py','w',encoding='utf8',newline='').write(s.replace('\n',nl))
