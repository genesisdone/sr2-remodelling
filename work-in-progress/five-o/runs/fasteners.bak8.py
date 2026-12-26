"""python fasteners.py : writes R1/fasteners.json for the drive parts, from one table.
known: published = the page names the size for this part on this engine, gearbox or car; standard = usual head for a thread of that strength class; photo = read off a photo.
Thread sizes marked "class" follow from the published tightening figure and are not themselves published for this part."""
import json
from pathlib import Path
TQ='https://tighttorque.com/cars/ford/crown-victoria-2';BBK='https://images.carid.com/miscellaneous/bbk-performance/bbk-1802-installation-instructions.pdf';DIY='https://www.diyford.com/disassemble-ford-4-6l-5-4l-engines-step-step/'
TIM='https://www.allfordmustangs.com/threads/how-to-do-timing-on-4-6-2v-99-04-mustang-gt-made-simple.304559/';TR='https://www.tccoa.com/threads/tips-on-dropping-the-4r70w.134191/';F150='https://www.f150online.com/forums/transmissions/429035-4r70w-removal-installation-advice-tips-tricks.html'
DS='https://www.idmsvcs.com/2vmod/driveshaft/pictures/index.html';DIN='https://www.aspenfasteners.com/content/pdf/Metric_DIN_6921_spec.pdf';DC='https://www.ford-trucks.com/forums/614777-diff-cover-bolt-specs.html';GHO='https://www.generationhighoutput.com/2007-lifted-off-road-crown-victoria/2003-2011-crown-victoriagrand-marquis-suspension-torque-specs/'
P='five-o-photos/parts/'
def q(id,pieces,type,head,af,count,where,photo,known='standard',source=(TQ,DIN),finish='zinc, dull and stained',drive=None,h=7,**k):
 return dict(id=id,pieces=pieces.split(),type=type,head=head,drive=drive or f'hex {af:g} mm',finish=finish,size_mm=[af,af,h],count=count,where=where,photos=[P+p+'.jpg' for p in photo.split()],known=known,source=list(source) if not isinstance(source,str) else [source],**k)
