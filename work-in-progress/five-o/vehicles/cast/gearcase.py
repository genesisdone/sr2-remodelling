"""Case of the four-speed automatic gearbox (4R75W, 2004-08, three-bolt starter) with its bell, one aluminium casting. Gearbox axes: y = 0 in the joint face to the engine, + to the rear; x to the driver's side; z up, 0 = shaft.
Places come from eleven photos solved together (five-o-sheets/photofit.py: bell holes = the holes in the back of the block, for a case of 22 in: whole gearbox 32.5 in less the 10.5 in rear housing F3LP-7A040-AA); a twelfth photo of the bell mouth, not used in that, meets all twelve holes within 2.3 mm.
Left free, the photos ask for 20.9 in: they say little about the length, all known holes lie in the joint face; so the published length holds. The mount is published at 23.5 in, on tail_side its foot comes out at 24.6."""
import sys,json;sys.path.insert(0,'.')
from castlib import *
# outer edge of the joint face, read off case_front3 (cast/bellface.json) and drawn straight where the casting is straight
OUT=[(80,234),(-80,234),(-84,204),(-184,94),(-200,90),(-212,60),(-236,46),(-256,16),(-262,-4),(-252,-26),(-236,-58),(-200,-80),(-184,-92),(-159,-134),(-157,-148),(-121,-180),(-60,-196),(60,-196),(121,-180),(158,-146),(172,-120),(188,-90),(206,-78),(203,-56),(208,-16),(224,0),(224,20),(208,34),(222,72),(208,92),(184,94),(84,204)]
E7=dict(T1d=(67,220),T1p=(-67,220),E1d=(207,75),E1p=(-191,76),E2d=(217,9),E3d=(194,-72),E3p=(-192,-67));S3=[(-195+51*np.cos(a),-6.5+51*np.sin(a)) for a in np.radians((92.5,175.,249.4))];SM=[(119,-166),(-119,-166),(157,-129)]
MI=[(0,222),(-40,221),(-72,199),(-114,148),(-171,86),(-184,20),(-186,-20),(-175,-76),(-150,-120),(-119,-163),(-60,-182),(3,-190),(60,-184),(109,-165),(148,-130),(172,-92),(191,-16),(187,45),(146,122),(72,199),(40,221)]
RAIL=[(-134,186),(120,186),(152,196),(170,222),(173,300),(171,450),(143,549),(136,558.8),(-136,558.8),(-150,520),(-172,440),(-176,300),(-172,240),(-160,205)]
ZR=-112.
HOLES=[(116,195),(52,195),(-57,195),(-130,199),(159,256),(161,346),(161,446),(134,533),(-127,535),(-161,446),(-166,351),(-167,258),(55,549),(-40,549)]
def outline(P,n=360,sm=5):
 "Radius per direction of a closed outline, softly rounded."
 P=np.array(P,float);t=2*np.pi*np.arange(n)/n;D=np.stack([np.cos(t),np.sin(t)],1);o=np.zeros(n)
 for a,b in zip(P,np.roll(P,-1,0)):
  e=b-a;q=D[:,0]*e[1]-D[:,1]*e[0];q=np.where(abs(q)<1e-9,1e-9,q);r=(a[0]*e[1]-a[1]*e[0])/q;u=(a[0]*D[:,1]-a[1]*D[:,0])/q;o=np.where((r>0)&(u>=-1e-6)&(u<=1+1e-6),np.maximum(o,r),o)
 k=np.hanning(2*sm+3)[1:-1];k/=k.sum();return np.convolve(np.r_[o[-sm:],o,o[:sm]],k,'valid')
