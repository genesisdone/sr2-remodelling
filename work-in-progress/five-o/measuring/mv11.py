import sys,re,json;sys.path.insert(0,"@TEMP@")
def sub(f,L):
 s=open(f,encoding='utf8',newline='').read()
 for a,b in L:assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
 open(f,'w',encoding='utf8',newline='').write(s)
g=open('gearbox.py',encoding='utf8',newline='').read()
a="JOINT=539.75;TAIL=285.75 # 21.25 + 11.25 = 32.5 in, the published length of the whole gearbox";assert a in g
g=g.replace(a,"JOINT=558.8;TAIL=266.7 # 22 + 10.5 = 32.5 in, the published length of the whole gearbox; rear housing F3LP-7A040-AA, 10.5 in long, casting mark legible in tail_top")
g=g.replace("KY=JOINT/558.8 # the casting was read for 22 in, see cast/gearcase.py","KY=JOINT/558.8 # places along the case, read for 22 in, see cast/gearcase.py")
g=g.replace("move=(0,JOINT,0))","place=tailfit)").replace("M_=JOINT+70;zt=-77.5;","M_=JOINT+65.3;zt=-72.4;")
g=g.replace("o=A(61,JOINT+125,13)","o=A(56.5,JOINT+116.7,12.1)").replace("y_=unit(A(0,25,-5))","y_=unit(A(0,23.3,-4.7))")
g=g.replace("def tail():","def tailfit(P):\n \"The rear housing was drawn 285.75 long; the real one is 266.7, everything behind its flange is that much smaller.\"\n k=np.clip((P[:,1:2]-15.5)/12,0,1);k=1-(1-TAIL/285.75)*k*k*(3-2*k);y=P[:,1]*np.where(P[:,1]>15.5,TAIL/285.75+(1-TAIL/285.75)*15.5/np.maximum(P[:,1],15.5)*(1-np.clip((P[:,1]-15.5)/30,0,1)),1.);return np.stack([P[:,0]*k[:,0],y+JOINT,P[:,2]*k[:,0]],1)\ndef tail():")
# the seal sits in a collar that is 34.2 outside now
i=g.index(" disc('tailseal'");j=g.index("\n",i);print(g[i:j]);nl='\r' if g[j-1]=='\r' else ''
g=g[:i]+" disc('tailseal','sealblack',(0,JOINT+TAIL-6,0),[(0,-5),(29,-5),(29,1.4),(31.4,1.4),(31.4,3),(29,3.6),(28.4,8.6),(27.6,9.2),(26.6,8.8),(21.6,1.4),(20.6,-2),(0,-2)],(0,1,0),36,upto=2,tol=1.2)"+nl+g[j:]
open('gearbox.py','w',encoding='utf8',newline='').write(g)
sub('cast/gearcase.py',[("solved for a case of 22 in)","for a case of 22 in: whole gearbox 32.5 in less the 10.5 in rear housing F3LP-7A040-AA)"),("\nThe model then presses it in length by 21.25/22 (gearbox.py, KY): whole gearbox 32.5 in (published) less the 11.25 in rear housing of the police car; left free, the photos ask for 20.9 in.","\nLeft free, the photos ask for 20.9 in: they say little about the length, all known holes lie in the joint face; so the published length holds. The mount is published at 23.5 in, on tail_side its foot comes out at 24.6.")])
sub('cast/geartail.py',[("its length 11.25 in (police car) sets the scale","drawn 285.75 long and brought to its real 10.5 in by gearbox.py tailfit()"),("(83,23,6.4)","(89,23,6.4)"),("cyl((s*70.6,70,-77),(s*70.6,70,-56)","cyl((s*75.6,70,-77),(s*75.6,70,-56)"),("cyl((s*70.6,70,-80),(s*70.6,70,-52)","cyl((s*75.6,70,-80),(s*75.6,70,-52)")])
sub('partsizes.py',[("mm=285.8,source='https://globaltransmissionparts.com/aode-4r70w-4r75e-ready-to-install-extension-housing-w-gasket-11-25',says='extension housing, 11.25 in',tol=.03","mm=266.7,source='https://www.walmart.com/ip/4R70W-4R75W-Transmission-Extension-Housing-Tail-2000-2008-2WD-10-1-2-Length/5194294364',says='4R70W 4R75W Transmission Extension Housing Tail 2000-2008 2WD 10-1/2 Length',tol=.03"),
("'gearbox case':bare('https://gearstar.com/ford-4r70w-2wd-ford-modular-bellhousing-level-4','whole length 32.5 in and mount at 23.5 in, both used, no size of the case'","'gearbox case':bare('https://gearstar.com/ford-4r70w-2wd-ford-modular-bellhousing-level-4','whole length 32.5 in, used: less the 10.5 in rear housing the case is 22 in long'")])
sub('gearlists.py',[("sz('tail',mm=[285.8,None],tol=.04),","[sz('tail',mm=[266.7,None],tol=.04)],level=[lv('tailbolt*','tail',5,'bolt heads stand on the round eyes of the flange',9),lv('tailseal','tail',-1,'seal sits inside the collar, its lip at the end',6)],"),
("square flange behind for the rear housing','case_left',L,","square flange behind for the rear housing','case_left',L,[sz('case',mm=[558.8,None],tol=.03)],level=[lv('bellbolt*','case',-20,'the eyes of the bolts lie behind the ribs and tabs of the bell seen from the side',30)],"),
("[('black rubber plug','inspectplug'),","[('flat rim that lies on the casting','inspectplug'),('black rubber plug','inspectplug'),"),("feats=[('black round plug on top of it','gplug')","feats=[('round neck in the cast seat','gplug'),('black round plug on top of it','gplug')")])
e=open('enginelists.py',encoding='utf8',newline='').read()
for a,b in (("ports inside','head_right',[-.97,0,-.25],feats=","ports inside','longblock_left',L,[sz('head0',mm=[504,None],tol=.03)],feats="),("feats=[('eight round pipes","size=[sz('mouthseal','intakebody',wide=.215,tol=.2)],level=[lv('runbolt*','intakebody',-20,'bolts deep beside the pipes, on the ears at the feet',30),lv('mouthseal','intakebody',2,'red seal round the mouth at the top',8)],feats=[('eight round pipes")):
 assert e.count(a)==1,a;e=e.replace(a,b)
i=e.index("T('power steering pump'");j=e.index("\n",i);l=e[i:j];l=l.replace("'power_steering_pump0',R,feats=","'shop_5w1z3a674aa_1',F,[sz('steerpump',mm=[138,123],tol=.08)],feats=");print(l[:330]);e=e[:i]+l+e[j:]
open('enginelists.py','w',encoding='utf8',newline='').write(e)
J=json.load(open('partfin/V8Engine.json',encoding='utf8'));print(J['cylinder heads']);print(json.load(open('partfin/V8Drive.json',encoding='utf8'))['power steering pump'])