w=lambda af:dict(washer_mm=round(af*1.44,1))
T=dict(
V8Engine=[
 q('flexplate-bolt','flexbolt#','bolt M10, class from 80 Nm','hex',13,6,'flexplate to crankshaft','flexplate'),
 q('valve-cover-bolt','cbolt#','bolt M6 with sealing collar','hex',8,26,'rim of both valve covers, 13 each side','cover','published',BBK),
 q('coil-bolt','coilbolt#','screw M5, one per ignition coil','hex',7,8,'ignition coils on the valve covers','coil cover','published',BBK),
 q('manifold-nut','stubnut#','nut M8 on stud','hex',13,16,'exhaust manifold flanges, two per port','manifold',finish='rusted'),
 q('mount-nut','mountlegnut#','nut M12, class from 90 Nm','hex',18,6,'legs of the engine mounts','enginemount'),
 q('mount-stud','mountstud#','stud M12','round threaded end with collar',30,2,'top of the engine mounts','enginemount','photo',(),drive='none',h=20,finish='zinc, thread worn'),
 q('crossover-bolt','crossbolt#','flange bolt M8, class from 25 Nm','hex flange',10,2,'front of the intake crossover','intake',**w(10)),
 q('elbow-bolt','elbowbolt#','flange bolt M6, class from 9 Nm','hex flange',8,4,'throttle elbow','throttle',**w(8)),
 q('throttle-bolt','throttlebolt#','bolt M6, class from 9 Nm','hex',8,4,'throttle body to elbow','throttle',**w(8)),
 q('front-cover-bolt','tbolt#','bolt M8','hex flange',13,15,'round the timing cover','timing longblock','published',DIY),
 q('pump-pulley-bolt','pumpbolt#','bolt M8, class from 25 Nm','hex',10,4,'water pump pulley','waterpump'),
 q('alternator-bolt','altbolt#','flange bolt M8, class from 25 Nm','hex flange',10,2,'front ears of the alternator','alternator',**w(10)),
 q('compressor-bolt','compbolt#','flange bolt M8, class from 25 Nm','hex flange',10,2,'compressor to block, as far as visible','compressor',**w(10)),
 q('outlet-bolt','neckbolt#','flange bolt M8','hex flange',10,2,'thermostat housing','intake',**w(10)),
 q('pan-bolt','panbolt#','flange bolt M8','hex flange',10,16,'rim of the oil pan','oilpan','published',TIM),
 q('drain-plug','drainplug','oil drain plug M14 x 1.5','hex flange',16,1,'side of the sump','oilpan','photo',(),drive='hex 16 mm',h=9,**w(16)),
 q('starter-bolt','starterbolt#','flange bolt M8','hex flange',10,2,'starter nose','starter','published',F150,**w(10)),
 q('crank-pulley-bolt','crankpulley_n','bolt M12 with thick washer','hex',18,1,'middle of the crank pulley','crankpulley','photo',(),h=9,**w(18)),
 q('idler-bolt','idler_n','bolt M10','hex',13,1,'idler pulley','belt','photo',(),**w(13)),
 q('alternator-nut','altpulley_n','nut M17','hex',24,1,'middle of the alternator pulley','alternator','photo',(),**w(24)),
 q('clutch-bolt','acpulley_n','bolt M6 with washer','hex',10,1,'compressor clutch plate','compressor','photo',(),**w(10))],
AutoGearbox=[
 q('converter-stud','stud#','stud M10 of the torque converter','round threaded end',16,4,'face of the torque converter','gearbox','photo',(),drive='none',finish='bare steel'),
 q('bell-bolt','bellbolt#','bolt M10 x 1.5','hex',13,7,'bell housing to engine','gearbox','published',(TR,F150)),
 q('tail-bolt','tailbolt#','bolt M10, class from 55 Nm','hex',13,6,'extension housing','gearbox'),
 q('gear-pan-bolt','gpanbolt#','flange bolt M8, class from 14 Nm','hex flange',10,14,'rim of the gearbox pan','gearpan'),
 q('cooler-nut','coolernut#','tube nut for the cooler line','hex',16,2,'cooler lines at the case','gearbox','photo',(),finish='brass, dull'),
 q('driveshaft-bolt','flangebolt#','flange bolt M12, class from 112 Nm','12-point flange',12,4,'driveshaft flange to axle','shaft','published',DS,drive='12-point 12 mm socket',h=9,finish='black oxide, worn',**w(12))],
FiveOFront=[
 q('wheel-stud','studF#','wheel stud 1/2-20','round, pressed in from behind',12.7,10,'front hubs, five each on a 4.5 inch circle','rotor','photo',('https://www.bing.com/images/search?q=ford+crown+victoria+wheel+stud+1/2-20+front+hub',),drive='none',finish='zinc, thread worn'),
 q('guide-bolt-front','caliperF#bolt#','bolt M8 of the caliper guide pins, class from 36 Nm','hex',13,4,'back of the front calipers','caliper'),
 q('bush-plate-bolt','bushplatebolt#','flange bolt M12, class from 90 Nm','hex flange',18,4,'rear bush brackets of the lower arms','lowarm cradle',**w(18)),
 q('strut-stud','topstud#','stud M8 of the shock top mount','round threaded end',8,6,'top mounts, three each','coilover','photo',(),drive='none')],
FiveORear=[
 q('wheel-stud','studR#','wheel stud 1/2-20','round, pressed in from behind',12.7,10,'axle flanges, five each on a 4.5 inch circle','brakerear','photo',('https://www.bing.com/images/search?q=ford+crown+victoria+wheel+stud+1/2-20+front+hub',),drive='none',finish='zinc, thread worn'),
 q('axle-cover-bolt','coverbolt#','bolt 5/16-18','hex flange',12.7,10,'rim of the axle cover','watts axle',source=(DC,),drive='hex 1/2 in',**w(12.7)),
 q('guide-bolt-rear','caliperR#bolt#','bolt M8 of the caliper guide pins, class from 25 Nm','hex',13,4,'back of the rear calipers','brakerear'),
 q('arm-bolt','armbolt#','flange bolt M12, class from 90 to 150 Nm','hex flange',18,4,'arms at the axle','trailing axle',h=11,**w(18)),
 q('arm-nut','armnut#','flange nut M12','hex flange',18,4,'arms at the axle','trailing axle',h=13,**w(18)),
 q('watts-bolt','wattsbolt# crankbolt#','flange bolt M12, class from 90 Nm','hex flange',18,4,'both ends of the Watts bars','watts',h=11,**w(18)),
 q('watts-nut','wattsnut#','flange nut M12','hex flange',18,2,'Watts bars at the frame','watts',h=13,**w(18)),
 q('watts-pivot-nut','wattspinnut','flange nut M16, class from 90 Nm','hex flange',24,1,'middle of the Watts crank','watts','photo',(),h=14,**w(24)),
 q('shock-nut','shocknut#','flange nut M12','hex flange',18,2,'lower end of the rear shocks','shockrear',h=12,**w(18)),
 q('shock-top-nut','shocktopnut#','flange nut M10, class from 30 Nm','hex flange',15,2,'upper end of the rear shocks','shockrear',h=10,**w(15))],
FiveOFrame=[
 q('mount-nut-top','hatnut#','flange nut M8, class from 30 Nm','hex flange',13,6,'tops of the front spring towers, three each','cradle coilover',h=9,**w(13)),
 q('body-mount-bolt','mountbolt#','flange bolt M12','hex flange',18,16,'under the frame, one through each body mount','bodymount','photo',(),h=10,**w(18)),
 q('crossmember-bolt','gearbolt#','flange bolt M10, class from 70 Nm','hex flange',15,4,'gearbox crossmember to frame','gearmount framebare',h=10,**w(15))])
