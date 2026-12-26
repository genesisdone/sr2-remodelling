"""python tonefit.py NAME : after parttex.py: multiplies the factors found by paint_check (proof/paint/tone.json) into partfin/NAME.tone.json. Run parttex.py once more to see it."""
import sys,json
from pathlib import Path
V=Path(__file__).resolve().parent;n=sys.argv[1];f=V/f'partfin/{n}.tone.json';old={(e['part'],*e['on']):e for e in (json.loads(f.read_text(encoding='utf8')) if f.exists() else [])}
for e in json.loads((V/n/'R1/proof/paint/tone.json').read_text(encoding='utf8')):
 k=(e['part'],*e['on']);was=old.get(k,{}).get('gain',[1,1,1])
 if e['off']<5 and k not in old:continue
 # a finish is written by hand first; this only brings it the last bit of the way. Black things mirror the room: their tint is never taken off a photo. More than this means the finish or the spot is wrong.
 q=[a*b for a,b in zip(was,e['gain'])];mid=sum(q)/3;tint=0. if e.get('dark') else .12;lim=min(1.6,max(.62,mid));old[k]=dict(part=e['part'],on=e['on'],gain=[round(lim*min(1+tint,max(1-tint,v/mid)),3) for v in q]);print(k[0],k[1],old[k]['gain'])
f.write_text(json.dumps(list(old.values()),indent=1),encoding='utf8')
