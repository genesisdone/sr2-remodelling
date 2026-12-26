import sys,json
sys.path.insert(0,"@TEMP@")
from edx import ed
ed('partfin/V8Engine.py',[
("nylon(p,w,(23,24,26),.23,oil=.15,dust=.3,rub=.08)","nylon(p,w,(23,24,26),.20,oil=.1,dust=.08,rub=.08)"),
("return c,sat(r+.05),m*.12,h,s","b=noise(p,.7,4);return c*(1+.045*b)[...,None],sat(r+.05+.02*b),m*.12,h+.008*b,s"),
("nylon(p,w,(216,178,42)","nylon(p,w,(222,200,74)"),
("c,r,m,h,s=retone(p,_flex(p,w),(66,61,57),-.06)","") if 0 else ("def _(p,w):return retone(p,_flex(p,w),(66,61,57),-.06)","def _(p,w):\n c,r,m,h,s=retone(p,_flex(p,w),(66,62,59),-.08);z=np.median(c[p.on.astype(bool)],0) if p.on.any() else 60.;k=np.abs(c-z).max(2)<34;c=np.where(k[...,None],z+(c-z)*.45,c);return c,r,m,.5+(h-.5)*np.where(np.abs(h-.5)<.08,.35,1.),s"),
("ground(p,w,(196,194,188),.30,oil=.4,dust=.2","ground(p,w,(196,194,188),.40,oil=.25,dust=.2"),
("@of('camshaft position sensor','plastic')","@of('crankshaft position sensor','loom')\ndef _(p,w):return nylon(p,w,(40,40,41),.55,oil=.4,dust=.4)\n@of('camshaft position sensor','loom')\ndef _(p,w):return nylon(p,w,(42,42,43),.55,oil=.35,dust=.45)\n@of('camshaft position sensor','plastic')")])
f='partfin/V8Engine.json';d=json.load(open(f,encoding='utf8'))
d['engine block'][0].update(px=[406,202,428,216]);d['oil pan'][0].update(px=[138,95,150,103]);d['ignition coils'][1].update(px=[88,244,148,264]);d['flexplate'][0].update(px=[63,60,83,72])
d['ignition coils'][0]['on']=['coiltop01'];d['ignition coils'][1]['on']=['coil01']
json.dump(d,open(f,'w',encoding='utf8'),indent=1,ensure_ascii=False)
