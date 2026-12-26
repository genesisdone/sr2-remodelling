import json
f='partphotos.json';J=json.load(open(f));n=lambda k,r:[f'shop_{k}_{i}' for i in r]
E=J['V8Engine'];E.pop('crankcase breather',None)
J['V8Intake']={'thermostat housing and neck':dict(photos=n('1w7z8592ab',[1]),pieces=['neck*','!neckclamp*','!neckhose*']),'throttle position sensor':dict(photos=n('f4sz9b989aa',[1,2,4]),pieces=['sensor','sensorbody','sensorhub','sensorplug','sensorbush*']),
'exhaust gas return valve':dict(photos=n('5w7z9d475aa',[4,3,1,2]),pieces=['return*','canister*']),'fuel injectors':dict(photos=n('5w7z9f593aa',[2]),pieces=['injector00','injplug00']),'idle control valve':dict(photos=n('2w7z9f715ba',[1]),pieces=['idle*','!idlepad','!idlewire*','!idleconnector*']),
'fuel rails':dict(photos=n('5w7z9f792ac',[1]),pieces=['rail*','railcup*','railtab*','reg*']),'coolant temperature sensor':dict(photos=n('e1az12a648a',[1,3])+n('f2az12a648a',[1]),pieces=['tempsensor*','templug'])}
J['V8Drive']={'idler pulley':dict(photos=n('yw7z8678aa',[1,2,3,4]),pieces=['idler','idlerseal','idlerrace']),'water pump pulley':dict(photos=n('3w7z8509aa',[1]),pieces=['waterpulley']),
'power steering pump':dict(photos=n('5w1z3a674aa',[1,2,3]),pieces=['steer*','!steerpulley*','!steerbracket','!steerneck']),'air conditioning compressor':dict(photos=n('5w1z19v703aa',[1]),pieces=['comp*','acpulley*','clutch*','!compbolt*']),'compressor clutch':dict(photos=n('8l2z19d784b',[1]),pieces=['acpulley'])}
J['AutoGearbox']={'gearbox mount':dict(photos=n('3w1z6068ba',[1,2]),pieces=['tailmount','tailplate','tailcup','tailear*','tailstud*']),'speed sensor':dict(photos=n('3l3z7h103aa',[1,2])+n('6l3z7h103aa',[1,2]),pieces=['speed*','!speedbolt*','!speedboss','!speedwire*','!speedconnector*']),
'gear position sensor':dict(photos=n('f8az7f293aa',[1]),pieces=['range*','!rangebolt*','!rangewire*']),'shift cable bracket':dict(photos=n('f4az7b229a',[1,2,3]),pieces=['cableplate','cablelip']),
'drive shaft':dict(photos=n('5w7z4602a',[1,2]),pieces=['slip','tube','fork*','joint*','cross*','flange*','!flangebolt*']),'fluid pan':dict(photos=n('6l3z7a194a',[3,4,1]),pieces=['gpan','gpandome','gpandimple']),
'shaft joints':dict(photos=n('f2az4635c',[1,3,4])+n('f5tz4635a',[1]),pieces=['cross00','cross01','crosshub0','jointseal0*','jointcap00*','jointcap01*']),'bearing caps of the joints':dict(photos=n('f2az4635c',[1,3,4]),pieces=['cross00','cross01','crosshub0','jointseal0*','jointcap00*','jointcap01*'])}
json.dump(J,open(f,'w'),indent=1)
