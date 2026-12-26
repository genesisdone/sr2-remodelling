"""One part's own texture run. python parttex.py NAME "part"... ("all" for every part): paints only the islands of these parts, full size, from the finishes written for them,
draws each part by itself from the side its photo was taken and once more turned, and lays that beside the photo: R1/proof/tex/<part>.jpg. Nothing of the model itself is touched.
A part's own finishes stand in partfin/<Model>.py: @of('water pump','castalu') def _(p,w): ... replaces the shared finish on the pieces of that part only."""
import sys,json,re,os,subprocess,fnmatch
from pathlib import Path
V=Path(__file__).resolve().parent;T=Path('@TEMP@/parttex');slug=lambda s:re.sub(r'[^a-z0-9]+','_',s.lower()).strip('_')
def parts(name):d=json.loads((V/name/'R1/drawings.json').read_text(encoding='utf8'));return d['parts'] if isinstance(d,dict) else d
def owner(P,piece):
 for q in P:
  if any(fnmatch.fnmatchcase(piece,w) for w in q['pieces']):return q['part']
def paint(name,want):
 import numpy as np,cv2 as cv;R=V/name/'R1';os.chdir(R);sys.path.insert(0,str(V.parent/'Office/Kit'));sys.argv=['paint.py'];s=(R/'paint.py').read_text(encoding='utf8');g={'__name__':'paint','__file__':str(R/'paint.py')};exec(compile(s[:s.rindex('if __name__')],'paint','exec'),g)
 import painter;I=painter.I;P=parts(name);out=T/name;out.mkdir(parents=True,exist_ok=True)
 for k in list(I):
  if owner(P,I[k]['part']) not in want:del I[k]
 def put(root,mat,c,r,m,h,ao,depth=2.5,levels=4,slope=None):
  h=np.asarray(h,'f');dy,dx=np.gradient(cv.GaussianBlur(h,(0,0),.62));N=np.dstack([-dx*depth+slope[...,0],dy*depth+slope[...,1],np.ones_like(dx)]);N/=np.linalg.norm(N,axis=2,keepdims=True);E=lambda f,a:cv.imwrite(str(out/f'{mat}_{f}.png'),np.uint8(np.clip(a,0,255))[:,:,::-1],[cv.IMWRITE_PNG_COMPRESSION,1])
  E('BaseColor',c);E('NormalGL',127.5+127.5*N);E('ORM',255*np.dstack([ao,r,m]))
 painter.write_set=put;painter.carry_on=lambda on,isles,*L:L;painter.see_through=painter.lit=lambda *a:None
 for mat in dict.fromkeys(t['mat'] for t in I.values()):painter.sheet(mat,[1],g)
RM=Path('@TOOL@');CHK=str(RM/'checks/paint_check.py')
if __name__=='__main__':
 if sys.argv[1]=='paint':paint(sys.argv[2],sys.argv[3:]);sys.exit()
 name,want=sys.argv[1],sys.argv[2:];A=[q['part'] for q in parts(name)];want=A if want==['all'] else [a for a in A if a.lower() in [w.lower() for w in want]] or [a for a in A if any(w.lower() in a.lower() for w in want)];print(name,want);R=V/name/'R1';(T/name).mkdir(parents=True,exist_ok=True)
 for f in(T/name).glob('*'):f.unlink()
 run=lambda *c:subprocess.run([str(q) for q in c],capture_output=True,text=True,encoding='utf8',errors='replace');P=[sys.executable,'-X','utf8'];S=['--shape',f'@TEMP@/chk/{name}_0.npz']
 for c in([*P,__file__,'paint',name,*want],[*P,CHK,'--list',R,*want,*S],['@BLENDER@/blender.exe','-b','--python',RM/'kit/partshot.py','--',R,T/name]):
  r=run(*c);e=[l for l in (r.stdout+r.stderr).splitlines() if re.search('rror|LOD0 has|line [0-9]',l) and 'HIP' not in l]
  if e:print('\n'.join(e[-8:])[:1500])
  if r.returncode or 'Traceback' in r.stdout+r.stderr:print('STOPPED: no pictures, the last step failed\n'+(r.stdout+r.stderr)[-900:]);sys.exit(1)
 r=run(*P,CHK,R,*want);print(r.stdout[-5000:],r.stderr[-800:])
