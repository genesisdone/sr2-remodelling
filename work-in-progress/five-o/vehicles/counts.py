"""python counts.py NAME level [level]: triangles per kind of piece (digits joined) from the last cf.sh"""
import sys,re,numpy as np
from collections import Counter
for l in sys.argv[2:]:
 N=np.load(f'@TEMP@/chk/{sys.argv[1]}_{l}.npz')['N'];c=Counter(re.sub(r'\d+','#',n) for n in N);print(l,len(N),*(f'{k}:{v}' for k,v in c.most_common()))
