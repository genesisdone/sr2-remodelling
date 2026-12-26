import json,sys
sys.path.insert(0,"@TEMP@")
from edx import ed
ed('enginelists.py',[("  q.update(Z.get(q['part'],{})) # published","  if 'only' in u:q['only_photo']=u['only'] # nothing sharper exists: why, and where it was looked for\n  q.update(Z.get(q['part'],{})) # published")])
f='partphotos.json';d=json.load(open(f,encoding='utf8'))
S=lambda n:[f'fordpartsgiant.com, page of {n}',f'rockauto.com, 2005 Crown Victoria 4.6L, same part',f'ford.com, search for {n}','idmsvcs.com, picture galleries of the 2003-08 police cars']
def o(m,p,why,n):d[m].setdefault(p,{})['only']=dict(why=why,looked=S(n))
o('V8Engine','oil drain plug','the shops only show this small plug as a thumbnail; its hexagon and thread are published sizes','F5AZ-6730-BA')
o('V8Engine','crankcase breather','close-up of the police car itself; the shops sell the elbow on it, not the grommet and disc','2W7Z-6762-AA')
o('V8Engine','oil filter with its adapter','the filter itself has the sharp picture of its maker (ford_fl820s); the adapter is only seen on the engine, here in the largest picture found','F1AZ-6731-BD and 2W7Z-6881-AA')
o('V8Intake','fuel rail hose','crimped to the rail and never sold alone, the shop picture of the whole rail shows it smaller still','5W7Z-9F792-AC')
o('V8Intake','injector plugs','plug on this very engine; the maker shows the same plug large, with the other half of its latch (ford_injplug)','WPT1282')
o('V8Drive','alternator cable boot','close-up of the police alternator; the maker shows the same boot larger on a sister alternator (ford_gl8665_rear)','4W7Z-10346-AA')
o('V8Drive','alternator regulator grille','close-up of the police alternator; the maker shows the grille larger on a sister alternator with another cover (ford_gl8665_rear)','4W7Z-10346-AA')
o('V8Drive','tensioner pulley','largest picture of the pulley side that was found, the shops only show the tensioner from the front','3W7Z-6B209-AA')
o('AutoGearbox','inspection plug','a plain rubber plug, only ever photographed in place in the bell housing','F2VY-7N118-A')
o('AutoGearbox','pressure taps','cast on the case, not a part of their own; close-up of a used gearbox from below','4R75W case')
o('AutoGearbox','wiring socket and loom','largest picture of a gearbox still in the car, dark because it is taken from under the car','6L3Z-7G276-A')
d['V8Drive']['alternator']={'photos':['alternator200_front'],'pieces':['alt*','!altarm*','!altshield*','!altearbolt*','!altpostbolt*']}
d['V8Drive']['alternator pulley']={'skip':'only photographed on its alternator; the whole alternator is laid over that photo under "alternator"'}
json.dump(d,open(f,'w',encoding='utf8'),indent=1,ensure_ascii=False)
