import json,sys
sys.path.insert(0,"@TEMP@")
from edx import ed
ed('engineparts.py',[("K*rounded([(-2,-r-1.4),(5,-r-1.8),(28.4,-9.4),(28.4,9.4),(5,r+1.8),(-2,r+1.4)],[1,4,9.3,9.3,4,1]","K*rounded([(-2,-r-1.4),(5,-r-1.8),(30.2 if k else 28.4,-9.9),(30.2 if k else 28.4,9.9),(5,r+1.8),(-2,r+1.4)],[1,4,9.8,9.8,4,1]"),("(6.4*K,-1),(6.4*K,.8),(0,.8)],f.z,14,upto=1);bolt(n+'bolt'","(6.4*K,-1),(6.4*K,.8),(0,.8)],f.z,14,upto=1);bolt(n+'bolt'")])
ed('enginetop.py',[("box('idlebody','castalu',T_(-4,62,-24),50,29,36,7,edge=3)","box('idlebody','castalu',T_(-6,62,-24),54,29,36,7,edge=3)")])
f='partphotos.json';d=json.load(open(f,encoding='utf8'));d['V8Drive']['alternator']['pieces']=['alt*','!altarm*','!altshield*','!altearbolt*','!altpostbolt*','!altbolt*','!altshank*'];json.dump(d,open(f,'w',encoding='utf8'),indent=1,ensure_ascii=False)
