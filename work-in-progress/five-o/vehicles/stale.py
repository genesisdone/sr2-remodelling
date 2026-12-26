"stale.py : names of pieces in the lists of each model (drawings, detail, sizes, fasteners, fit) that the model no longer has, and pieces no part of the list holds"
import json,re,sys,numpy as np,fnmatch
from pathlib import Path
T="@TEMP@/chk/"
for m in sys.argv[1:] or ('V8Block','V8Engine','V8Intake','V8Drive','AutoGearbox'):
 have=set()
 for l in range(4):have|=set(map(str,np.load(f'{T}{m}_{l}.npz')['N']))
 base={re.sub(r'\d+$','',h) for h in have}
 def ok(p):p=p.lstrip('!');return any(fnmatch.fnmatchcase(h,p) or h==p for h in have)
 R=Path(m)/'R1';held=set()
 for f in('drawings.json','match.json','fit.json','fasteners.json','pieces.json','detail.json','model.json'):
  if not (R/f).exists():continue
  J=json.loads((R/f).read_text(encoding='utf8'));bad={}
  def walk(o,part):
   if isinstance(o,dict):
    q=o.get('part') or o.get('name') or part
    for k,v in o.items():
     if k in('pieces','on','piece','moving','still','loose','tucked','unseen','unpadded','seated','through','joined','open_ends','nosocket','finish','pose_pieces','cushions'):
      L=v if isinstance(v,list) else list(v) if isinstance(v,dict) else [v]
      for s in L:
       if isinstance(s,str) and re.fullmatch(r'[!A-Za-z0-9_*\[\]?/]+',s):
        s0=s.split('/')[0]
        if not ok(s0):bad.setdefault(str(q)[:40],set()).add(s0)
        elif f=='drawings.json':held.update(h for h in have if fnmatch.fnmatchcase(h,s0) or h==s0)
     walk(v,q)
   elif isinstance(o,list):[walk(v,part) for v in o]
  walk(J,'')
  if bad:print(m,f,{k:sorted(v) for k,v in bad.items()})
 print(m,'in no part of the parts list:',sorted({re.sub(r'\d+$','#',h) for h in have-held}))
