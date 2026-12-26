"""python pieces.py MODEL... : every piece of a part model must name a photo of the real part. R1/pieces.json: {"piece": {"photo": file under five-o-photos, "source": link, "shows": what is taken from it}}.
A key may end in * for pieces that are one thing (runner*). Piece names come from the model's own art/parts list."""
import json,sys,fnmatch,re
from pathlib import Path
P=Path('@PHOTOS@');V=Path(__file__).parent;bad=0
for m in sys.argv[1:]:
 R=V/m/'R1';isl=json.loads((R/'art/islands.json').read_text());own=sorted({re.sub(r'\d+$','',re.sub(r'(FL|FR|RL|RR|[LR])$','',re.sub(r'\d+$','',t['part']))) for t in isl.values()});f=R/'pieces.json';J=json.loads(f.read_text(encoding='utf8')) if f.exists() else {}
 miss=[]
 for n in own:
  k=next((q for q in J if fnmatch.fnmatchcase(n,q)),None)
  if not k or not J[k].get('photo') or not (P/J[k]['photo']).exists() or not J[k].get('shows') or not J[k].get('source'):miss.append(n)
 bad+=len(miss);print(f'{m}: {len(own)-len(miss)} of {len(own)} pieces have a photo'+('; none for: '+' '.join(miss) if miss else ''))
sys.exit(bad>0)
