"""Writes partsizes.json: for every part of the engine group the published sizes it is built to, each with the words copied from the catalogue page (catalog_sizes.json, read off RockAuto's own pages for the 2005 police car), or the places where a size was looked for and what it was measured against."""
import json
C=json.load(open('catalog_sizes.json',encoding='utf8'));IN=25.4
C['2721760']=dict(name='DORMAN 697507',says=['Flange Outside Diameter: 5.04 IN','Flange Thickness: 0.531 IN','Mounting Hole Diameter: 0.472 IN']);C['3270462']=dict(name='DORMAN 090053',says=['Head Tool Size: 16 mm','Length: 0.857 IN; 21.8 mm','Thread Size: M14-1.50 mm'])
def s(on,span,mm,pk,word,**k):
 w=[x for x in C[str(pk)]['says'] if x.startswith(word)];assert w,(pk,word,C[str(pk)]['says'])
 return dict(on=on,span=span,mm=round(mm,1),source=f'https://www.rockauto.com/en/moreinfo.php?pk={pk}',says=f"{C[str(pk)]['name']}, {w[0]}",**k)
P=lambda *a:dict(sizes=list(a))
M='https://charm.li/Ford/2005/Crown%20Victoria%20V8-4.6L%20SOHC%20VIN%20W/Repair%20and%20Diagnosis/'
ED=M+'Engine%2C%20Cooling%20and%20Exhaust/Engine/Diagrams/';TD=M+'Transmission%20and%20Drivetrain/Automatic%20Transmission/Transaxle/Description%20and%20Operation/Main%20Components%20and%20Functions/'
G=lambda n:'https://www.fordpartsgiant.com/parts/ford-'+n+'.html';R=lambda k:f'https://www.rockauto.com/en/moreinfo.php?pk={k}'
HOLE='https://amesweb.info/Screws/Metric-Clearance-Hole-Chart.aspx';NPT='https://www.engineeringtoolbox.com/npt-national-pipe-taper-threads-d_750.html'
EV='https://www.lingenfelter.com/images/Injection_Valve_EV_14_Datasheet_51_en_2775993867.pdf, page 4';EV6='https://www.bosch-motorsport.com/media/downloads/injection_valve_ev_6_datasheet_51_en_2775912459.pdf, page 4'
FORD='ford_engine_dimensions.pdf, page 2'
g=lambda mm,px,src,says:dict(mm=mm,px=px,source=src,says=says)
damper=lambda px:g(179.,px,R(5431515),'DAYCO PB1516N, Overall Outside Diameter: 179.00 mm')
idle_=lambda px:g(81.5,px,R(12031901),'SKP SK89051 idler pulley, Outside Diameter: 81.5 mm')
filt=lambda px:g(93.2,px,R(13771905),'PRO-TEC PXL51372 oil filter, Outer Diameter Top: 3.668 IN')
bore=lambda px:g(100.,px,FORD,'4.6L SOHC, bore spacing 3.937 inches')
pan_=lambda px:g(368.3,px,R(4502505),'DORMAN 265813 gearbox pan, Length: 14.5 IN')
m6=lambda px:g(6.6,px,HOLE,'M6, normal fit, hole 6.6 mm')
m8=lambda px:g(9.,px,HOLE,'M8, normal fit, hole 9 mm')
apul=lambda px:g(61.,px,R(1295337),'TERREPOWER 8472, Outside Pulley Diameter: 61 mm')
def no(number,cat,measured,against,one=None,drawing=ED,manual=None,found='the exploded factory drawing shows it in its place, without a single figure',found2='text and torque of this part are given, no size'):
 """No figure printed anywhere. number: Ford's; cat: the page opened under it; against: published sizes read on the same photo."""
 d=dict(number=number,looked=[dict(kind='drawing',where=drawing,found=found),dict(kind='manual',where=manual or M+'Engine%2C%20Cooling%20and%20Exhaust/Engine/Cylinder%20Head%20Assembly/Service%20and%20Repair/Removal/',found=found2),dict(kind='catalogue',where=cat,found=f'page of {number}: picture and fit, only the size of the carton')],measured=measured,against=against if isinstance(against,list) else [against])
 if one:d['one_only']=one
 return dict(no_size=d)