def case(h=2.):
 C=Cast((-280,-4,-216),(262,606,244),h);t=2*np.pi*np.arange(360)/360;m=outline(MI)+9;J=Fr3((0,0,0),(1,0,0),(0,0,1)) # w = -y
 up=np.clip(np.sin(t),0,1);dn=np.clip(-np.sin(t),0,1)
 # skin of the bell: at the top it falls from 226 to 94, underneath it stays level as far as the inspection hole and then climbs to the pan rail
 Y=np.array([0,22,47,72,96,120,141,168,194,222,250.]);ut=np.array([1,.97,.92,.86,.78,.70,.62,.47,.32,.16,0.]);us=np.array([1,.985,.955,.92,.86,.78,.68,.52,.35,.17,0.]);ub=np.array([1,1.,1.01,.98,.90,.78,.66,.48,.3,.14,0.]);rows=[]
 for j,y in enumerate(Y):
  k=ut[j]*up**.7+ub[j]*dn**.7;s=1-np.maximum(up**.7,dn**.7);u=ut[j]*(np.sin(t)>=0)+ub[j]*(np.sin(t)<0);u=u*(1-s)+us[j]*s;e=97+18*dn**2;rows.append(e+(m-e)*u)
 C.add(polar((0,0,0),'y',Y,rows,1.),0)
 # starter's nose sits in a round pocket that swells out of the passenger side
 C.add(cap((-203,-10,-8),(-203,62,-8),54,50),10);C.add(cap((-200,60,-8),(-150,150,-12),50,34),16)
 # barrel, square lower half with the pan rail, all ribs of the case
 C.add(cyl((0,232,0),(0,558.8,0),97,1,90),10)
 FL=[(104,-60),(104,56),(86,76),(-86,76),(-104,56),(-104,-60)];C.add(prism(FL,Fr3((0,0,0),(1,0,0),(0,0,1)),-428,-244,2,10),6);C.add(prism([(p[0]*.93,p[1]*.9) for p in FL],Fr3((0,0,0),(1,0,0),(0,0,1)),-552,-420,2,10),8) # flat flanks below the round top
 C.add(prism([(-128,-114),(128,-114),(122,-62),(104,-46),(-104,-40),(-122,-62)],Fr3((0,0,0),(1,0,0),(0,0,1)),-556,-206,2,8),16) # valve body room: straight sill on the driver's side
 C.add(prism([(p[0]*.985,p[1]) for p in RAIL],Fr3((0,0,0),(1,0,0),(0,1,0)),ZR,ZR+13,1.6,10),5)
 q=[(148,212),(156,250),(156,440),(132,540),(100,556),(100,212)];C.add(prism(q,Fr3((0,0,0),(1,0,0),(0,1,0)),ZR,-58,3,8),9);C.add(prism([(142,280),(144,330),(140,350),(108,350),(108,270)],Fr3((0,0,0),(1,0,0),(0,1,0)),-70,-44,4,8),9);C.add(prism([(134,470),(126,520),(118,545),(96,545),(96,466)],Fr3((0,0,0),(1,0,0),(0,1,0)),-70,-34,4,8),9)
 # driver's side: finned tower of the accumulator, round top with a knob
 C.add(cyl((146,217,ZR),(146,217,-42),25,2),8);C.add(cyl((146,217,-46),(142,217,-20),23,9,19),5);C.add(cap((138,217,-22),(134,217,-10),7,5),6)
 for j in range(10):C.add(cyl((146,217,-107+j*7),(146,217,-104.4+j*7),27.4,.8),1.2)
 for a in(-.9,-.45,0,.45,.9):C.add(box((146+26*np.cos(a),217+26*np.sin(a),-76),(1.8,1.5,33),.6,(np.cos(a),np.sin(a),0),(-np.sin(a),np.cos(a),0)),1.2)
 C.add(cyl((140,194,-78),(170,192,-80),12,1.4,10),5);C.cut(cyl((166,192,-80),(172,192,-80),5.4,.4),.8)
 # its square ribs, the two round eyes, the sensor seats
 bar=lambda x,z,a,b,w=4.2,r=8:C.add(box((x,(a+b)/2,z),(r,abs(b-a)/2,w),1.6),4);post=lambda x,y,a,b,w=4.2,r=8:C.add(box((x,y,(a+b)/2),(r,w,abs(b-a)/2),1.6),4)
 bar(103,21,246,322,4.4,5);post(103,319,-50,62,5,5);post(103,352,-46,20,3.6,8);bar(103,15,352,412,3.6,8);post(103,411,-52,60,3.6,8);bar(101,-2,246,320,3,6);post(101,247,-40,62,6,6)
 C.add(cyl((78,369,30),(117,369,30),16,1.6,14.6),7);C.cut(cyl((104,369,30),(119,369,30),8.6,.5),.8);C.add(cyl((78,336,1),(128,336,1),16.4,1.6,15),6);C.cut(cyl((110,336,1),(130,336,1),9.4,.5),.8);C.add(cap((112,336,-8),(118,336,-30),9,9),4);C.cut(cyl((112,336,-31),(132,336,-31),3.4,.3),.5)
 C.add(cyl((78,480,-5),(113,480,-5),22,1.6,20.4),6);C.cut(cyl((104,480,-5),(116,480,-5),10,.5),.8);C.add(cap((100,480,-14),(106,480,-34),9,9),4);C.cut(cyl((100,480,-35),(120,480,-35),3.4,.3),.5)
 # bosses along the driver's rail: shift shaft and five pressure taps, some of them the pan bolts' own columns
 C.add(cyl((120,314,-106),(169,314,-106),18.6,1.6,16.6),6);C.cut(cyl((158,314,-106),(172,314,-106),11,.6),.8);C.add(box((158,314,-108),(9,20,7),2),4)
 for y,z,x,r in((273,-102,176,10),(349,-94,174,10),(418,-98,180,11),(482,-82,176,11.4)):C.add(cyl((118,y,z+10),(x,y,z),r+2.4,1.4,r),6);C.cut(cyl((x-9,y,z),(x+3,y,z),4.6,.4),.7)
 # passenger's side: three round servo housings that swell out over the rail
 for y,x,r,z0,z1,rt in((381,-134,41,-50,-26,30),(267,-138,32,-52,-24,20),(462,-110,20,-34,-12,14)):C.add(cyl((x,y,ZR),(x,y,z0),r+2,2,r),7);C.add(cyl((x,y,z0-14),(x+5,y,z1),rt+4,min(12,rt*.6),rt*.55),8)
 C.add(cap((-110,381,-10),(-126,381,-34),12,14),8)
 w=lambda a,b,r,k=5:C.add(cap(a,b,r),k)
 for y0,y1 in((396,422),(350,345)): # the two upright webs of the bracket and the shelf between them
  C.add(prism([(-60,90),(-100,86),(-119,40),(-121,0),(-134,-60),(-139,-84),(-90,-84)],Fr3((0,(y0+y1)/2,0),(1,0,0),(0,(y1-y0)/170,1)),-3.4,3.4,1.2,4),3)
 C.add(box((-104,376,20),(20,28,3.6),1.4),3);C.add(box((-104,372,74),(16,24,3.4),1.4),3)
 C.add(cyl((-80,365,34),(-124,365,34),13.4,1.4,12.4),6);C.cut(cyl((-112,365,34),(-127,365,34),7.4,.5),.8)
 C.add(prism([(-28,-15),(28,-15),(33,4),(20,21),(10,16),(0,9),(-10,16),(-20,21),(-33,4)],Fr3((-72,389,82),(0,1,0),(-.74,0,.67)),-1,7,.8,6),3) # two-lobed plate
 for y in(371.6,406):o=np.array((-75.6,y,86.3));C.add(cyl(o,o+np.array((-.67,0,.74))*3.4,7.6,.5),.8)
 C.add(cyl((-80,268,56),(-109,268,71),13,1.2,12),6);C.add(cyl((-100,268,66),(-113,268,73),8,.8),1);w((-103,272,50),(-108,276,26),5)
 bar(-97,60,246,336,3.4);bar(-100,-10,430,540,9,6);bar(-103,-32,426,540,5,8);post(-97,344,-30,60,3.4);C.add(box((-105,330,68),(8,22,5),2),4)
 C.add(prism([(338,-38),(251,-43),(249,25),(339,25)],Fr3((-101,0,0),(0,1,0),(0,0,1)),-12,10,1,4),4) # flat field for the label
 # passenger's rail: filler tube's mouth, wiring socket, pressure taps, cooler ports
 C.add(cyl((-150,192,ZR),(-148,192,-72),17,1.6),7);C.cut(cyl((-150,192,-104),(-147,192,-68),11.6,.6),1)
 C.add(cyl((-150,447,ZR),(-146,447,-62),17.4,1.6),7);C.cut(cyl((-150,447,-100),(-145,447,-58),12.4,.6),1)
 for y,z,x in((332,-97,-169),(307,-98,-168),(263,-100,-166),(521,-88,-140)):C.add(cyl((-112,y,z+16),(x,y,z),12.6,1.4,10.4),6);C.cut(cyl((x+8,y,z),(x-3,y,z),6.6,.4),.8)
 for y,z,x in((216,-8,-150),(213,-57,-147)):C.add(cyl((-84,y+12,z),(x,y,z),16,1.6,13.6),7);C.cut(cyl((x+10,y,z),(x-4,y,z),7.4,.5),.8)
 # columns of the pan bolts and the cast tongues for lifting it
 for x,y in HOLES:C.add(cyl((x,y,ZR),(x*.985,y,ZR+24),9.4,1.2,8),5)
 for x,y,a in((157,276,0),(174,470,0),(-178,452,np.pi),(-170,226,np.pi)):
  for s in(-1,1):C.add(cap((x-14*np.cos(a),y+s*5,ZR+6),(x+4*np.cos(a),y+s*11,ZR+6),7,4),6)
 for s,y in((1,155),(-1,150)):C.add(box((s*158,y,-124),(14,13,9),2),5);C.cut(cyl((s*161,y,-140),(s*161,y,-104),5,.4),.7)
 # straight skirts from the bell's rim back to the rail, with their inner ribs
 for s in(1,-1):C.add(prism([(4,-152),(150,-146),(196,-126),(206,-96),(150,-98),(110,-116),(4,-126)],Fr3((s*140,0,0),(0,1,0),(0,0,1)),-15,15,2,6),16);C.add(prism([(14,-166),(120,-150),(170,-122),(170,-104),(14,-150)],Fr3((s*106,0,0),(0,1,0),(0,0,1)),-3,3,1,3),5)
 C.add(cap((172,40,-94),(186,100,-92),8,9),6)
 for y,z in((38.7,-100.2),(108.1,-92.2)):C.add(cyl((158,y,z+4),(195,y,z),11.6,1.4,10),6);C.cut(cyl((184,y,z),(198,y,z),4.6,.3),.6)
 # rear joint face: flange with square upper corners, eye bosses
 F=Fr3((0,558.8,0),(-1,0,0),(0,0,1)) # w = +y, x turned
 C.add(prism([(-90,92),(-40,88),(0,95),(40,88),(90,92),(93,20),(110,-14),(112,-50),(136,ZR),(-136,ZR),(-116,-50),(-94,-16),(-92,20)],F,-17,0,1.2,6),6)
 for x,z in((72,72),(-71,72),(97,-30),(-91,-32)):C.add(cyl((x,526,z),(x,558.8,z),12,1.4),6)
 for z in(34,8,-18):
  for s in(1,-1):C.add(box((s*88,536,z),(9,20,2.8),1),3)
 for s,z in((1,49),(-1,55)): # flat eyes standing off the barrel near the rear
  C.add(prism([(-21,-6),(21,-6),(17,24),(-14,27),(-22,10)],Fr3((s*84,502,z),(0,s,0),(s*.98,0,-.16)),-5.4,5.4,1.2,4),5);C.add(cap((s*80,500,z-10),(s*96,500,z-10),6),6);C.cut(cyl((s*97,500,z-22),(s*98,500,z+16),6.4,.4),.6)
 # top of the bell: four ribs that run together towards the barrel, two on the shoulders, raised cast ends
 top=lambda y:np.interp(y,(0,47,96,141,194,250,300),(226,215,196,175,136,95,95))
 for xs in(((34,-57),(140,-60),(250,-62)),((16,-1),(140,-2),(262,0)),((34,60),(140,58),(250,56))):
  P=[(np.interp(y,[a for a,_ in xs],[b for _,b in xs]),y,top(y)+(1.5 if y<235 else -(y-235)*.12)) for y in np.linspace(xs[0][0],xs[-1][0]+16,14)];C.add(pipe(P,np.r_[np.full(11,4.2),4,3,2]),6)
 for s in(1,-1):
  P=[(89,40,190),(89,74,184),(87,108,172),(86,135,162),(86,152,151),(87,186,124),(88,221,97),(92,255,70),(97,288,50),(97,300,40)];C.add(pipe([(s*a,b,c) for a,b,c in P],[5,5,5,5,5,5,4.6,4,3,2]),8)
  R0=[(200,24,80),(196,50,78),(188,66,70),(172,100,69),(160,127,70),(138,176,72),(112,227,66),(100,246,62)];C.add(pipe([(s*a,b,c) for a,b,c in R0],[4,4,4,4,4,4,4,3]),9)
  R1=[(203,24,30),(190,66,31),(176,100,32),(163,127,34),(141,178,42),(118,222,52),(100,262,58)];C.add(pipe([(s*a,b,c) for a,b,c in R1],[4.6,4.4,4.2,4,4,3.6,2.4]),7)
  C.add(prism([(0,60),(120,60),(120,-46),(0,-58)],Fr3((s*88,243,0),(s,0,0),(0,0,1)),-7,7,2,3),6) if 0 else None
 C.add(cyl((0,236,0),(0,254,0),103,3),8) # low step where the bell ends and the barrel begins
 C.add(box((2,330,92),(20,24,6),2),5);C.add(cyl((2,336,90),(2,336,102),9,1),2);C.add(cyl((2,336,96),(2,336,106),5.6,.8),1) # square pad with the plug
 for y in(388,412):C.add(cap((-44,y,82),(34,y,90),7),6) # two humps over the top
 C.add(cyl((0,440,0),(0,446,0),96,2),5)
 # joint face to the engine, seven bolt bosses, the starter's three ears
 C.add(prism(OUT,J,-15,0,1.2),7)
 for k,(x,z) in E7.items():
  d=34 if k[0]=='T' else 28
  C.add(cyl((x,0,z),(x,d,z),16.5,1.4),7);C.add(cap((x,d-9,z),(x*.86,d+(30 if k[0]=='T' else 16),z*.88),11,7),8)
 for s in(1,-1):C.add(box((s*70,19,200),(15,17,28),4),8);C.add(cap((s*78,30,196),(s*86,52,184),9,5),9)
 for x,z in S3:C.add(cyl((x,0,z),(x,19,z),12.5,1.4),6)
 # tabs with an upright hole beside the two dowel bolts
 for s,x,z,w_ in((1,224,86,17),(-1,-229,56,16)):C.add(box((s*(abs(x)-6),20,z),(24,12.5,9.5),2),5);C.cut(cyl((x,14,z-16),(x,14,z+16),6.4,.4),.7)
 # hollow: mouth, starter's pocket, bore of the pump
 inn=[np.maximum(r-9,60) for r in rows];C.cut(polar((0,-3,0),'y',np.r_[Y[:8]*1.,178],np.array(inn[:8]+[inn[7]]),.5),4)
 C.cut(cap((-203,-20,-8),(-203,58,-8),46,43),4);C.cut(cap((-201,56,-8),(-170,104,-10),43,34),6)
 C.add(cyl((0,150,0),(0,186,0),127,2),7);C.cut(cyl((0,120,0),(0,176,0),117.6,.6),1)
 for a in np.radians((90,40,140,10,170,-22,202)):e=A(np.cos(a),0,np.sin(a));C.add(box(e*128+A(0,156,0),(10,9,2.4),.8,e,(0,1,0)),3) # ribs that brace the bore
 # pump cover inside: seven bolts, hub, webs
 C.add(cyl((0,160,0),(0,180,0),116,1.6),1);C.cut(cyl((0,154,0),(0,166,0),101,1),2);C.add(cyl((0,146,0),(0,176,0),44,2,52),9)
 for j in range(7):
  a=np.pi/2+j*2*np.pi/7;e=A(np.cos(a),0,np.sin(a));C.add(cyl(e*107+A(0,157,0),e*107+A(0,176,0),10.5,1),4);C.add(box(e*74+A(0,166,0),(32,8,3.2),1,e,(0,1,0)),4);C.add(cyl(e*107+A(0,151,0),e*107+A(0,160,0),6.6,.6),.6)
 C.cut(cyl((0,130,0),(0,164,0),27,1),1.4);C.add(cyl((0,96,0),(0,170,0),20,1.4),2)
 C.cut(cyl((-6,50,-230),(-4,56,-150),22,.8),1.2) # inspection hole
 for s in(1,-1):C.cut(prism([(s*137,-141),(s*158,-128),(s*150,-120),(s*131,-134)],J,-13,4,1,3),1) # long openings beside the lower bolts
 # bolt holes and the flat faces
 for k,(x,z) in E7.items():C.cut(cyl((x,-6,z),(x,60,z),6.6 if k[:2]!='E1' else 8.2,.4),.7)
 for k,(x,z) in E7.items():d=34 if k[0]=='T' else 28;C.cut(cyl((x,d,z),(x,d+30,z),13.4,.8),1) # room for the bolt heads
 C.add(cyl((20,539,80),(20,539,104),6,.8),3);C.add(cyl((20,539,98),(20,539,112),10,3),1) # breather
 for x,z in S3+SM:C.cut(cyl((x,-6,z),(x,26,z),4.4,.3),.6)
 C.cut(box((0,-20,0),(320,20,320),.3),.3);C.cut(box((0,400,ZR-30),(260,260,30),.3),.3) if 0 else None
 C.cut(prism([(-300,184),(300,184),(300,640),(-300,640)],Fr3((0,0,0),(1,0,0),(0,1,0)),-260,ZR,.3),.3)
 C.cut(box((0,578.8,0),(300,20,300),.3),.3)
 for x,y in HOLES:C.cut(cyl((x,y,ZR-4),(x,y,ZR+18),3.6,.3),.5)
 for x,z in((72,72),(-71,72),(97,-30),(-91,-32),(70,-94),(-17,-94)):C.cut(cyl((x,540,z),(x,562,z),4.6,.3),.6)
 return C
if __name__=='__main__':
 if '--save' in sys.argv:shot=lambda *a,**k:None
 import time;h=float(sys.argv[1]) if len(sys.argv)>1 else 2.5;t0=time.time();C=case(h);V,F=C.mesh();print('body',len(F),round(time.time()-t0,1),'s');np.savez('@SHEETS@/gc_raw.npz',V=V.astype(np.float32),F=F.astype(np.int32))
 if '--save' in sys.argv:save('gearcase',C,(9900,5400,2010,740),(.35,1.1,3.2,6.5),small=200.)
 print(round(time.time()-t0,1),'s')
