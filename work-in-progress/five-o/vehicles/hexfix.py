"""python ../../hexfix.py : lists real hexagon heads that the automatic list missed (needs proof/pre.txt)."""
import runpy,io,contextlib,re,json
with contextlib.redirect_stdout(io.StringIO()):g=runpy.run_path('../../who.py')
f=json.load(open('fit.json',encoding='utf8'));L=f.setdefault('facets',[]);n=0
for t in open('proof/pre.txt',encoding='utf8'):
 m=re.search(r'near \[([^\]]+)\]: ([\d.]+) mm',t)
 if m:
  x,y,z=map(float,m[1].split(','));w=g['near'](0,(x,-z,y))
  if '_hex' in g['near'](0,(x,-z,y),2):L.append(dict(at=[x,y,z],within=.006,photo=json.load(open('model.json'))['hex_photo'],why='six real flats of a hexagon nut: '+w));n+=1
json.dump(f,open('fit.json','w',encoding='utf8'),indent=1);print(n,'added')
