import sys,json,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path.home()/'.codex/skills/remaster-game-prop/scripts'))
from far_check import bends
o=sys.argv[1];f=Path('fit.json');S=json.loads(f.read_text(encoding='utf8')) if f.is_file() else {};L=[dict(np.load(f'{o}_{l}.npz')) for l in range(4)]
for l in(1,2,3):
    for b in bends(L[0],L[l],S,l):print('PRINT',b[:120])
