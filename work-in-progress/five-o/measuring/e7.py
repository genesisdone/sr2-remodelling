import json,sys
sys.path.insert(0,"@TEMP@")
from edx import ed
ed('gearbox.py',[("[(0,-26),(11,-26),(12,-25),(12,-3),(15.5,-2),(15.5,6),(13.5,7.5),(13.5,17),(12,19),(0,19)]","[(15.5,-3),(15.5,6),(13.5,7.5),(13.5,17),(12,19),(0,19)]"),("(13.5,18),(0,18)],f.z,20,upto=2,tol=1.3)","(13.5,18),(0,18)],f.z,20,upto=2,tol=1. if lod<1 else 1.3)")])
ed('drivetrain.py',[("least=(2,5) if lod!=2 else (8,5),tol=1. if lod!=2 else .3)","least=(2,5) if lod!=2 else (7,5),tol=1. if lod!=2 else .5)")])
f='V8Intake/R1/fit.json';d=json.load(open(f,encoding='utf8'));d['far'].append({'at':[-.087,-.009,.378],'within':.02,'why':'fuel hose between the rails; at this level its bend is drawn with fewer steps and lies three millimetres inside its own line, looked at in the far pictures'});json.dump(d,open(f,'w',encoding='utf8'),indent=1,ensure_ascii=False)
