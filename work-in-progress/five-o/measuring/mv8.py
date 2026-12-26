import sys,re;sys.path.insert(0,"@TEMP@")
from edx import ed
s=open('gearbox.py',encoding='utf8',newline='').read();nl='\r\n' if '\r\n' in s else '\n';L=s.replace('\r\n','\n').split('\n')
i=next(k for k,l in enumerate(L) if l.startswith('def _px'))
L[i:i+3]='''def _px(x,y):
 "single/gear_mouth.png was taken from a little above. Laid onto the seven bolt holes in the back of the block (longblock_rear.png, 1.6 pixels a millimetre), which are the same holes, it fits them to 2 mm."
 u,v=(x-575)/500,(y-455)/500;w=1-.0199*u-.1521*v;return ((236.5928*u+3.8171*v+1.2235)/w,(-4.8359*u-285.6859*v+46.0543)/w)
BASE=[_px(*p) for p in((400,95),(445,84),(575,84),(705,84),(752,100),(800,165),(880,255),(960,345),(990,400),(996,470),(985,560),(960,630),(905,705),(845,765),(790,806),(700,832),(570,838),(440,830),(340,806),(265,765),(232,728),(200,685),(180,676),(118,652),(98,622),(70,594),(44,572),(52,528),(92,492),(118,466),(132,440),(140,405),(160,378),(200,330),(240,268),(300,195),(360,140))]
EARS=[_px(418,110),_px(735,110),_px(1008,398),_px(1018,513),_px(948,645),_px(790,793),_px(340,800),_px(160,405),_px(180,655)];STARTER=[(-195+51*cos(a),-6.5+51*sin(a)) for a in np.radians((92.5,175.,249.4))]'''.split('\n')
s='\n'.join(L);a="  if j==4: # eight holes in gear_mouth.png, seven bolts: the smallest hole stays empty\n";assert a in s
s=s.replace(a,"  if j in(5,6): # nine holes in gear_mouth.png, seven bolts: the two at the bottom lie under the block and stay empty\n").replace("disc('bellhole','castalu'","disc(f'bellhole{j-5}','castalu'")
open('gearbox.py','w',encoding='utf8',newline='').write(s.replace('\n',nl))
ed('engineparts.py',[("f=FW_(-192,0,-34);","f=FW_(-195,0,-6.5);"),("t=radians(-135);","t=radians(-160);"),("EA=(radians(100),radians(185),radians(300))","EA=(radians(92.5),radians(175),radians(249.4))"),
("P=[A(-234,-131,-87),A(-216,-134,-91),A(-196,-140,-91),A(-181,-154,-91)]","P=[A(-248,-131,-42),A(-236,-134,-62),A(-216,-142,-76),A(-192,-156,-84)]"),
("A(-178,-174,-88),A(-175,-196,-86)","A(-180,-174,-86),A(-175,-196,-86)")])
ed('enginetop.py',[("(CYL(s,3)-12,130,225),(-76,131,223),(-61,132,220),(-49,133,214),(-42.5,134,205),(-42,134,193)],36)","(CYL(s,3)-22,130,225),(-84,133,225),(-72,136,223),(-62.5,139,219),(-58.5,140,213),(-58,140,204)],36)"),("e=B(s,-58,134,194);g=Fr(e+A(s*12.5,0,-12)","e=B(s,-58,140,216);g=Fr(e+A(0,0,-12)")])
