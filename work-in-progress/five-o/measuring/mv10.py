import sys,re,json;sys.path.insert(0,"@TEMP@")
from edx import ed
def line(f,start,new):
 s=open(f,encoding='utf8',newline='').read();L=s.split('\n');i=[k for k,l in enumerate(L) if l.startswith(start)];assert len(i)==1,(start,len(i));cr='\r' if L[i[0]].endswith('\r') else ''
 if new is None:del L[i[0]]
 else:L[i[0]]=new+cr
 open(f,'w',encoding='utf8',newline='').write('\n'.join(L))
g='gearlists.py';bare="{k:'bare part in the photo' for k in('case','tail','tailbolt*','gpan*','cooler*','gplug','gloom','gdip','dip*','speed*','out*','lever*','range*','cable*','shiftcable','converter','bell*','tap*','slip','fork*')}"
line(g,"T('bell housing'",None);line(g,"T('cast eyes on the case'",None)
line(g,"T('gearbox case'","T('gearbox case','page 7',['case','bellbolt*'],'one casting with the bell: seven bolts through the eyes round its mouth into the engine, three smaller holes for the starter, flat rail below for the pan, square flange behind for the rear housing','case_left',L,feats=[('two bolt towers on top of the bell, tied together by a thick rim','case'),('ribs running from the towers and the side eyes back over the shoulder','case'),('ribbed tower at the front of the pan rail','case'),('round housings swelling over the pan rail on the other side','case'),('row of threaded bosses along the rail','case'),('square rear flange with ribs behind it','case'),('flat ears with an upright hole at the bell and near the rear','case')],without="+bare.replace("'case',","")+"),")
s=open(g,encoding='utf8',newline='').read()
for a,b in ((",'inspectboss',wide=.75,high=.75,tol=.15)],level=[lv('inspectboss','bell',5,'raised ring round the opening',4),lv('inspectplug','inspectboss',0,'plug ends level with its ring',2)],feats=[('raised round ring','inspectboss'),",",mm=[50,None],tol=.15)],level=[lv('inspectplug','case',3,'plug stands a little out of the opening in the casting',5)],feats=["),
 ("'cast stubs above the pan rail, each closed by a plug','full_taps',P_,[sz('tap0',mm=[17,17],tol=.35)],level=[lv('tap*','case',14,'stubs stand well out of the case',9),lv('tap*','servo*',4,'third stub stands out in front of the round housing',12)],feats=[('round cast stub','tap*'),('recessed plug in its end','tap*'),('three in one row over the pan rail','tap*')]","'black hexagon plugs screwed into the cast stubs above the pan rail, four on the passenger side','gearbox_right',P_,[sz('tap0',mm=[17,17],tol=.35)],level=[lv('tap0h','tap0',5,'hexagon stands on its collar',3)],feats=[('black hexagon','tap?h'),('round collar under it','tap?'),('three in one row over the pan rail, one near the back','tap*')]"),
 (",'gpanbolt*','panrail']",",'gpanbolt*']"),
 ("T('rear housing','page 7',['tail','tailbolt*','tailrib','tailseal'],'six bolts to the back of the case, seal for the drive shaft in its end','gear_tail',L,sz('tail',mm=[285.8,None],tol=.04))","T('rear housing','page 7',['tail','tailbolt*','tailseal'],'six bolts to the back of the case, seal for the drive shaft in its end','tail_side',L,sz('tail',mm=[285.8,None],tol=.04),feats=[('square flange with an eye round every bolt','tail'),('cone that narrows to a neck','tail'),('thick collar round the seal','tail'),('hanging plate with three holes and two long hollows','tail'),('round seat of the speed sensor with a swelling behind it','tail'),('foot for the mount carried by two webs','tail')],without="+bare+")"),
 ("['tailfoot','tailmount',","['tailmount',"),
 (",lv('speedboss','speedsensor',4,'seat in the housing, wider than the barrel',6),lv('speedear','speedclamp',0,'clamp lies on a cast ear',9)]","]"),
 ("lv('outsensor','outseat',12,'black body stands out of its cast seat',7),","lv('outsensor','case',12,'black body stands out of its cast seat',9),"),
 (",lv('outseat','case',4,'low round seat',4),lv('outplug','casering*',9,'plug passes over the cast rib',5)]","]"),
 ("['range*','sensorstub']","['range*']"),
 (",lv('rangesensor','panrail',8,'sensor hangs in front of the pan rail',8)]","]"),
 ("['cableplate','cablefoot*','cablebolt*','cablelip']","['cableplate','cablebolt*','cablelip']"),
 ("['plugsocket','gplug','gloom'],'upright cast stub on the pan rail, black plug pushed on it, loom up along the bell','full_bulkhead'","['gplug','gloom'],'black plug pushed into its upright cast seat on the pan rail, loom up along the bell','full_bulkhead'"),
 ("level=[lv('gplug','plugsocket',5,'plug sits on the leaning stub, further out at its top',5),lv('gloom'","level=[lv('gloom'"),
 (",lv('plugsocket','case',20,'stub stands free of the side of the case',14),lv('plugsocket','panrail',2,'stub grows out of the edge of the pan rail',4)],feats=[('round upright stub cast on the case','plugsocket'),","],feats=["),
 ("'case*':'no gearbox in the photo','tail*':'no gearbox in the photo','bell*':'no gearbox in the photo',","'case*':'no gearbox in the photo','tail*':'no gearbox in the photo','bell*':'no gearbox in the photo',")):
 assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
