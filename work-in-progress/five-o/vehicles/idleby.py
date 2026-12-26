"""python idleby.py NAME [level]: triangles that do nothing, per piece (the topology check's own count, on the shape of the last step3)"""
import sys,re,numpy as np
sys.path.insert(0,r'@TOOL@/checks');import topology_check as t
d=np.load(f'@TEMP@/chk/{sys.argv[1]}_{sys.argv[2] if len(sys.argv)>2 else 0}.npz');n=[re.sub(r'\d+','#',str(q)) for q in d['N']];names=sorted(set(n));M=np.array([names.index(q) for q in n]);V=d['T'].reshape(-1,3)
t.load=lambda p:(V,np.arange(len(V)).reshape(-1,3),M,names);r=t.study('x',2e-5);print(r['tris'],r['wasted'],r['slivers']);[print(f"{k:22}{v['tris']:6}{v['wasted']:6}") for k,v in sorted(r['parts'].items(),key=lambda q:-q[1]['wasted'])[:12]]
