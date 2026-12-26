"""python cast/compbody.py [step] --save : body of the air conditioning compressor (1L2Z-19703-DA / 5W1Z-19V703-AA) in one casting, off shop_5w1z19v703aa_1 and a_c_compressor2; 106 mm across (RockAuto 9794796).
Local axes: z from the clutch backwards along the shaft, x outboard, y up; the shaft at 0,0."""
import sys;sys.path.insert(0,'.')
from castlib import *
def body(h=1.3):
 C=Cast((-60,-72,0),(62,72,176),h);z=A(0,0,1)
 C.add(cyl(z*4,z*40,43.5,3,46.5),0);C.add(cyl(z*2,z*10,31,1.5),2)                              # front neck behind the clutch coil
 C.add(cyl(z*46,z*150,50.5,2.5,52),4)                                                        # barrel
 C.add(cyl(z*146,z*157,53.6,2.5),2.5)                                                        # rim of the rear cover
 C.add(cyl(z*150,z*167,48,9,43),5);C.add(cyl(z*160,z*171,24,4),7)                            # domed end with a raised middle
 g=Fr3((0,0,0),(1,0,0),(0,1,0));q=[(-52,-34),(-34,-52),(34,-52),(52,-34),(52,34),(34,52),(-34,52),(-52,34)];C.add(prism(q,g,34,50,1.8,12),2.5) # squared joint flange
 C.cut(prism([(-70,-70),(70,-70),(70,70),(-70,70)],g,41.6,42.6,.2,1),0) if 0 else None
 for a in(0,38,142,180,218,322):
  a=np.deg2rad(a);p=A(51*np.cos(a),51*np.sin(a),0);C.add(cyl(p+z*22,p+z*62,7,1.6),4)          # bosses of the six joint screws
 for a in(70,110,250,290):
  a=np.deg2rad(a);w=A(np.cos(a),np.sin(a),0);C.add(cap(w*38+z*12,w*46+z*38,3.4),4)            # ribs on the neck
 C.cut(box((0,45,20),(12,6,7),2.5),2)
 for Z in(38,106):
  for s in(1,-1):
   for X0,X1 in((26,46),(-52,-34)):C.add(cyl((X0,s*52,Z),(X1,s*52,Z),11.5,1.6),6)            # ears of the four long bolts, bright bosses at their ends
   C.add(cyl((-40,s*52,Z),(40,s*52,Z),8.6,1),7);C.add(box((0,s*44,Z),(34,12,7.5),2.5),9)
   for X in(46,-52):t=np.sign(X);C.cut(cyl((X-t*12,s*52,Z),(X+t*5,s*52,Z),5.4,.4),.6)
 C.add(box((-1,41,116),(23,24,20),5),8);C.add(box((-1,60,106),(23,6,15),2.5),4)                # block of the two hose connections
 C.cut(cyl((-1,69,106),(-1,56,106),4,.4),.6)
 for a in(150,208):a=np.deg2rad(a);w=A(np.cos(a),np.sin(a),0);C.add(cap(w*50+z*56,w*51+z*140,5,4),6) # ribs along the barrel
 C.add(box((36,-37,90),(15,14,34),5),10);C.add(cyl((44,-42,72),(58,-49,72),9,1.6),5)          # side chamber with its screwed plug
 return C
if __name__=='__main__':save('compbody',body(float(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1][0]!='-' else 1.3),(1690,700,310,120),(.3,1.,2.6,5.5),small=60.)
