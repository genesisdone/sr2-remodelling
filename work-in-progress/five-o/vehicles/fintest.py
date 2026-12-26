"""python -X utf8 fintest.py NAME : runs every own finish once on a small picture (seconds), so a mistake in one shows before the long run."""
import sys,json,os,traceback
from pathlib import Path
V=Path(__file__).resolve().parent;n=sys.argv[1];R=V/n/'R1';os.chdir(R);sys.path.insert(0,str(V.parent/'Office/Kit'));sys.argv=['paint.py'];s=(R/'paint.py').read_text(encoding='utf8');g={'__name__':'paint','__file__':str(R/'paint.py')};exec(compile(s[:s.rindex('if __name__')],'paint','exec'),g)
import painter;I=painter.I;first={}
for k in sorted(I,key=lambda k:I[k]['w']*I[k]['h']):
 if I[k]['kind'].startswith('own_') and min(I[k]['w'],I[k]['h'])>3:first.setdefault(I[k]['kind'],k)
keep=set(first.values())
for k in list(I):
 if k not in keep:del I[k]
painter.write_set=lambda *a,**k:None;painter.carry_on=lambda on,isles,*L:L;painter.see_through=painter.lit=lambda *a:None;bad=0
for f,(p,k) in g['OF'].items():
 if f not in first:print('NOT TRIED',p,k);continue
for f in first:
 w0=g[f]
 def safe(p,w,f=f,w0=w0):
  global bad
  try:return w0(p,w)
  except Exception:
   bad+=1;print('BAD',g['OF'][f],traceback.format_exc()[-420:]);return g['full'](p,(90,90,90)),g['full'](p,(.5,)*3)[...,0],g['full'](p,(0.,)*3)[...,0],g['full'](p,(.5,)*3)[...,0],__import__('numpy').zeros((*p.shape,2),'f')
 g[f]=safe
for m in dict.fromkeys(t['mat'] for t in I.values()):painter.sheet(m,[1],g)
print(n,len(first),'finishes tried',bad,'bad')