MOVED={'crossbolt#','elbowbolt#','throttlebolt#','neckbolt#'} # these went with the intake when it became a model of its own
T['V8Intake']=[x for x in T['V8Engine'] if set(x['pieces'])&MOVED];T['V8Engine']=[x for x in T['V8Engine'] if not set(x['pieces'])&MOVED]
INT='https://www.idmsvcs.com/2vmod/airintakeplenum/pictures/index.html';HNG='https://www.idmsvcs.com/2vmod/doorhinge/replace/pictures/index.html';LAT='https://www.idmsvcs.com/2vmod/doorlatch/'
T['V8Intake']+=[
 q('position-sensor-screw','sensorbolt#','screw M5','hex',7,2,'throttle position sensor','throttle','photo',INT,h=5),
 q('lever-nut','levernut','nut M8 on the throttle shaft','hex',13,1,'throttle lever','throttle','photo',INT),
 q('return-bracket-bolt','returnbolt#','flange bolt M8','hex flange',10,2,'exhaust return flange on the intake elbow','throttle','photo',INT,finish='yellow zinc',**w(10)),
 q('return-tube-nut','returnnut','tube nut on the exhaust return pipe','hex',32,1,'below the exhaust return valve','throttle','photo',INT,finish='rusted',h=17),
 q('idle-valve-bolt','idlebolt#','flange bolt M6','hex flange',8,2,'idle air valve','throttle','photo',INT,finish='yellow zinc',**w(8)),
 q('bracket-stud','bracketstud','stud bolt M8 with hex collar','hex flange',13,1,'cable bracket on the elbow','throttle','photo',INT,finish='yellow zinc',h=6,**w(13)),
 q('bracket-bolt','bracketbolt#','flange bolt M6','hex flange',8,2,'cable bracket on the elbow','throttle','photo',INT,finish='yellow zinc',h=6,**w(8))]
