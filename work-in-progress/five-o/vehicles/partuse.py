"What every part of the car is for, and which parts hold it (names as in the lists; world = another model of the kit). full_check.py measures that they touch."
W='world'
USE={
'V8Engine':{
'cylinder heads':('close the cylinders and carry valves, ports and spark plugs',[W]),
'cam covers':('keep the oil on the camshafts and the dirt out',['cylinder heads']),
'oil filler neck and cap':('where fresh engine oil is poured in',['cam covers']),
'crankcase breather':('lets blow-by gases out of the engine into the intake',['cam covers']),
'ignition coils':('make the high voltage for the spark plug below each of them',[W]),
'timing cover':('closes the front of the engine over the timing chains, carries belt drive and front crank seal',['cylinder heads']),
'crankshaft position sensor':('tells the engine computer where the crankshaft stands',['timing cover']),
'camshaft position sensor':('tells the engine computer which cylinder fires next',['timing cover']),
'dipstick with its tube':('shows how much oil is in the pan',['exhaust manifolds','cylinder heads']),
'exhaust manifolds':('gather the hot exhaust of four cylinders into one pipe',['cylinder heads'])},
'V8Block':{
'engine block':('holds cylinders, pistons and crankshaft, everything else is bolted to it',[W]),
'rear seal carrier':('keeps the oil in where the crankshaft leaves the block',['engine block']),
'oil pan':('holds the engine oil below the crankshaft',['engine block']),
'oil drain plug':('lets the old oil out',['oil pan']),
'engine mounts':('carry the engine on the frame and swallow its shaking',['engine block']),
'crankshaft damper':('calms the twisting of the crankshaft and drives the belt',[W]),
'flexplate':('joins crankshaft and torque converter, its teeth take the starter',['rear seal carrier']),
'oil filter with its adapter':('cleans the oil, the adapter leads it and the coolant into the block',['engine block']),
'oil pressure switch':('lights the oil lamp when the pressure is gone',['oil filter with its adapter']),
'starter motor':('turns the engine over until it runs',[W]),
'starter solenoid':('switches the starter on and pushes its gear into the teeth',['starter motor'])},
'V8Intake':{
'intake manifold':('leads air to the eight cylinders and feeds each with fuel',[W]),
'water crossover':('leads the coolant from both heads to the thermostat',['intake manifold']),
'coolant temperature sensor':('tells how hot the coolant is',['water crossover']),
'thermostat housing and neck':('holds the thermostat and leads the coolant to the radiator hose',['water crossover']),
'cast intake head':('joins the throttle to the manifold, carries idle valve and exhaust gas valve',['intake manifold']),
'throttle cable bracket':('holds the ends of throttle and cruise control cables',['cast intake head']),
'fuel rail guard':('keeps the fuel rail from being torn open in a crash, holds two wires',['intake manifold']),
'throttle body':('its flap lets more or less air into the engine',['cast intake head']),
'throttle position sensor':('tells how far the throttle is open',['throttle body']),
'idle control valve':('lets a little air past the closed throttle so that the engine idles',['cast intake head']),
'exhaust gas return valve':('mixes some exhaust into the intake air for cleaner burning',['cast intake head']),
'exhaust return pipe':('brings exhaust from the pipe below up to the return valve',['exhaust gas return valve']),
'fuel rails':('bring petrol to the eight injectors',['intake manifold']),
'fuel rail hose':('joins the fuel rails of both sides',['fuel rails']),
'fuel pressure sensor':('measures the pressure in the fuel rail',['fuel rails']),
'fuel injectors':('spray petrol in front of the inlet valves',['intake manifold']),
'injector plugs':('bring the switching current to the injectors',['fuel injectors']),
'engine wiring loom':('carries all wires of the engine to the main plug',['injector plugs',W])},
'V8Drive':{
'drive belt':('drives alternator, pumps and compressor from the crankshaft',['idler pulley']),
'belt tensioner':('keeps the belt tight with its spring',[W]),
'belt tensioner bolt':('holds the tensioner to the engine',['belt tensioner']),
'tensioner pulley':('rolls on the back of the belt and presses it tight',['belt tensioner']),
'idler pulley':('leads the belt round the corner',[W]),
'water pump':('pushes the coolant through the engine',[W]),
'water pump pulley':('drives the water pump from the belt',['water pump']),
'alternator':('makes the electricity and charges the battery',['alternator bracket with heat shield']),
'alternator pulley':('drives the alternator from the belt',['alternator']),
'alternator rear shell':('covers the back of the alternator and cools it through its slots',['alternator']),
'alternator regulator grille':('lets air to the voltage regulator',['alternator rear shell']),
'alternator plug seat':('takes the plug with the control wires',['alternator rear shell']),
'alternator cable boot':('keeps the live battery post covered',['alternator rear shell']),
'alternator bracket with heat shield':('ties the top of the alternator to the engine and shields it from heat',['alternator']),
'power steering pump':('makes the oil pressure that helps to steer',[W]),
'air conditioning compressor':('pumps the cooling gas of the air conditioning',[W]),
'compressor clutch':('couples the compressor to the belt only when cold air is wanted',['air conditioning compressor'])},
'AutoGearbox':{
'inspection plug':('closes the opening through which the converter nuts are reached',['gearbox case']),
'torque converter':('passes the engine power on through oil, so that the car can stand in gear',['gearbox case']),
'gearbox case':('holds gears, clutches and shafts and is bolted to the engine',[W]),
'pressure taps':('close the holes where a workshop measures the oil pressure',['gearbox case']),
'case label':('names the version of the gearbox',['gearbox case']),
'fluid pan':('holds the gearbox oil below the valves',['gearbox case']),
'rear housing':('carries the output shaft and its seal',['gearbox case']),
'gearbox mount':('rests the back of the gearbox on the crossmember',['rear housing']),
'speed sensor':('counts the turns of the output shaft for the speedometer',['rear housing']),
'output shaft sensor':('tells the gearbox computer how fast its output turns',['gearbox case']),
'gear position sensor':('tells the computer which gear the driver has chosen',['gearbox case']),
'gear lever arm':('turns the shift shaft when the driver moves the lever',['gear position sensor']),
'shift cable end':('brings the movement of the column lever to the arm',['gear lever arm']),
'shift cable bracket':('holds the sleeve of the shift cable',['gearbox case']),
'cooler lines':('take the hot gearbox oil to the radiator and back',['gearbox case']),
'wiring socket and loom':('joins the wires of the valves inside to the car',['gearbox case']),
'fluid dipstick and filler tube':('for checking and filling the gearbox oil',['gearbox case']),
'drive shaft':('carries the power from the gearbox to the rear axle',['shaft joints']),
'slip joint':('lets the shaft get longer and shorter as the axle moves',['rear housing']),
'shaft joints':('let the shaft bend as the axle moves up and down',['slip joint']),
'bearing caps of the joints':('hold the needles on which the crosses turn',['shaft joints']),
'shaft flange':('bolts the shaft to the rear axle',['shaft joints'])}}
def add(name,parts):
 "Puts does and held_by on every part of a list; a part nobody described stops the run."
 U=USE.get(name,{})
 for p in parts:
  if not p.get('pieces'):continue
  if p['part'] not in U:raise SystemExit(f"partuse.py: what is '{p['part']}' of {name} for?")
  p['does'],p['held_by']=U[p['part']]
 gone=set(U)-{p['part'] for p in parts}
 if gone:raise SystemExit(f'partuse.py: {name} has no part '+', '.join(gone))
 return parts
