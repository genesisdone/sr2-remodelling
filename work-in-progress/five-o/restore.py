"""python restore.py paths.json TARGET : copies this save to TARGET and writes your own folders into it.
paths.json names a folder for every place: {"@MODELS@": "...", "@TOOL@": "...", ...}. Without arguments it lists the places that are used."""
import sys,json,re,shutil
from pathlib import Path
H=Path(__file__).resolve().parent;T={'.py','.sh','.json','.md','.txt'};L=[f for f in H.rglob('*') if f.is_file() and f.name!='restore.py']
if len(sys.argv)<3:
 used={}
 for f in L:
  if f.suffix in T:
   for k in re.findall('@[A-Z]+@',f.read_text(encoding='utf8')):used[k]=used.get(k,0)+1
 print(json.dumps(used,indent=1));sys.exit()
P=json.loads(Path(sys.argv[1]).read_text(encoding='utf8'));O=Path(sys.argv[2])
for f in L:
 o=O/f.relative_to(H);o.parent.mkdir(parents=True,exist_ok=True)
 if f.suffix not in T:shutil.copyfile(f,o);continue
 s=f.read_text(encoding='utf8')
 for k,v in P.items():s=s.replace(k,v.replace(chr(92),'/'))
 o.write_text(s,encoding='utf8',newline='\n')