# engine after the rebuild from single photos (24 December 2026): each accessory is a part of its own now
ENG='https://www.idmsvcs.com/2vmod/';VC=ENG+'valvecovers/removereinstall/lh/index.html';WP=ENG+'waterpump/index.html';MO=ENG+'enginemounts/pictures/index.html';ST=ENG+'starter/disassembled/index.html';IM=ENG+'intakemanifold/replace/pictures/index.html'
def web(x,*u):x['photos']=['web: '+v for v in u];return x
_d={tuple(x['pieces']):x for x in T['V8Engine']};_g=lambda k:next(x for p,x in _d.items() if k in p)
_g('cbolt#').update(count=22,where='eleven round each cam cover, every one in its own pocket');web(_g('cbolt#'),VC);_g('tbolt#').update(count=18);_g('starterbolt#').update(count=3);_g('compbolt#').update(count=4);_g('mountstud#').update(count=2,where='pointing down through the frame, middle of each mount')
DR=[_g(k) for k in('pumpbolt#','altbolt#','compbolt#','idler_n','altpulley_n','acpulley_n')]
T['V8Engine']=[x for x in T['V8Engine'] if x not in DR and 'mountlegnut#' not in x['pieces']]+[
 web(q('mount-bolt','mountfootbolt#','flange bolt M8, class from 25 Nm','hex flange',13,8,'engine mounts to the block, four each','enginemount','photo',(MO,DIN),h=9,**w(13)),MO),
 web(q('mount-nut','mountnut#','nut M12 on the mount stud, class from 90 Nm','hex',18,2,'under the frame','enginemount','standard',(TQ,DIN),h=11),MO),
 web(q('block-side-bolt','sidebolt#','side bolt M8 of the main bearing caps','hex flange',13,8,'low on both sides of the block, the others lie behind oil filter and starter','longblock','photo',(MO,),h=8,**w(13)),MO),
 web(q('sensor-bolt','cranksensorbolt camsensorbolt','flange bolt M6','hex flange',8,2,'crank and cam sensor','timing','standard',(DIN,),h=5,**w(8)),'https://www.fordpartsdeal.com/parts-select/ford-crown-victoria-camshaft-position-sensor'),
 web(q('starter-long-screw','starterlong#','long screw M5 through the motor','hex',8,2,'end cap of the starter','starter','photo',(ST,),h=5),ST),
 web(q('solenoid-nut','solnut#','nut M8 on the copper stud','hex',13,2,'end of the starter solenoid','starter','photo',(ST,),finish='brass, dull',h=6),ST)]
T['V8Engine']+=[web(q('mount-rivet','mountrivet#','rivet','round',18,8,'engine mounts, pressed steel to plate','enginemount','photo',(MO,),drive='none',finish='black paint, worn',h=4),MO),
 web(q('solenoid-stud','solstud#','stud M8, copper','round threaded end',7,2,'end of the starter solenoid','starter','photo',(ST,),drive='none',finish='copper, dull',h=13),ST)]
T['V8Drive']=DR+[
 web(q('water-pump-bolt','lugbolt#','flange bolt M8 x 60','hex flange',13,4,'arms of the water pump','waterpump','photo',(WP,DIN),h=8,**w(13)),WP),
 web(q('tensioner-bolt','tensionbolt#','flange bolt M8, long','hex flange',13,1,'middle of the belt tensioner into the timing cover','enginefront','photo',(DIN,),h=8,finish='yellow zinc',**w(13)),WP),
 q('tensioner-pulley-bolt','tensionerbolt','bolt M8','hex',13,1,'pulley of the belt tensioner, from the engine side','tensioner2_back2','photo',(),h=6),
 q('regulator-screw','altregscrew#','screw M4','hex',7,4,'regulator on the back of the alternator','alternator','photo',(),h=4),
 q('alternator-long-screw','altlong#','long screw M5 through both shells','hex',8,4,'round the back of the alternator','alternator','photo',(),h=6),
 q('alternator-foot-bolt','altfootbolt','flange bolt M8','hex flange',10,1,'long foot on top of the alternator','alternator','standard',(DIN,),h=8,**w(10)),
 web(q('steering-pump-bolt','steerbolt#','flange bolt M8, class from 25 Nm','hex flange',10,3,'ears of the steering pump','steerpump','standard',(TQ,DIN),**w(10)),'https://www.fordpartsdeal.com/parts-select/ford-crown-victoria-power-steering-pump'),
 q('steering-pipe-nut','steernut','tube nut of the pressure pipe','hex',18,1,'top of the steering pump','steerpump','photo',(),finish='yellow zinc',h=11),
 q('compressor-screw','compscrew#','screw M6','hex',8,6,'joint of the compressor body','compressor','photo',(),h=5)]