open(g,'w',encoding='utf8',newline='').write(s)
e='enginelists.py'
line(e,"T('cylinder heads'","T('cylinder heads','page 7',['head[0-9]'],'bolted to the block under the cam covers, exhaust branches outside, inlet ports inside','head_right',[-.97,0,-.25],feats=[('row of round-cornered exhaust ports in a raised face','head[0-9]'),('pressed plugs between the ports','head[0-9]'),('cast pads and upright ribs','head[0-9]'),('eyes along the edge for the cam cover','head[0-9]')]),")
s=open(e,encoding='utf8',newline='').read()
for a,b in (("['timing','sealseat','tlug*','tbolt*','tweb*','seal']","['timing','tbolt*','tstud*','seal']"),
 ("feats=[('round cylinder walls show","size=[sz('plug0',mm=[38.3,None],tol=.06),sz('plug1',mm=[38.3,None],tol=.06),sz('sidebolt0','plug0',wide=.42,tol=.25)],level=[lv('sidebolt*','block',6,'bolt heads stand on their turned seats low on the side',7),lv('plug*','block',-14,'thin cups pressed in behind the raised ring, behind the highest castings of the side',14)],feats=[('round cylinder walls show"),
 ("'longblock_rear',R,feats=[('plate with waisted","'longblock_rear',R,[sz('sealplate',mm=[221,226],tol=.06),sz('rearseal',mm=[108,108],tol=.06)],level=[lv('sealbolt*','sealplate',4,'small heads on the ears of the plate',4),lv('rearseal','sealplate',0,'seal pressed in level with the plate',3),lv('crankend','rearseal',6,'end of the crankshaft comes out of the seal',8)],feats=[('plate with waisted"),
 ("R,[sz('steerrim',mm=[66,66],tol=.08)],feats=[('sunk round cover in a rim','steercover'),('key boss','steerkey'),('split barrels for the bolts','steerbarrel*'),('valve housing across','steervalve')","R,feats=[('sunk round cover in a rim','steerpump'),('key boss','steerkey'),('split barrels for the bolts','steerpump'),('valve housing across','steerpump')"),
 ("lv('steercover','steerrim',-4.6,'cover sunk in the rim',2),lv('steerkey','steercover',3,'key boss on the cover',2),lv('steerrim','steerpump',6,'rim stands on the body',4),",""),
 ("['runner*','runweb*','runrib*','plenum','port*','runlug*','runbolt*','injcup*','mouth*']","['intakebody','runbolt*','mouth*']"),
 ("'intake_runners',UP,sz('runner00',mm=[None,47],tol=.12))","'intake_runners',UP,feats=[('eight round pipes that cross over the middle','intakebody'),('round seat of every injector','intakebody'),('ears for the long bolts','intakebody')])"),
 ("['cross*','thermohouse','thermofoot','thermoear*','thermoweb*']","['cross*']"),
 (",sz('crosspost*','crossover',wide=.44,tol=.15)],feats=[('two posts for the bracket','crosspost*'),('foot with two ears','crosslug*'),('round thermostat seat','thermohouse'),('ears round the seat','thermoear*')],level=[lv('crosspost*','crossover',-3,'posts on the middle of the pipe',8),lv('thermohouse','crossover',16,'seat wider than the pipe',14),lv('crosslug*','crossend',12,'ears in front of the foot',14)]","],feats=[('two posts for the bracket','crossover'),('foot with two ears','crossover'),('round thermostat seat with ears','crossover')]"),
 ("lv('tempsensor_hex','tempboss',5,'body screwed into the boss',5),",""),("feats=[('round boss','tempboss'),('six-sided","feats=[('six-sided")):
 assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
open(e,'w',encoding='utf8',newline='').write(s)
U=json.load(open('partphotos.json',encoding='utf8'));G=U['AutoGearbox'];G['gearbox case']=dict(photos=['case_left','case_right','case_front3','case_left_up'],pieces=['case'],leave={'case_left':[[.93,.35,1,1],[.28,.33,.43,.5]],'case_right':[[0,.3,.06,1],[.68,.5,1,1]],'case_left_up':[[.93,.35,1,1]]},why='the bearing stub of the rear wall, off the shop picture’s frame, and the badge and buttons laid over the picture by the shop')
G['rear housing']=dict(photos=['tail_side','tail_top'],pieces=['tail','tailseal'],**{'from':{'tail_side':[[-1,0,0],[0,0,1]]}},leave={'tail_side':[[.9,.9,1,1]],'tail_top':[[.9,.9,1,1]]},why='the search button the page lays over the corner of the picture')
for k in('speed sensor',):G[k]['pieces']=[p for p in G[k]['pieces'] if p not in('!speedboss','!speedwire*','!speedconnector*','!speedear')]
G['gear position sensor']['pieces']=['range*','!rangebolt*'];U['V8Drive']['power steering pump']['pieces']=['steer*','!steerpulley*','!steerneck']
U['V8Intake']['thermostat housing and neck']['pieces']=['neck*'];U['V8Intake']['throttle position sensor']['pieces']=['sensor','sensorbody','sensorhub','sensorplug']
json.dump(U,open('partphotos.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
f='partfin/AutoGearbox.json';J=json.load(open(f,encoding='utf8'));J.pop('bell housing');J.pop('cast eyes on the case');J['gearbox case'][0].update(photo='case_left',px=[1,1,2,2]);J['rear housing'][0].update(photo='tail_side',px=[1,1,2,2]);J['pressure taps'][0].update(photo='gearbox_right',px=[1,1,2,2]);J['pressure taps'][0].pop('light',0);json.dump(J,open(f,'w',encoding='utf8'),indent=1,ensure_ascii=False)