NB='none: cast or fitted on the engine, Ford sells it only with the whole engine'
def bare(cat,found,measured,against,one=None,why=NB,**k):
 d=no('x'*5,cat,measured,against,one,**k);d['no_size']['number']=why;d['no_size']['looked'][2]['found']=found;return d
ONE='its bolt hole is the only thing on this photo with a printed size, no maker prints another'
SENS=M+'Powertrain%20Management/Ignition%20System/Description%20and%20Operation/Ignition%20Systems/';FUEL=M+'Powertrain%20Management/Fuel%20Delivery%20and%20Air%20Induction/Description%20and%20Operation/Fuel%20Systems/';AIR=M+'Powertrain%20Management/Fuel%20Delivery%20and%20Air%20Induction/Description%20and%20Operation/Intake%20Air%20Systems/'
GE=M+'Transmission%20and%20Drivetrain/Automatic%20Transmission/Transaxle/Description%20and%20Operation/Transmission%20Electronic%20Control%20System/';GS=M+'Transmission%20and%20Drivetrain/Automatic%20Transmission/Transaxle/Service%20and%20Repair/'
SH='Ford Performance engine dimension sheet: only the outside sizes of the whole engine'
Z=dict(
V8Engine={
'engine block':bare(FORD,'the 4.6L row gives bore, stroke, bore spacing and deck height','bare left side engineblock_left.png: length, sealing discs and mount bosses',[filt(53),bore(56)]),
'cylinder heads':bare(FORD,'the 4.6L row gives the bore spacing, no outside size of the head','head_right.png: length and height of the head, manifold bolts one bore apart',bore(71),'the ports, one bore apart, are the only printed distance on this photo'),
'cam covers':bare(R(1295337).replace('1295337','2165400'),'the catalogue of the 4.6L lists covers without sizes, only the oil pan of this engine has them','camcover_top.png from straight above: outline, ribs, bolt holes, oil hole',bore(200),'the bolts stand one bore apart, nothing else on this photo has a printed size',why='none: sold as a cover with gasket, no number read on it'),
'oil filler neck and cap':no('8F1Z-6766-A',G('cap-assy-oil-filler_8f1z-6766-a'),'camcover_top.png: the neck and the hole for the cap in the cover, then the cap on its own shop photo',bore(200),'the cover bolts, one bore apart, are the only printed distance beside it'),
'crankcase breather':no('2W7Z-6762-AA',G('elbow_2w7z-6762-aa'),'camcover_top.png: round breather plate 92 px across, details off full_breather.png',bore(200),'the cover bolts, one bore apart, are the only printed distance beside it',manual=M+'Powertrain%20Management/Emission%20Control%20Systems/Positive%20Crankcase%20Ventilation/Description%20and%20Operation/'),
'ignition coils':no('3W7Z-12029-AA',G('coil-asy-ignition_3w7z-12029-aa'),'shop_3w7z12029aa_2.png from the side: can 68 px, ear, boot 23 px wide',g(5.5,11,HOLE,'M5, normal fit, hole 5.5 mm'),ONE,manual=SENS),
'timing cover':no('2W7Z-6019-AB',R(12031901),'enginefront.png: outline of the cover, bolt places, pulley places',[damper(101),idle_(48)]),
'crankshaft position sensor':no('1W7Z-6C315-AB',G('sensor-crankshaft_1w7z-6c315-ab'),'shop_1w7z6c315ab_1.png: stem, ear and arm against the hole in the ear',m6(26),ONE,manual=SENS),
'camshaft position sensor':no('1W7Z-6B288-AB',G('sensor-asy_1w7z-6b288-ab'),'shop_1w7z6b288ab_4.png: stem 68 px, ear and plug against the hole in the ear',m6(36),ONE,manual=SENS),
'oil pan':no('3W7Z-6675-BC',G('pan-assy-engine-oil_3w7z-6675-bc'),'engineblock_left.png: 295 px long against the filter and the bore spacing, 522 mm slanted; Spectra FP47A prints 540 x 279 x 163 mm and is used, Dorman 264083 prints 27.36 in, longer than the whole block, and is not',[filt(53),bore(56)]),
'dipstick with its tube':no('3W7Z-6754-EA',G('tube-oil-level-indicator_3w7z-6754-ea'),'engineblock_left.png: the tube on the engine, from the block up past the manifold',[filt(53),bore(56)]),
'exhaust manifolds':no('4W7Z-9431-AA',G('manifold-assy-exhaust_4w7z-9431-aa'),'engineblock_left.png: length, runners and flange of the manifold on the head',[filt(53),bore(56)]),
'engine mounts':no('3W1Z-6038-BA',G('insulator-assy-engine-support_3w1z-6038-ba'),'shop_3w1z6038ba_4.png: box 190 px wide, plate, ears and stud',g(12.,26,R(1015567),'ANCHOR 3024, Stud Thread Size: M12-1.75'),'the stud is the only thing on it with a printed size that shows square to the camera'),
'crankshaft damper':P(s('crankpulley','round',179,5431515,'Overall Outside Diameter'),s('crankpulley','y',46.79,5431515,'Ring Width')),
'flexplate':P(s('flexplate','round',14.23*IN,5899566,'Outside Diameter')),
'oil pressure switch':no('6U5Z-9278-D',G('switch-assy-oil-pressure_6u5z-9278-d'),'shop_6u5z9278d_2.png: hexagon, collar and plug against the pipe thread',g(13.7,60,NPT,'1/4 pipe, 18 threads, outside diameter 0.540 inches'),'the pipe thread is the only thing on this switch with a printed size'),
'oil filter with its adapter':P(s('oilfilter','round',3.668*IN,13771905,'Outer Diameter Top'),s('oilfilter','long',3.836*IN,13771905,'Height')),
'starter motor':P(dict(on='starter',span='round',mm=78.,source='https://charm.li/Ford/1997/Crown%20Victoria%20V8-4.6L%20VIN%20W/Repair%20and%20Diagnosis/Specifications/Mechanical%20Specifications/Starter%20Motor/System%20Specifications/General%20Specifications/',says='Starter Motor Diameter 78 mm (3 Inches)')),
'starter solenoid':no('F75Z-11390-AA',R(1517082),'full_solenoid.png and full_starter2007.png: can, cap and studs beside the starter drum',g(78.,405,'https://charm.li/Ford/1997/Crown%20Victoria%20V8-4.6L%20VIN%20W/Repair%20and%20Diagnosis/Specifications/Mechanical%20Specifications/Starter%20Motor/System%20Specifications/General%20Specifications/','Starter Motor Diameter 78 mm (3 Inches)'),'the drum it sits on is the only published size of this starter',manual=M+'Starting%20and%20Charging/Starting%20System/Starter%20Motor/Service%20and%20Repair/'),
'oil drain plug':P(s('drainplug_hex','flats',16,3270462,'Head Tool Size')),
},
V8Drive={
'drive belt':P(s('belt','y',.807*IN,4305,'Top Width',tol=.05)),
'belt tensioner':no('2W7Z-6B209-AA',R(393705),'enginefront.png and tensioner2_front.png: arm, drum and tail',[g(76.,44,R(393705),'GATES 38189, Outside Diameter 1 (mm): 76'),damper(101)]),
'belt tensioner bolt':bare(R(393705),'the tensioner is listed with its pulley only, the bolt is not named','enginefront.png: head of the long bolt in the middle of the drum',[g(76.,44,R(393705),'GATES 38189, Outside Diameter 1 (mm): 76'),damper(101)],why='none: comes with the tensioner 2W7Z-6B209-AA'),
'tensioner pulley':P(s('tensioner','round',76,393705,'Outside Diameter 1 (mm)'),s('tensioner','y',30.5,393705,'Width 1 (mm)')),
'idler pulley':P(s('idler','round',81.5,12031901,'Outside Diameter'),s('idler','y',29.5,12031901,'Width')),
'water pump':P(s('pumpflange','round',2.91*IN,3096537,'Hub Diameter')),
'water pump pulley':no('3W7Z-8509-AA',G('pulley-fan_3w7z-8509-aa'),'enginefront.png: rim 78 px across, 25 mm nearer to the camera than the damper; checked by the belt length 2304 mm',[damper(101),idle_(48)]),
'alternator':no('Lester 8315',R(1053371),'alternator200_front.png: housing, feet and fan openings',[apul(131),g(74.,164,'https://hc-cargo.com/gb/en/article/f032113709/alternator','Mounting Bracket Distance 74.00')],manual=M+'Engine%2C%20Cooling%20and%20Exhaust/Engine/Service%20and%20Repair/Removal/'),
'alternator pulley':P(s('altpulley','round',61,1295337,'Outside Pulley Diameter:')),
**{'alternator '+w:no('Lester 8315',R(1053371),'alternator200_back.png and its close-ups, on the scale of the same alternator in alternator200_front.png',[apul(131),g(74.,164,'https://hc-cargo.com/gb/en/article/f032113709/alternator','Mounting Bracket Distance 74.00')],manual=M+'Engine%2C%20Cooling%20and%20Exhaust/Engine/Service%20and%20Repair/Removal/') for w in('rear shell','regulator grille','plug seat','cable boot')},
'alternator bracket with heat shield':bare(R(1053371),'the alternator is listed, its bracket and heat shield are not','alt_brackets_oem.png laid flat over its four bolt holes, which are as far apart as the ears of the alternator and the posts of the water pipe; hump off alternator_bracket_drawing.png',m8(14),'the four bolt holes are the only thing on the plate with a printed size',why='none: listed as 1W7Z-10153-DA without any size'),
'power steering pump':P(s('steerpulley','round',143,13068097,'Outside Diameter')),
'air conditioning compressor':P(s('acpulley','round',106,9794796,'Pulley Outside Diameter')),
'compressor clutch':P(s('acpulley','round',106,9794796,'Pulley Outside Diameter')),
},
V8Intake={
'intake manifold':no('Dorman 615-175','https://www.rockauto.com/es/moreinfo.php?pk=872487','manifold_new.png and two more views from other sides, solved together: runners, flanges and bolt bosses',bore(193),'the ports, one bore apart, are the only printed distance on the manifold',manual=AIR),
'water crossover':bare(R(6892292),'only the outlet that bolts on it is listed, 1.6 in across its neck','crossover_new.png: arch, ends and thermostat seat',g(40.6,94,R(6892292),'DORMAN 9021020, Outside Diameter: 1.6 IN'),'the outlet that sits in it is the only thing here with a printed size',why='none: cast into the manifold 615-175, not sold alone'),
'coolant temperature sensor':P(dict(on='tempsensor_hex',span='flats',mm=24.,source='https://spareto.com/products/vemo-sensor-coolant-temperature/v25-72-1025',says='Thread Size 3/8 x 18 NPTF, Spanner Size 24',tol=.05,other='Tridon TCS011 for a sister part: spanner 1 in')),
'thermostat housing and neck':P(s('neck','short',1.6*IN,6892292,'Outside Diameter',tol=.05)),
'cast intake head':bare('https://www.rockauto.com/es/moreinfo.php?pk=872487','the manifold is listed without any size, this head comes with it','ten photos of the loose head from all sides (plenum_4611 and others), cameras solved together, every boss read in at least two of them',g(6.6,9,HOLE,'M6, normal fit, hole 6.6 mm'),'the throttle bolts, 10 Nm in the manual and so M6, are the only sized thing on it',why='none: no number read on the casting, sold with the engine',manual=AIR),
'throttle cable bracket':bare(R(6892292),'the bracket is in no shop, only the parts beside it','head_in_car.png and front_top_in_car.png: flange, plate, arm, ear and tab against the bosses of the head it is screwed to',m6(26),ONE,why='none: no number read on the bracket and none in the shops',manual=AIR),
'fuel rail guard':bare(R(6892292),'the bracket is in no shop, only the parts beside it','crash_bracket_top.png and crash_bracket_side.png: channel, holes and spacer tube against the 15 mm spanner beside it, place off crash_bracket_on.png',m6(26),ONE,why='none: no number read on the bracket and none in the shops',manual=AIR),
'throttle body':no('9W7Z-9E926-A',G('throttle-body-and-motor-assy_9w7z-9e926-a'),'plenum_4647.png and nine more views solved together: barrel, flange and lever; bolts 10 Nm in the manual, so M6',g(10.,17,'https://www.aspenfasteners.com/content/pdf/Metric_DIN_6921_spec.pdf, page 1','M6, width across flats 10 mm'),'its bolt heads are the only thing on it with a printed size',manual=AIR),
'throttle position sensor':no('F4SZ-9B989-AA',G('potentiometer-engine-throttle_f4sz-9b989-aa'),'shop_f4sz9b989aa_1.png: housing, ears with brass bushes, plug',g(5.5,28,HOLE,'M5, normal fit, hole 5.5 mm'),ONE,manual=AIR),
'idle control valve':no('2W7Z-9F715-BA',G('valve-assy-throttle-air-by-pass_2w7z-9f715-ba'),'idle_valve_on.png: the valve on the engine between its two bolts, details off shop_2w7z9f715ba_1.png',g(8.,14,'https://www.aspenfasteners.com/content/pdf/Metric_DIN_6921_spec.pdf, page 1','M5, width across flats 8 mm'),'its two bolts are the only thing on it with a printed size',manual=AIR),
'exhaust gas return valve':no('5W7Z-9D475-AA',G('valve-exhaust-gas_5w7z-9d475-aa'),'egrvalve_side.png: can, sensor, elbow and flange against the thread of the bolt in its flange',g(8.,53.5,'https://www.aspenfasteners.com/content/pdf/Metric_DIN_6921_spec.pdf, page 1','M8 thread, 8 mm outside'),'the bolt through its flange is the only thing on it with a printed size; the bore of its socket (136 px, 21 mm for the collar of the pipe) gives the same scale within 4 %',manual=M+'Powertrain%20Management/Emission%20Control%20Systems/Exhaust%20Gas%20Recirculation/Description%20and%20Operation/'),
'exhaust return pipe':P(dict(on='returnflare_hex',span='flats',mm=27.,source='https://www.1aauto.com/how-to-replace-egr-tube-2003-2010-mercury-grand-marquis/video/59249',says='union nut 1-1/16 inch',tol=.04,other='collar at the valve 1 inch, same page')),
'fuel rails':P(dict(on='railcup00',span='round',mm=17.5,source=EV6,says='steel rail cup, rim 17.5 mm')),
'fuel rail hose':bare(G('manifold-asy-fuel_5w7z-9f792-ac'),'the hose comes with rail 5W7Z-9F792-AC, picture only','shop_5w7z9f792ac_1.png: hose beside the cups of the rail',[g(17.5,15,EV6,'steel rail cup, rim 17.5 mm'),bore(84)],why='none: crimped to the rail 5W7Z-9F792-AC, not sold alone',manual=FUEL),
'fuel pressure sensor':no('3F2Z-9G756-AC','https://www.ford.com/product/fuel-injection-pressure-sensor-p4000130827','ford_cm5229.png: moulding 795 px across, bushes 186, cap, nozzle and plug housing against the bolt holes in the bushes',m6(88),ONE,manual=FUEL),
'fuel injectors':P(dict(on='injector00',span='round',mm=15.2,source=EV,says='lower collar diameter 15.2 mm')),
'injector plugs':bare(EV,'the drawing gives the socket the plug goes on, 28.1 mm out from the axis','coil_plugs.png and shop_5w7z9f593aa_2.png: plug fitted to the socket of the injector',g(15.2,37,EV,'lower collar diameter 15.2 mm'),'the socket on the injector is the only drawn part it touches',why='none: part of the wiring loom, no number read',manual=FUEL),
'engine wiring loom':bare(G('coil-asy-ignition_3w7z-12029-aa'),'the coils it plugs into are listed, the loom is not','engine_loom.png: sleeve beside the coils, which stand one bore apart',bore(90),'the coils, one bore apart, are the only printed distance beside it',why='none: loom of the whole engine bay, no number read',manual=SENS),
},
AutoGearbox={
'inspection plug':bare(R(4502505),'only the pan is listed for this gearbox, not the plug','_gear_under.jpg: plug in the bell in front of the pan',pan_(330),'the pan is the only thing on the gearbox photos with a printed size of its own',why='none: rubber plug, no number read on it',drawing=TD,manual=GS+'Transmission%20Filler%20Tube%20Removal%20and%20Installation/'),
'torque converter':P(s('converter','round',12.75*IN,4996956,'Converter Diameter')),
'gearbox case':bare('https://gearstar.com/ford-4r70w-2wd-ford-modular-bellhousing-level-4','whole length 32.5 in, used: less the 10.5 in rear housing the case is 22 in long','gear_left.png: sides, ribs and steps of the case above the pan',pan_(385),'the pan is the only thing on the gearbox photos with a printed size of its own',why='none: one casting with the case 1W7P-7000-CA',drawing=TD,manual=GS+'Transmission%20Filler%20Tube%20Removal%20and%20Installation/'),
**{w:bare(R(4502505),'only the pan is listed for this gearbox, not this piece of the case','gear_left.png and gear_right.png for its place and size, the full_ close-up for its shape',pan_(385),'the pan is the only thing on the gearbox photos with a printed size of its own',why='none: part of the case 1W7P-7000-CA, no number of its own read',drawing=TD,manual=GS+'Transmission%20Filler%20Tube%20Removal%20and%20Installation/') for w in('pressure taps','cast eyes on the case','case label','wiring socket and loom','gear lever arm')},
'fluid pan':P(s(['gpan'],'x',13.5*IN,4502505,'Width',second=dict(source=R(15580065),says='SPECTRA PREMIUM TP0813, Width: 13.5 IN')),s(['gpan'],'y',14.5*IN,4502505,'Length',second=dict(source=R(15580065),says='SPECTRA PREMIUM TP0813, Length: 14.5 IN'))),
'rear housing':P(dict(on=['tail'],span='y',mm=266.7,source='https://www.walmart.com/ip/4R70W-4R75W-Transmission-Extension-Housing-Tail-2000-2008-2WD-10-1-2-Length/5194294364',says='4R70W 4R75W Transmission Extension Housing Tail 2000-2008 2WD 10-1/2 Length',tol=.03)),
'gearbox mount':P(s(['tailplate','tailcup'],'z',51.5,316450,'Height')),
'speed sensor':no('E9LZ-9E731-A',G('sensor-assy-tripminder_e9lz-9e731-a'),'shop_e9lz9e731a_2.png: clamp, collar and plug against the hole in the clamp',m6(35),ONE,drawing=TD,manual=GE),
'output shaft sensor':no('3L3Z-7H103-AA',G('sensor-assy-engine-speed_3l3z-7h103-aa'),'shop_3l3z7h103aa_2.png: stem, steel ear and plug, set by the M6 hole of the ear in shop_6l3z7h103aa_2.png',m6(30),ONE,drawing=TD,manual=GE),
'gear position sensor':no('F8AZ-7F293-AA',G('sensor-man-lever_f8az-7f293-aa'),'shop_f8az7f293aa_1.png square on: housing, ring and the two bolt windows',m6(12),ONE,drawing=TD,manual=GS+'Digital%20Transmission%20Range%20%28TR%29%20Sensor/'),
'shift cable end':no('6W1Z-7E395-B',G('cable-assy-selector-lever-control_6w1z-7e395-b'),'shop_6w1z7e395b_3.png: bellows, collar and eye; the bracket it sits in gives the scale on gear_cable_bracket.png',m8(16),'the bracket bolts, 28 Nm in the manual and so M8, are the only sized thing beside it',drawing=TD,manual=GS+'Installation/'),
'shift cable bracket':no('F4AZ-7B229-A',G('bracket-cable-support_f4az-7b229-a'),'shop_f4az7b229a_1.png: plate 250 px, folds, slot and ears',m8(24),'its bolts, 28 Nm in the manual and so M8, are the only sized thing on it',drawing=TD,manual=GS+'Installation/'),
'cooler lines':no('3W1Z-7A031-AA',G('tube-oil-cooler_3w1z-7a031-aa'),'gear_right.png: the lines along the case, above the pan',pan_(380),'the pan is the only thing on the gearbox photos with a printed size of its own',drawing=TD,manual=M+'Transmission%20and%20Drivetrain/Automatic%20Transmission/Transaxle/Description%20and%20Operation/Transmission%20Cooling/'),
'fluid dipstick and filler tube':no('3W7Z-7A020-AA','https://www.fordpartsgiant.com/parts/ford-3w7z-7a020-aa.html','gear_dipstick.png and _gear_right.jpg: handle, tube and bracket along the case',pan_(380),'the pan is the only thing on the gearbox photos with a printed size of its own',drawing=TD,manual=GS+'Transmission%20Filler%20Tube%20Removal%20and%20Installation/'),
'drive shaft':P(s(['slip','tube','fork*','forkhub*','cross*','flange'],'y',64.87*IN,11724797,'Compressed Length',tol=.02,other='the replacement is a steel tube of 3.5 in; the original aluminium tube is thicker and is taken from the photos')),
'slip joint':no('5W7Z-4602-A',G('shaft-asy-drive_5w7z-4602-a'),'shop_5w7z4602a_3.png: barrel 190 px long and yoke beside the joint',g(30.18,30,M+'Transmission%20and%20Drivetrain/Drive/Propeller%20Shafts%2C%20Bearings%20and%20Joints/Description%20and%20Operation/Universal%20Joints/','30.18 mm (1-3/16-inch) bearing cups'),'the bearing cups are the only thing on this end with a printed size',drawing=TD,manual=M+'Transmission%20and%20Drivetrain/Drive/Propeller%20Shafts%2C%20Bearings%20and%20Joints/Description%20and%20Operation/Driveshaft/'),
'shaft joints':P(s(['jointcap00-1','jointcap001'],'x',3.625*IN,7587956,'Length A (IN)')),
'bearing caps of the joints':P(s('jointcap001','round',30.175,7587956,'Bearing Cap Diameter A (mm)')),
'shaft flange':P(s('flange','y',13.5,2721760,'Flange Thickness')),
})
Z['V8Block']={p:Z['V8Engine'].pop(p) for p in ['engine block', 'oil pan', 'oil drain plug', 'engine mounts', 'crankshaft damper', 'flexplate', 'oil filter with its adapter', 'oil pressure switch', 'starter motor', 'starter solenoid']} # the lower half is a model of its own
Z['V8Block']['rear seal carrier']=P(dict(on=['rearseal'],span='round',mm=107.95,tol=.05,source='https://www.cometic.com/products/C5189',says='rear main seal, outside diameter 4.25 in, inside 3.63 in'))
if __name__=='__main__':json.dump(Z,open('partsizes.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