_g('tbolt#').update(count=15,where='rim of the front cover, the lower rim is held by the bolts of the sump')
TG='https://www.idmsvcs.com/2vmod/tranny/uhaul/oilpan/pictures/index.html';ML='https://www.idmsvcs.com/2vmod/tranny/mlps/9297/index.html';UN='https://www.idmsvcs.com/2vmod/undercarriage/pictures/2008policep71/index.html'
T['AutoGearbox']=[x for x in T['AutoGearbox'] ]+[
 web(q('range-rivet','rangerivet#','rivet','round',5,6,'cover of the gear position sensor','gearbox','photo',(ML,),drive='none',finish='pale plastic',h=1.5),ML),
 web(q('mount-stud-gearbox','tailstud#','stud M12 of the rubber mount','round threaded end',12,2,'rubber mount to the crossmember','gearmount','standard',(TQ,DIN),drive='none',h=20),UN),
 web(q('range-bolt','rangebolt#','flange bolt M6','hex flange',8,2,'ears of the gear position sensor','gearbox','photo',(ML,DIN),finish='yellow zinc',h=6,**w(8)),ML),
 web(q('range-nut','rangenut','nut on the shaft of the shift lever','hex',15,1,'over the gear position sensor','gearbox','photo',(ML,),h=8),ML),
 web(q('cable-bracket-bolt','cablebolt#','flange bolt M6','hex flange',10,2,'bracket of the shift cable','gearbox','photo',(UN,DIN),h=7,**w(10)),UN),
 web(q('cooler-fitting','coolerfit#','screw-in fitting of the cooler lines','hex',22,2,'side of the case','gearbox','photo',(UN,),finish='brass, dull',h=10),UN),
 web(q('speed-sensor-bolt','speedbolt outbolt','flange bolt M6','hex flange',8,2,'ears of the two speed sensors','gearbox','photo',(UN,DIN),h=6,**w(8)),UN),
 web(q('mount-nut-gearbox','tailnut#','flange nut M12, class from 90 Nm','hex',18,2,'rubber mount to the crossmember','gearmount','standard',(TQ,DIN),h=12),UN)]
T['V8Intake']+=[web(q('intake-bolt','runbolt#','flange bolt M6 x 50 with coarse thread','hex flange',10,10,'foot of the intake manifold, five a side','intake','photo',(IM,TQ),finish='yellow zinc',**w(10)),IM)]
_x=next(x for x in T['V8Intake'] if 'crossbolt#' in x['pieces']);_x.update(where='lugs at the passenger end of the crossover')
hin=q('door-hinge-bolt','hingebolt#','flange bolt M8','hex flange',13,8,'hinge ears to the front edge of the door, two each hinge','hinge','photo',(HNG,DIN),h=8,**w(13));lat=q('door-latch-screw','latchscrew#','pan head screw M6 with star socket','pan',16.4,6,'latch to the rear edge of the door, three each','hinge','photo',(LAT,HNG),drive='star socket 7 mm deep-set',finish='yellow zinc',h=4)
for x in(hin,lat):x['photos']=['web: '+(HNG if x is hin else LAT)]
T['FiveODoors']=[hin,lat]
T['FiveODoorsRear']=[dict(hin),dict(lat),q('kick-plate-bolt','kickbolt#','flange bolt M6','hex flange',10,16,'rim of the steel kick plate, eight each door','hinge','standard',(DIN,),finish='black',**w(10)),q('window-bar-bolt','barbolt#','flange bolt M8','hex flange',13,6,'lower rail of the window bars','hinge','standard',(DIN,),finish='black',**w(13))]
for x in T['FiveODoorsRear'][2:]:x['photos']=['web: '+'https://commons.wikimedia.org/wiki/File:1999-2002_Ford_Crown_Victoria_Police_Interceptor,_roof_close-up_(1).jpg']
_f=lambda m,i:next(x for x in T[m] if x['id']==i)
_f('V8Engine','valve-cover-bolt')['washer_mm']=11.5;_f('AutoGearbox','gear-pan-bolt')['washer_mm']=14.4
_f('V8Engine','mount-stud')['size_mm'][:2]=[26,26];_r=_f('V8Engine','mount-rivet');_r.update(pieces=['mountrivet00','mountrivet01','mountrivet10','mountrivet11'],count=4);T['V8Engine'].append({**_r,'id':'mount-box-rivet','pieces':['mountrivet02','mountrivet03','mountrivet12','mountrivet13'],'size_mm':[16,16,4]})
for i_,p_ in(('tensioner-bolt','enginefront'),('tensioner-pulley-bolt','tensioner2_back2')):_f('V8Drive',i_)['photos']=['five-o-photos/single/'+p_+'.png']
if __name__=='__main__':
 for m,L in T.items():Path(__file__).with_name(m).joinpath('R1/fasteners.json').write_text(json.dumps(L,indent=1,ensure_ascii=False)+'\n',encoding='utf8')
